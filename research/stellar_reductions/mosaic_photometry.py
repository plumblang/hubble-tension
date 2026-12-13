"""Detect F115W peaks and perform forced two-band aperture photometry on the GO 1995 mosaics."""

from dataclasses import dataclass
from hashlib import sha256

import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter
import sep

from edges import ell_radius, in_ellipse, edge_1d, edge_2d
from inputs import require


@dataclass
class Peaks:
    xy: np.ndarray
    snr: np.ndarray
    center: np.ndarray


def center(pix, xy, background):
    """Positive 3 x 3 first moment at a peak, in zero-based detector coordinates."""
    y, x = np.mgrid[-1:2, -1:2].reshape(2, -1)
    values = pix[xy[:, 1, None]+y, xy[:, 0, None]+x]
    excess = np.maximum(0., values-background[:, None])
    total = np.sum(excess, axis=1)
    weights = excess/np.where(total > 0, total, 1.)[:, None]
    return xy + np.column_stack((np.sum(weights*x, axis=1), np.sum(weights*y, axis=1)))


def smooth_image(data):
    return gaussian_filter(data, .8, truncate=3.)


def detect(image):
    sky = smooth_image(image.pixels)
    bg = sep.Background(sky, mask=~np.isfinite(sky), bw=64, bh=64, fw=3, fh=3)
    peak = maximum_filter(sky, size=5) == sky
    bg.subfrom(sky)
    rms = bg.rms()
    peak &= (sky >= 5*rms) & (rms > 0) & np.isfinite(sky)
    peak[:16] = peak[-16:] = False
    peak[:, :16] = peak[:, -16:] = False
    require(0 < np.sum(peak) <= 1_000_000, "empty detection or peak work limit")
    y, x = np.where(peak)
    xy = np.column_stack((x, y))
    snr = sky[y, x] / rms[y, x]
    del rms, sky, peak
    centroid = center(image.pixels, xy, bg.back()[y, x])
    return Peaks(xy, snr, centroid), bg


def sky_ring(pix, xy, inner, outer):
    """Median of integer-centred annuli. Require all sky pixels to be covered."""
    r = int(np.ceil(outer))
    y, x = np.mgrid[-r:r+1, -r:r+1]
    use = (x*x+y*y >= inner*inner) & (x*x+y*y < outer*outer)
    x, y = x[use], y[use]
    output = np.empty(len(xy))
    for k in range(0, len(xy), 4096):
        X, Y = np.rint(xy[k:k+4096]).astype(int).T
        values = pix[Y[:, None]+y, X[:, None]+x]
        output[k:k+len(X)] = np.median(values, axis=1)
    return output


def photometry(image, xy, data=None):
    pix = image.pixels if data is None else data
    h, w = pix.shape
    x, y = xy.T
    valid = (x >= 15) & (x < w-15) & (y >= 15) & (y < h-15)
    sky = sky_ring(pix, xy[valid], image.inner, image.outer)
    mag = np.full((2, len(xy)), np.nan)
    for k in (1, 2):
        r, correction = image.radii[k], image.corrections[k]
        ap = sep.sum_circle(pix, x[valid], y[valid], r, subpix=0)[0]
        flux = (ap-sky*np.pi*r*r)*image.jy*correction
        mag[k-1, valid] = image.magnitude(flux)
    return mag


def outside(sky, row, disk, margin=0.):
    angle = row["halo_arcmin"]
    if hasattr(disk, "contains"):
        return disk.contains(sky, margin)
    if angle == "N/A":
        return disk.distance(sky) >= margin*disk.half_width
    if angle[0].isdigit():
        return ell_radius(sky, disk) >= float(angle)
    require(row["field"] == "N4258-Halo", "unknown spatial rule")
    return np.ones(len(sky), bool)


def quality(short, long):
    return (abs(short[0]-short[1]) <= .25) & (abs(long[0]-long[1]) <= .25)


def summary(peaks, spatial, short, long, row, dump=None, margin=0., figure=False):
    m0, c0 = float(row["m115"]), float(row["colour"])
    red = .86*float(row["E_BV"])
    bw, pct = float(row["kde_mag"]), float(row["percentile"])
    pre = np.isfinite(short[1]) & np.isfinite(long[1])
    good = pre & quality(short, long)
    records = []
    region = "published_radius"
    if row["halo_arcmin"] == "N/A":
        region = {0.: "digitized", -1.: "expanded", 1.: "contracted"}[margin]
    if row["field"] == "N4258-Halo":
        region = "all"
    if figure:
        region = {0.: "journal", -1.: "journal_expanded", 1.: "journal_contracted"}[margin]
    for mode in ("nominal", "all_shapes", "higher_peak", "small_aperture", "colour"):
        if (margin != 0 or figure) and mode != "nominal":
            continue
        j = 0 if mode == "small_aperture" else 1
        m = short[j]-red
        c = short[j]-long[j]-(red if mode == "colour" else 0.)
        keep = pre if mode == "all_shapes" else good
        if mode == "higher_peak":
            keep = keep & (peaks.snr[spatial] >= 7)
        inside, across = in_ellipse(m, c, row)
        take = inside & keep
        near = keep & (np.abs(m-m0) <= .4) & (c >= 1.) & (c <= 2.)
        xy = peaks.xy[spatial][take]
        signature = sha256(xy.astype("<i4").tobytes()).hexdigest()
        results = dict(field=row["field"], region=region, mode=mode, raw_peaks=len(peaks.xy),
                       spatial=spatial.sum(), positive=pre.sum(), kept=keep.sum(),
                       window=near.sum(), ellipse=take.sum(), faint=np.sum(take & (across >= 0)),
                       published=row["n_fit"], c="", mag="", delta_std="", LF="", boundary="",
                       coordinate_sha256=signature)
        if near.any():
            u, v = m[keep]-m0+24.2, c[keep]
            a, b, _, _, _ = edge_2d(u, v, bw, pct)
            lf = edge_1d(u, v, bw, 1.5)
            results.update(c=f"{a:.5f}", mag=f"{m0+b-24.2:.5f}",
                           delta_std=f"{b-24.2+.863*(a-c0):.5f}", LF=f"{m0+lf-24.2:.4f}",
                           boundary=int(abs(b-24.2) >= .4-bw or abs(a-1.5) >= .5-bw))
        records.append(results)
        if mode == "nominal" and dump is not None and margin == 0:
            for k, (x, y) in zip(np.flatnonzero(take), xy, strict=True):
                dump.writerow([row["field"], region, x, y, f"{short[j,k]:.6f}", f"{long[j,k]:.6f}",
                               f"{short[0,k]:.6f}", f"{long[0,k]:.6f}"])
    return records
