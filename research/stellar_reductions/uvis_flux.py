"""Fixed-position optical light curves and independent infrared centroid controls."""

from astropy.io import fits
import numpy as np
import sep

from inputs import require
import ir_frames
import ir_photometry
from ir_registration import Tie, align, positions, project
from uvis_data import H
from uvis_positions import HITS, cut


def optical(raw, visit, sky, calib):
    n = 15
    xy = visit.project(sky)
    x, y = np.rint(xy).astype(int).T
    with fits.open(raw/"uvis5643"/visit.name) as hd:
        stamps = cut(hd["SCI"].data, x, y, n).astype(float)
        weights = cut(hd["WHT"].data, x, y, n)
        codes = cut(hd["CTX"].data, x, y, n)
        scale = hd[0].header["D001SCAL"]
    require(codes.min() >= 0 and codes.max() < 2**(2*visit.meta["n_frame"]), "unknown context mask")
    context = codes[:, n, n]
    # FLUXCORR has already multiplied the UVIS2 rates by PHTRATIO.
    chip1, chip2 = (context & 42) != 0, (context & 21) != 0
    chip = chip1.astype(int)+2*chip2.astype(int)
    ok = np.isfinite(stamps) & (weights > 0) & (codes > 0)
    tx, ty = (xy-np.column_stack((x, y))).T
    iy, ix = np.ogrid[-n:n+1, -n:n+1]
    dist = np.hypot(ix-tx[:, None, None], iy-ty[:, None, None])*scale
    use = ok & (dist >= .24) & (dist <= .48)
    count = use.sum((1, 2))
    sky_ok = count >= 150
    sky_values = np.where(use, stamps, np.nan)
    mean, med = np.full(len(x), np.nan), np.full(len(x), np.nan)
    if sky_ok.any():
        mean[sky_ok] = np.nanmean(sky_values[sky_ok], axis=(1, 2))
        med[sky_ok] = np.nanmedian(sky_values[sky_ok], axis=(1, 2))
    result = dict(x=xy[:, 0], y=xy[:, 1], ctx=context, n_center=HITS[context], chip=chip,
                  n_sky=count, sky_mean=mean, sky_median=med)
    # Stack disjoint cutouts vertically. Even the widest aperture fits within each.
    cx, cy = tx+n, ty+n+np.arange(len(x))*(2*n+1)
    norm = 10**(.4*(calib[visit.band, 1][0]-visit.meta["zp"]))
    for r, key in ((.08, "rate08"), (.12, "rate12"), (.16, "rate16")):
        def integrate(cube):
            value, _, flag = sep.sum_circle(cube.reshape(-1, 2*n+1), cx, cy, r/scale, subpix=0)
            require(not np.any(flag), "UVIS cutout truncation")
            return value
        clean = (integrate((~ok).astype(float)) <= 1.e-8) & (HITS[context] >= 2) & (chip1 ^ chip2) & sky_ok
        flux = integrate(np.where(ok, stamps, 0.))
        ee = np.where(chip1, calib[visit.band, 1][2][r], calib[visit.band, 2][2][r])
        area = np.pi*(r/scale)**2
        result[key] = np.where(clean, (flux-mean*area)*norm/ee, np.nan)
        if key == "rate12":
            result["rate12_median"] = np.where(clean, (flux-med*area)*norm/ee, np.nan)
    return result


def infrared(raw, fetch, stars, refs, sky, baseline, valid):
    by_host, entries, pam, ee, zp = ir_frames.sources(raw, fetch, host=H)
    require(len(entries) == 18 and stars == by_host[H], "N5643 infrared scope")
    k, = np.where(valid)
    corrected = sky[k]
    reflected = 2*baseline[k]-corrected
    pts = np.vstack((corrected, baseline[k], reflected, positions(stars)[k]))
    fluxes, diagnostics = [], []
    tie = Tie(H, [], np.empty((0, 2)), refs, np.empty((0, 2)))
    for name, row in entries.items():
        frame = ir_frames.read(raw, name, row, zp)
        d, offset = align(frame, [tie])
        require(d["status"] == "aligned", f"no F160W field tie {name}")
        xy = project(frame.wcs, pts)+offset
        pl = ir_photometry.setup(frame, pam)
        _, flux = ir_photometry.measure(frame, pl, xy, ee)
        q = 10**(.4*(frame.zp-np.array([stars[i].h_mag for i in k])))
        diagnostics.append(dict(product=name, dx=offset[0], dy=offset[1], n=d["n_reference"],
                                z=d["FLT_all_peak"], second=d["FLT_all_next"]))
        for j in (0, 1):
            values = np.stack(np.split(flux[:, j, 0], 4), axis=1)
            for i, index in enumerate(k):
                fluxes.append(dict(equation0=stars[index].index, product=name, radius=ir_frames.RADII[j], q=q[i],
                                   refined=values[i, 0], common=values[i, 1], reflected=values[i, 2], raw=values[i, 3]))
    return diagnostics, fluxes
