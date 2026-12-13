"""Signed FLT aperture measurements with the local pixel metric and sky controls."""

from dataclasses import dataclass

import numpy as np
import sep

from inputs import require
from ir_frames import RADII
from ir_registration import positions, project


def jacobian(wcs, xy):
    center = wcs.all_pix2world(xy, 0)
    jac = np.stack([wcs.all_pix2world(xy+d, 0)-wcs.all_pix2world(xy-d, 0)
                    for d in (.5*np.eye(2))], axis=2)
    jac[:, 0, :] *= np.cos(np.radians(center[:, 1]))[:, None]
    return jac*3600


def geometry(jac):
    # A circle on the sky maps to an ellipse in distorted detector coordinates.
    vals, vecs = np.linalg.eigh(jac.transpose(0, 2, 1) @ jac)
    require(np.all((vals > .10**2) & (vals < .16**2)), "unexpected FLT scale")
    a, b = 1/np.sqrt(vals).T
    angle = np.arctan2(vecs[:, 1, 0], vecs[:, 0, 0])
    return a, b, (angle+np.pi/2) % np.pi-np.pi/2


@dataclass
class Plane:
    rate: np.ndarray
    area: np.ndarray
    bad: np.ndarray
    sky: float


def setup(frame, pam):
    ok = frame.good
    return Plane(np.where(ok, frame.sci*pam, 0.), pam, (~ok).astype(float),
                 float(np.median(frame.sci[ok])))


def sky_levels(sci, bad, xy, jac):
    x, y = np.rint(xy).astype(int).T
    cy, cx = np.ogrid[-20:21, -20:21]
    u = cx+(x-xy[:, 0])[:, None, None]
    v = cy+(y-xy[:, 1])[:, None, None]
    east, north = [j[:, 0, None, None]*u+j[:, 1, None, None]*v for j in jac.transpose(1, 0, 2)]
    radius = np.hypot(east, north)
    ix, iy = cx+x[:, None, None], cy+y[:, None, None]
    keep = (radius >= 1.2) & (radius <= 2.) & (bad[iy, ix] == 0)
    values = np.where(keep, sci[iy, ix], np.nan)
    capped = np.where(values < 2.5*sci[y, x, None, None], values, np.nan)
    stats = []
    for z, median in ((values, False), (capped, False), (values, True)):
        ok = np.isfinite(z).sum((1, 2)) >= 200
        level = np.full(len(x), np.nan)
        if ok.any():
            level[ok] = (np.nanmedian if median else np.nanmean)(z[ok], axis=(1, 2))
        stats.append(level)
    return np.array(stats).T


def measure(frame, plane, xy, ee):
    # Require the full sky annulus in the frame and no bad area in the source aperture.
    valid = ((xy >= 21) & (xy < 993)).all(1)
    sky = np.full((len(xy), 3), np.nan)
    flux = np.full((len(xy), len(RADII), 3), np.nan)
    if not valid.any():
        return sky, flux
    sub = xy[valid]
    j = jacobian(frame.wcs, sub)
    a, b, theta = geometry(j)
    sky[valid] = sky_levels(frame.sci, plane.bad, sub, j)
    for k, radius in enumerate(RADII):
        def sum_plane(data):
            value, _, flag = sep.sum_ellipse(data, *sub.T, a, b, theta, radius, subpix=0)
            require(not np.any(flag), "ellipse crosses detector edge")
            return value[:, None]
        area = sum_plane(plane.area)
        net = (sum_plane(plane.rate)-area*sky[valid])/ee[k]
        flux[valid, k] = np.where(sum_plane(plane.bad) <= 1.e-8, net, np.nan)
    return sky, flux


def records(frame, pam, ee, ties, offset, name):
    stars = [s for tie in ties for s in tie.members]
    sky = np.vstack([tie.sky for tie in ties])
    xy = project(frame.wcs, sky)+offset
    idx, = np.where(((xy >= 0) & (xy < 1014)).all(1))
    if not len(idx):
        return []
    pos = xy[idx]
    raw = project(frame.wcs, positions([stars[i] for i in idx]))
    grid = np.vstack((pos, raw, pos+[24, 0], pos-[24, 0]))
    plane = setup(frame, pam)
    levels, result = measure(frame, plane, grid, ee)
    flux, naive, east, west = np.split(result, 4)
    output = []
    for n, i in enumerate(idx):
        s = stars[i]
        q = 10**(.4*(frame.zp-s.h_mag))
        output.append(dict(equation0=s.index, product=name, x=pos[n, 0], y=pos[n, 1], q=q,
                           frame_level=plane.sky, mean=levels[n, 0], capped=levels[n, 1], median=levels[n, 2],
                           f13_mean=flux[n, 0, 0], f13_cap=flux[n, 0, 1], f13_med=flux[n, 0, 2],
                           f26_mean=flux[n, 1, 0], f39_mean=flux[n, 2, 0], raw13=naive[n, 0, 0],
                           plus13=east[n, 0, 0], minus13=west[n, 0, 0]))
    return output
