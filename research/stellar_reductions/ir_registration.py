"""Tie catalogues to F115W, then use other field stars to register F160W."""

from dataclasses import dataclass

import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.signal import fftconvolve
from scipy.spatial import cKDTree

from inputs import ANCHOR, require


@dataclass
class Tie:
    field: str
    members: list
    sky: np.ndarray
    references: np.ndarray
    offsets: np.ndarray


def positions(stars):
    return np.array([(s.ra, s.dec) for s in stars])


def peak(score, valid, radius):
    masked = np.where(valid, score, -np.inf)
    y, x = np.unravel_index(masked.argmax(), masked.shape)
    height, width = score.shape
    yy, xx = np.ogrid[:height, :width]
    bg = score[valid & ((xx-x)**2+(yy-y)**2 > radius**2)]
    if not len(bg) or np.std(bg) <= 0 or not np.isfinite(masked[y, x]):
        raise ValueError("no usable registration signal")

    def fit(i, j):
        if not (0 < x < width-1 and 0 < y < height-1 and valid[y+i, x+j] and valid[y-i, x-j]):
            return 0.
        a, b = score[y-i, x-j], score[y+i, x+j]
        curvature = 2*score[y, x]-a-b
        return float((b-a)/(2*curvature)) if curvature > 0 else 0.

    return np.array([x-width//2+fit(0, 1), y-height//2+fit(1, 0),
                     (score[y, x]-bg.mean())/bg.std(), (bg.max()-bg.mean())/bg.std()])


def tie_stats(name, scores):
    row = {}
    for key, val in zip(("all", "even", "odd"), scores, strict=True):
        for label, x in zip(("dx", "dy", "peak", "next"), val, strict=True):
            row["_".join([name, key, label])] = f"{x:.3f}" if np.isfinite(x) else ""
    return row


def stack(image, xy, blur):
    n = 78
    idx, = np.where(((xy > 10) & (xy < np.array(image.shape[::-1])-10)).all(1))
    require(len(idx) >= 4, "insufficient mosaic overlap")
    x, y = np.rint(xy[idx]).astype(int).T
    t = np.arange(-n, n+1)
    block = np.pad(image, n, constant_values=np.nan)
    cube = block[y[:, None, None]+n+t[None, :, None], x[:, None, None]+n+t[None, None, :]]
    retain = np.isfinite(cube).mean((1, 2)) > .2
    cube = cube[retain]
    require(len(cube) >= 4, "insufficient usable stamps")
    med = np.nanmedian(cube, axis=(1, 2))[:, None, None]
    mad = np.nanmedian(abs(cube-med), axis=(1, 2))[:, None, None]
    norm = np.where(np.isfinite(cube), np.clip((cube-med)/(mad+1.e-6), -6, 50), 0.)
    v = norm-gaussian_filter(norm, (0, 3, 3))
    v /= np.sqrt(gaussian_filter(v*v, (0, 3, 3))+1.)
    z = gaussian_filter(v, (0, 1, 1))
    z[~np.isfinite(cube)] = 0.
    z = gaussian_filter(z, (0, blur, blur))
    z[~np.isfinite(cube)] = np.nan

    def maximum(a):
        count = np.isfinite(a).sum(0)
        value = np.nansum(a, axis=0)/np.sqrt(np.maximum(count, 1))
        valid = (count >= .75*count.max()) & (np.hypot(t[:, None], t) < 70)
        return peak(value, valid, 7)

    return idx[retain], np.array([maximum(a) for a in (z, z[::2], z[1::2])])


def register(raw, field, image, stars):
    host = field.split("-")[0]
    xy = image.wcs.all_world2pix(positions(stars), 0)
    blur = 5 if host == "N5643" else 0
    k, r = stack(image.pixels, xy, blur)
    std = [line.split() for line in (raw/"h16_t3.txt").read_text().splitlines() if line[:5].strip() == host]
    m, s = [], np.full((3, 4), np.nan)
    if host not in (ANCHOR, "N5643"):
        h16 = np.array([[float(t[2]), float(t[3])] for t in std])
        m, s = stack(image.pixels, image.wcs.all_world2pix(h16, 0), 0)
    if host not in (ANCHOR, "N5643", "N4536"):
        require(np.linalg.norm(s[1, :2]-s[2, :2]) < 1.5 and np.linalg.norm(s[0, :2]-r[0, :2]) < 2
                and s[0, 2]-s[0, 3] > 4, f"weak or inconsistent standards {field}")
        offsets = np.tile(s[0, :2], (len(k), 1))
        method = "H16"
    else:
        require(np.linalg.norm(r[1, :2]-r[2, :2]) < 2 and r[0, 2]-r[0, 3] > 2, f"weak folded tie {field}")
        offsets = r[2-np.arange(len(k)) % 2, :2]
        method = "R22 opposite half"
    adjusted = xy[k]+offsets
    x, y = np.rint(adjusted).astype(int).T
    h, w = image.pixels.shape
    ok = (x >= 0) & (y >= 0) & (x < w) & (y < h)
    ok[ok] &= np.isfinite(image.pixels[y[ok], x[ok]])
    center = image.wcs.all_pix2world(adjusted[ok], 0)
    ref = image.ref
    cut = 1./(3600*np.linalg.svd(image.wcs.pixel_scale_matrix, compute_uv=False).min())
    near = cKDTree(np.vstack((adjusted, xy))).query(ref[:, 1:3])[0] <= cut
    # Match the star *field*, withholding the forced positions plus a one-arcsecond margin.
    tie = Tie(field, [stars[i] for i in k[ok]], center, ref[~near, 3:5], offsets[ok])
    row = dict(field=field, stars=len(stars), stacked=len(k), blur_px=blur, standards=len(m),
               method=method, center_finite=ok.sum(), references=len(ref), excluded=near.sum(),
               **tie_stats("R22", r), **tie_stats("H16", s))
    return tie, row


def project(wcs, sky):
    xy = wcs.wcs_world2pix(sky, 0)
    use = ((xy >= -100) & (xy < 1114)).all(1)
    if use.any():
        xy[use] = wcs.all_world2pix(sky[use], 0)
    return xy


def highpass(frame):
    good = frame.good
    med = np.median(frame.sci[good][::25])
    unit = np.median(frame.err[good][::9])
    clipped = np.clip(frame.sci, med-6*unit, med+100*unit)
    weight = gaussian_filter(good.astype(float), 3)
    bg = gaussian_filter(np.where(good, clipped, 0.), 3)/np.maximum(.001, weight)
    z = np.where(good, clipped-bg, 0)
    scale = np.sqrt(gaussian_filter(z*z, 3)+unit**2)
    return np.clip(gaussian_filter(z/scale, .7), -2, 3)


def correlate(image, coords, limit=90):
    centers = np.array(image.shape)//2
    yy, xx = [slice(c-limit, c+limit+1) for c in centers]
    scores = []
    for pos in (coords[::2], coords[1::2]):
        x, y = pos.T
        a, b = x.astype(int), y.astype(int)
        marks = np.zeros_like(image)
        for i in (0, 1):
            for j in (0, 1):
                np.add.at(marks, (b+j, a+i), (1-abs(x-a-i))*(1-abs(y-b-j)))
        scores.append(fftconvolve(image, marks[::-1, ::-1], mode="same")[yy, xx])
    return np.array([peak(v, np.ones_like(v, bool), 5) for v in (sum(scores), *scores)])


def align(frame, ties):
    def common(tie):
        xy = project(frame.wcs, tie.references)
        return xy[((xy >= 5) & (xy < 1009)).all(1)]

    ref, tie = max(((common(t), t) for t in ties), key=lambda x: len(x[0]))
    metrics = np.full((3, 4), np.nan)
    status = "few references"
    if len(ref) >= 40:
        metrics = correlate(highpass(frame), ref)
        x, y, z, runner = metrics[0]
        if max(abs(x), abs(y)) >= 89:
            status = "boundary"
        elif z < 6 or z-runner < 2:
            status = "weak peak"
        elif np.linalg.norm(metrics[1, :2]-metrics[2, :2]) >= 1.5:
            status = "unstable"
        else:
            status = "aligned"
    return dict(reference_field=tie.field if len(ref) else "", n_reference=len(ref), status=status,
                **tie_stats("FLT", metrics)), metrics[0, :2]
