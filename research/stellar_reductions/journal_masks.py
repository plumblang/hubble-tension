"""Recover the shaded regions and disk outlines of Hoyt's journal Figure 4."""

import csv
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
import shapely

from inputs import HERE, prepare, require, unique, verify
from manual_masks import matrix, panel_peaks, read_panel, register
from tips import FIELDS, SOURCES, read_masks

REGISTRATION = "b365f5f5dc5712e2a27c7fd4436ea4ad9a80bafed6a36d00409a709559392468"
# Zero-based SVG path numbers within each colour, including the intervening strokes.
GOLD = {
    "N7250": (0, 2), "N5643": (4,), "N4639": (6, 8, 10, 12), "N4536": (14,), "N4424": (16,),
    "N4038": (18,), "N3972": (20, 22, 24), "N2442": (26,), "N1365": (28,), "M101": (29,),
    "N4258-Halo": (31, 33), "N4258-Out": (35, 37), "N4258-In": (39,),
}
GREY = {"N7250": 2, "N5643": 5, "N4639": 6, "N4536": 9, "N4424": 12, "N4038": 15, "N3972": 20,
        "M101": 27, "N4258-In": 32, "N4258-Out": 33}


def paths(line):
    tokens = re.search(r' d="M ([^"]+)"', line).group(1).partition(" Z")[0].split()
    points = [np.array(tokens[:2], dtype=float)]
    t = np.linspace(0, 1, 65)[1:]
    basis = np.column_stack(((1-t)**3, 3*(1-t)**2*t, 3*(1-t)*t*t, t**3))
    i = 2
    while i < len(tokens):
        if tokens[i] == "L":
            points.append(np.array(tokens[i+1:i+3], dtype=float))
            i += 3
        else:
            require(tokens[i] == "C", "unexpected Figure 4 path")
            p = np.array(tokens[i+1:i+7], dtype=float).reshape(3, 2)
            points.extend(basis @ np.vstack((points[-1], p)))
            i += 7
    xy = np.vstack(points)
    if 'transform="matrix(' in line:
        m = matrix(line)
        xy = xy @ m[:2]+m[2]
    return xy


def southern_corner(arc, footprint):
    # The second NGC 1365 region has only an open arc. Close it against the module.
    require(np.all(np.diff(arc[:, 0]) > 0), "turning arc")
    left = arc[0] - 50*(arc[1]-arc[0])/(arc[1, 0]-arc[0, 0])
    right = arc[-1] + 50*(arc[-1]-arc[-2])/(arc[-1, 0]-arc[-2, 0])
    bottom = max(left[1], right[1], footprint[:, 1].max())+5
    poly = shapely.Polygon(np.vstack((left, arc, right, [right[0], bottom], [left[0], bottom])))
    return poly.intersection(shapely.Polygon(footprint))


@dataclass
class Overlay:
    wcs: WCS
    transform: np.ndarray
    area: shapely.Geometry
    half_width: float

    def contains(self, sky, margin):
        a = self.wcs.all_world2pix(sky, 0)
        x, y = (a @ self.transform[:2] + self.transform[2]).T
        region = self.area if margin == 0 else self.area.buffer(-margin*self.half_width)
        return shapely.contains_xy(region, x, y)

    def coordinates(self, page):
        xy = (page-self.transform[2]) @ np.linalg.inv(self.transform[:2])
        return self.wcs.all_pix2world(xy, 0)


def ellipse(h, curve, overlay, masks):
    require(len(curve) == 257 and np.max(abs(curve[0]-curve[-1])) < .01, f"ellipse {h}")
    tab = masks["N4258-Halo" if h.startswith("N4258-") else h]
    ctr = SkyCoord(tab[0], tab[1], unit=("hourangle", "deg"))
    sky = SkyCoord(*overlay.coordinates(curve[:-1]).T, unit="deg")
    east, north = ctr.spherical_offsets_to(sky)
    xy = np.column_stack((east.arcsec, north.arcsec))
    origin = xy.mean(axis=0)
    _, _, axes = np.linalg.svd(xy-origin, full_matrices=False)
    a, b = np.max(abs((xy-origin)@axes.T), axis=0)/60
    angle = np.degrees(np.arctan2(*axes[0])) % 180
    return dict(field=h, tab_arcmin=masks[h][8], fig_arcmin=f"{a:.3f}",
                tab_ratio=f"{float(tab[3])/float(tab[2]):.4f}", fig_ratio=f"{b/a:.4f}",
                tab_deg=tab[4], fig_deg=f"{angle:.2f}" if b/a < .98 else "",
                east_arcsec=f"{origin[0]:.2f}", north_arcsec=f"{origin[1]:.2f}")


def recover(raw, fetch=False):
    path = HERE / "registration_inputs.csv"
    verify(path, REGISTRATION)
    with path.open() as stream:
        refs = unique((r["host"], r) for r in csv.DictReader(stream))
    prepare(raw, {**SOURCES, **{h+"_g.fits": (r["url"], r["sha256"]) for h, r in refs.items()}}, fetch)
    masks = read_masks(raw)
    with TemporaryDirectory() as temp:
        dest, pdf = Path(temp), raw / "Hoyt-j.pdf"
        for command in (["pdfimages", "-f", "7", "-l", "7", pdf, dest/"panel"],
                        ["pdftocairo", "-svg", "-f", "7", "-l", "7", pdf, dest/"figure.svg"]):
            subprocess.run(command, check=True, timeout=60)
        panels = {h: read_panel(dest/f"panel-{int(r['raster']):03}.ppm")[:, :, 1] for h, r in refs.items()}
        svg = (dest/"figure.svg").read_text().splitlines()
    gold = [s for s in svg if "rgb(99.607849%, 68.235779%, 0%)" in s]
    grey = [s for s in svg if "rgb(83.529663%, 83.529663%, 83.529663%)" in s]
    arcs = [s for s in svg if "rgb(97.254944%, 72.941589%, 0%)" in s]
    raster = [matrix(s) for s in svg if '<use xlink:href="#source-' in s and 'filter' not in s]
    require(tuple(map(len, (gold, grey, arcs, raster))) == (41, 34, 3, 11),
            "journal Figure 4 requires the checked Poppler format")
    registrations, ellipses, overlays = [], [], {}
    for host, r in refs.items():
        ref, header = fits.getdata(raw / (host+"_g.fits"), header=True)
        wcs = WCS(header, fix=False)
        unit = 3600*abs(np.linalg.det(wcs.pixel_scale_matrix))**.5
        a = panel_peaks(panels[host], 35, 1800)
        b = panel_peaks(ref, 300 if host == "N5643" else .006, 1800)
        seed = [float(r["x_seed"]), float(r["y_seed"])]
        fit, n, residual = register(a, b, float(r["arcsec_seed"])/unit, ref.shape[0], seed)
        factor = unit/abs(np.linalg.det(fit[:2]))**.5
        image = raster[int(r["raster"])//2]
        transform = fit @ image[:2]
        transform[2] += np.array([.5, .5]) @ image[:2]+image[2]
        arcsec_per_pt = unit/abs(np.linalg.det(transform[:2]))**.5
        registrations.append(dict(host=host, reference=r["survey"], panel_peaks=len(a), reference_peaks=len(b),
                                  matches=n, validation=len(residual), median_arcsec=f"{np.median(residual)*factor:.3f}",
                                  p95_arcsec=f"{np.percentile(residual, 95)*factor:.3f}",
                                  arcsec_per_pixel=f"{factor:.4f}", arcsec_per_pt=f"{arcsec_per_pt:.4f}",
                                  affine=" ".join(f"{x:.8f}" for x in transform.flat)))
        for h in FIELDS:
            if h.split("-")[0] != host:
                continue
            require(all("fill-rule" in gold[k] for k in GOLD[h]), "missing region fill")
            shapes = [shapely.Polygon(paths(gold[k])) for k in GOLD[h]]
            if h == "N1365":
                shapes.append(southern_corner(paths(arcs[2]), paths(grey[23])))
            area = shapely.union_all(shapes)
            require(area.is_valid and not area.is_empty and all(g.area > 0 for g in shapes), f"invalid region {h}")
            width = 4 if h in ("N3972", "N1365", "N2442") else 6 if h == "N4258-In" else 5
            overlays[h] = Overlay(wcs, transform, area, width*.263593/2)
            if h in GREY:
                ellipses.append(ellipse(h, paths(grey[GREY[h]]), overlays[h], masks))
    require(set(overlays) == set(FIELDS) and len(ellipses) == 10, "missing overlays")
    return overlays, registrations, ellipses
