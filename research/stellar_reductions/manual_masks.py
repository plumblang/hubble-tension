"""Register the two manual selections in Hoyt Figure 4 to optical survey pixels."""

from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.spatial import cKDTree

from inputs import require

def read_panel(path):
    with path.open("rb") as stream:
        require(stream.readline().strip() == b"P6", "Figure 4 raster format")
        w, h = map(int, stream.readline().split())
        require(stream.readline().strip() == b"255" and w*h < 4_100_000, "unexpected size")
        return np.frombuffer(stream.read(), dtype=np.uint8).reshape((h, w, 3))


def panel_peaks(image, threshold, limit=900):
    a = np.nan_to_num(image.astype(float))
    signal = gaussian_filter(a, .75)-gaussian_filter(a, 4)
    good = (signal == maximum_filter(signal, 7)) & (signal > threshold)
    good[:10] = good[-10:] = False
    good[:, :10] = good[:, -10:] = False
    ix = np.argsort(signal[good])[::-1][:limit]
    y, x = np.where(good)
    x, y = x[ix], y[ix]
    yy, xx = np.mgrid[-1:2, -1:2].reshape(2, -1)
    q = np.maximum(signal[y[:, None]+yy, x[:, None]+xx], 0.)
    return np.column_stack((x+(q@xx)/q.sum(1), y+(q@yy)/q.sum(1)))


def register(a, b, scale, size, seed=(385., 355.)):
    """Match independently detected optical maxima. Check the fit on alternate peaks."""
    tree = cKDTree(a)
    basis = np.column_stack((b, np.ones(len(b))))
    guess = (b-(size-1)/2)*[1, -1]/scale+seed

    def solve(use):
        proj = guess.copy()
        for radius in (4., 2., 1.5, 1.25, 1.25):
            d, j = tree.query(proj)
            ok = use & (d < radius) & (cKDTree(proj).query(a)[1][j] == np.arange(len(b)))
            require(ok.sum() > 40, "insufficient Figure 4 registration points")
            transform = np.linalg.lstsq(basis[ok], a[j[ok]], rcond=None)[0]
            proj = basis @ transform
        return transform, j, ok

    train = np.arange(len(b)) % 2 == 0
    check, _, _ = solve(train)
    matrix, j, ok = solve(np.ones(len(b), bool))
    test = ok & ~train
    residual = np.linalg.norm((basis @ check)[test] - a[j[test]], axis=1)
    return matrix, ok.sum(), residual


def matrix(line):
    values = re.search(r'transform="matrix\(([^)]+)\)"', line).group(1).replace(",", " ")
    return np.array(values.split(), dtype=float).reshape(3, 2)


def curve(line, raster):
    d = re.search(r' d="M ([^"]+)"', line).group(1).split(" Z")[0]
    start, *controls = d.split(" C ")
    p = np.array(start.split(), dtype=float)
    t = np.linspace(0, 1, 257)
    basis = np.column_stack(((1-t)**3, 3*(1-t)**2*t, 3*(1-t)*t*t, t**3))
    parts = []
    for group in controls:
        points = np.vstack((p, np.array(group.split(), dtype=float).reshape(3, 2)))
        parts.append(basis@points)
        p = points[-1]
    require(len(parts) in (2, 4), "unrecognized Figure 4 curve")
    m = matrix(line)
    coords = np.vstack(parts) @ m[:2] + m[2]
    inv = np.linalg.inv(raster[:2])
    return (coords-raster[2])@inv-.5, 2*np.linalg.norm(m[0]@inv)


def arc_distance(xy, arc):
    # The strokes stop near the red footprint. Extend each end along its tangent.
    require(np.all(np.diff(arc[:, 0]) >= 0), "turning arc")
    slope = (arc[-1]-arc[-2])/(arc[-1, 0]-arc[-2, 0])
    left = (arc[1]-arc[0])/(arc[1, 0]-arc[0, 0])
    t = np.arange(1, 600)[:, None]
    line = np.vstack((arc[0]-left*t[::-1], arc, arc[-1]+slope*t))
    tangent = np.gradient(line, axis=0)
    idx = cKDTree(line).query(xy)[1]
    norm = np.linalg.norm(tangent[idx], axis=1)
    dx, dy = (xy-line[idx]).T
    return (tangent[idx, 0]*dy-tangent[idx, 1]*dx)/norm


@dataclass
class Panel:
    wcs: WCS
    transform: np.ndarray
    arc: np.ndarray
    half_width: float
    circle: np.ndarray | None

    def distance(self, sky):
        pos = self.wcs.all_world2pix(sky, 0)
        xy = pos @ self.transform[:2]+self.transform[2]
        distance = arc_distance(xy, self.arc)
        if self.circle is None:
            return -distance
        origin = (self.circle.min(axis=0)+self.circle.max(axis=0))/2
        v, u = self.circle-origin, xy-origin
        angle = np.arctan2(v[:, 1], v[:, 0])
        radius = np.interp(np.arctan2(u[:, 1], u[:, 0]), angle, np.linalg.norm(v, axis=1), period=2*np.pi)
        return np.maximum(distance, radius-np.linalg.norm(u, axis=1))


def recover(raw):
    pdf = raw / "Hoyt.pdf"
    with TemporaryDirectory() as temp:
        dest = Path(temp)
        for command in (["pdfimages", "-f", "9", "-l", "9", pdf, dest/"panel"],
                        ["pdftocairo", "-svg", "-f", "9", "-l", "9", pdf, dest/"figure.svg"]):
            subprocess.run(command, check=True, timeout=60)
        panels = [read_panel(dest/f"panel-{i:03}.ppm") for i in (2, 3)]
        svg = (dest/"figure.svg").read_text().splitlines()
    gold = [line for line in svg if 'stroke="rgb(97.254944%, 72.941589%, 0%)"' in line]
    raster = [matrix(line) for line in svg if '<use xlink:href="#source-' in line]
    require(len(gold) == 13 and len(raster) == 12, "Figure 4 extraction requires the checked Poppler format")
    masks, records = {}, []
    for i, h, version, scale in ((2, "N1365", "DR9", 2.065), (3, "N2442", "DR10", 1.55)):
        reference, header = fits.getdata(raw / (h+"_g.fits"), header=True)
        require(header["VERSION"] == version and header["SURVEY"] == "LegacySurvey", "reference release")
        panel = panels[i-2][:, :, 1].astype(float)
        panel[:, :43] = panel[:, 730:] = panel[698:] = 0
        a, b = panel_peaks(panel, 60), panel_peaks(reference, .01)
        transform, count, residual = register(a, b, scale, reference.shape[0])
        arc, width = curve(gold[i+2], raster[i])
        circle = curve(gold[3], raster[i])[0] if i == 2 else None
        masks[h] = Panel(WCS(header, fix=False), transform, arc, width, circle)
        factor = abs(np.linalg.det(transform[:2]))**-.5
        records.append(dict(field=h, survey=version, panel_peaks=len(a), reference_peaks=len(b), matches=count,
                            validation=len(residual), median_arcsec=f"{np.median(residual)*factor:.3f}",
                            p95_arcsec=f"{np.percentile(residual, 95)*factor:.3f}",
                            arcsec_per_pixel=f"{factor:.4f}", half_width_arcsec=f"{width*factor:.3f}",
                            arc_start="+".join(f"{n:.3f}" for n in arc[0]),
                            arc_end="+".join(f"{n:.3f}" for n in arc[-1]),
                            affine=" ".join(f"{x:.8f}" for x in transform.flat)))
    return masks, records
