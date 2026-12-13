"""Conditional injection and recovery in real, already resampled JWST image patches."""

from dataclasses import dataclass
from hashlib import sha256
from math import log10

import numpy as np
from scipy.ndimage import map_coordinates, maximum_filter, shift
import sep

from edges import in_ellipse
from inputs import CANDIDATE, read_json, require, verify
from mosaic_photometry import center, outside, photometry, quality, smooth_image

HALF = 20
WIDTH = HALF*2+1
N = 1024


def dimming():
    # The host's true-minus-inferred TRGB distance correction has the opposite sign.
    verify(CANDIDATE / "candidate.plumb", "5c9058a9ad9c65a7c0b3d763331749b64ed7d869bb1af0d8fdc925617cde5f58")
    verify(CANDIDATE / "witness.json", "2b31f6a238bd79b291f4fc8c6668f6ffe283dd2967476b6f699501b89690148a")
    x = float(read_json(CANDIDATE / "witness.json")["x"])
    return -2.5*log10((1-.04663*(1+x)**8.389)/(1-.04663))


def stamps(image, xy, radius):
    y, x = np.mgrid[-radius:radius+1, -radius:radius+1]
    X, Y = np.rint(xy).astype(int).T
    return image[Y[:, None, None]+y, X[:, None, None]+x]


def empirical(image):
    label, x, y, ra, dec, bkg, flux, err, nn, extended = image.ref.T
    h, w = image.pixels.shape
    valid = (extended == 0) & (nn >= 8) & (flux/err >= 30)
    valid &= (x > 16) & (x < w-16) & (y > 16) & (y < h-16)
    ids = np.flatnonzero(valid)
    ids = ids[np.argsort(-(flux[ids]/err[ids]))[:512]]
    pos = np.column_stack((x, y))
    mag = photometry(image, pos[ids])
    ids = ids[abs(mag[0]-mag[1]) <= .15]
    patch = stamps(image.pixels, pos[ids], 10)
    take = np.flatnonzero(np.isfinite(patch).all(axis=(1, 2)))[:128]
    patch, ids = patch[take], ids[take]
    require(len(ids) >= 8, f"insufficient PSF references in {image.band}")
    aligned = [shift((pixels*image.jy-bkg[k])/flux[k], (np.rint(pos[k])-pos[k])[::-1],
                     order=3, mode="constant") for pixels, k in zip(patch, ids, strict=True)]
    return np.median(aligned, axis=0), label[ids].astype(int)


def grid_positions(xy):
    return np.column_stack((np.full(len(xy), HALF), np.arange(len(xy))*WIDTH+HALF)) + xy-np.rint(xy)


def normalized_stars(image, template, xy):
    """Scale each subpixel stamp to one unit of total 70%-corrected aperture flux."""
    require(0 < len(xy) <= N and template.shape == (21, 21), "injection work limit or stamp shape")
    phase = xy-np.rint(xy)
    y, x = np.mgrid[-7:8, -7:8]
    dx = x-phase[:, 0, None, None]
    dy = y-phase[:, 1, None, None]
    sample = map_coordinates(template, [dy+10, dx+10], order=3)
    sample[dx*dx+dy*dy > 36] = 0.
    stars = np.zeros((len(xy), WIDTH, WIDTH), dtype="f4")
    stars[:, HALF-7:HALF+8, HALF-7:HALF+8] = np.maximum(0., sample)
    positions = grid_positions(xy)
    total = sep.sum_circle(stars.reshape(-1, WIDTH), *positions.T, image.radii[2], subpix=0)[0]
    require(np.all(total > 0), "invalid reference PSF")
    stars /= (total*image.corrections[2])[:, None, None]
    return stars.reshape(-1, WIDTH)


def locations(sw, lw, row, disk, seed, n=N):
    require(0 < n <= N, "injection work limit")
    rng = np.random.default_rng(seed)
    short, long = [], []
    for _ in range(50):
        p = rng.random((20_000, 2))*(np.array(sw.pixels.shape[::-1])-44)+22
        sky = sw.wcs.all_pix2world(p, 0)
        use = np.flatnonzero(outside(sky, row, disk))
        q = lw.wcs.all_world2pix(sky[use], 0)
        ok = ((q > 22) & (q < np.array(lw.pixels.shape[::-1])-22)).all(axis=1)
        p, q = p[use][ok], q[ok]
        for k in range(0, len(p), n):
            a, b = p[k:k+n], q[k:k+n]
            valid = np.isfinite(stamps(sw.pixels, a, HALF)).all(axis=(1, 2))
            valid &= np.isfinite(stamps(lw.pixels, b, HALF)).all(axis=(1, 2))
            short.extend(a[valid])
            long.extend(b[valid])
            if len(short) >= n:
                return np.array(short[:n]), np.array(long[:n])
    raise ValueError(f"insufficient two-band locations {row['field']}")


@dataclass
class Site:
    xy: np.ndarray
    raw: np.ndarray
    model: np.ndarray
    n_ref: int
    ref_ids: np.ndarray


def site(image, xy):
    kernel, ids = empirical(image)
    model = normalized_stars(image, kernel, xy)
    raw = stamps(image.pixels, xy, HALF).reshape(-1, WIDTH)
    return Site(xy, raw, model, len(ids), ids)


def match_peak(data, initial, local_bg, local_rms):
    """Choose the closest detected maximum within 1.5 SW pixels. Do not recenter on truth."""
    y, x = np.mgrid[-2:3, -2:3].reshape(2, -1)
    xy = np.rint(initial).astype(int)
    X, Y = xy[:, 0, None]+x, xy[:, 1, None]+y
    smoothed = smooth_image(data)
    detected = (smoothed == maximum_filter(smoothed, size=5))[Y, X]
    detected &= ((smoothed[Y, X]-local_bg) >= 5*local_rms) & (local_rms > 0)
    distance = np.hypot(X-initial[:, 0, None], Y-initial[:, 1, None])
    close = detected & (distance <= 1.5)
    choice = np.argmin(np.where(close, distance, np.inf), axis=1)
    idx = np.arange(len(initial)), choice
    cen = center(data, np.column_stack((X[idx], Y[idx])), local_bg[idx])
    return close.any(axis=1), cen


def experiment(sw, lw, row, disk, bg, seed, region, n=N, dump=None):
    a, b = locations(sw, lw, row, disk, seed, n)
    source, target = site(sw, a), site(lw, b)
    start = grid_positions(a)
    local_bg = stamps(bg.back(), a, 2).reshape(n, -1)
    local_rms = stamps(bg.rms(), a, 2).reshape(n, -1)
    m0, c0 = map(float, [row["m115"], row["colour"]])
    A = .86*float(row["E_BV"])
    records = []
    signature = sha256(np.rint(a*1.e6).astype("<i8").tobytes()).hexdigest()
    for mode, delta in (("empty", None), ("centre", 0.), ("dimmer", dimming()), ("bright", -.20), ("faint", .20)):
        da = 0. if delta is None else sw.brightness(m0+A+delta)
        db = 0. if delta is None else lw.brightness(m0+A+delta-c0)
        data = source.raw+da*source.model
        peak, xy = match_peak(data, start, local_bg, local_rms)
        sky = sw.wcs.all_pix2world(a+xy-start, 0)
        pos = grid_positions(b)+lw.wcs.all_world2pix(sky, 0)-b
        short = photometry(sw, xy, data)
        long = photometry(lw, pos, target.raw+db*target.model)
        common = peak & outside(sky, row, disk) & quality(short, long)
        m = short[1]-A
        c = short[1]-long[1]
        fitted = common & in_ellipse(m, c, row)[0]
        standardized = m-m0+.863*(c-c0)
        if mode == "empty":
            prior = peak
        r = dict(field=row["field"], region=region, mode=mode, injected="" if delta is None else f"{delta:.7f}",
                 sites=n, sw_refs=source.n_ref, lw_refs=target.n_ref, peaks=peak.sum(), kept=common.sum(),
                 prior_peak=np.sum(common & prior), ellipse=fitted.sum(), m_error="", c_error="",
                 p16_error="", p84_error="", shared="", lost="", gained="", paired_dm="", paired_std="",
                 clean_shared="", clean_dm="", clean_std="", site_sha256=signature)
        if delta is not None and common.any():
            q = np.percentile(m[common]-m0-delta, [16, 50, 84])
            r.update(m_error=f"{q[1]:.5f}", c_error=f"{np.median(c[common]-c0):.5f}",
                     p16_error=f"{q[0]:.5f}", p84_error=f"{q[2]:.5f}")
        if mode == "centre":
            base, initial_mag, initial_std = common, m, standardized
        if mode in ("dimmer", "bright", "faint"):
            both = base & common
            r.update(shared=both.sum(), lost=np.sum(base & ~common), gained=np.sum(~base & common))
            if both.any():
                r.update(paired_dm=f"{np.median((m-initial_mag)[both]):.7f}",
                         paired_std=f"{np.median((standardized-initial_std)[both]):.7f}")
            clean = both & ~prior
            if clean.any():
                r.update(clean_shared=clean.sum(), clean_dm=f"{np.median((m-initial_mag)[clean]):.7f}",
                         clean_std=f"{np.median((standardized-initial_std)[clean]):.7f}")
        if dump is not None:
            for k, (x, y) in enumerate(a):
                dump.writerow([row["field"], region, mode, k, f"{x:.6f}", f"{y:.6f}", int(peak[k]), int(common[k]),
                               int(fitted[k]), f"{m[k]:.6f}" if peak[k] else "", f"{c[k]:.6f}" if peak[k] else ""])
        records.append(r)
    return records, [(sw.band, source.ref_ids), (lw.band, target.ref_ids)]
