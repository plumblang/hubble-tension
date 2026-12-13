"""Find variable light in N5643 before looking at any individual period or IR flux."""

from dataclasses import dataclass

from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree

from inputs import require
from ir_registration import peak, positions
from uvis_data import inspect

EAST, NORTH = np.meshgrid(np.arange(-8, 9)*.02, np.arange(-10, 11)*.02)
HITS = np.array([bin(i).count("1") for i in range(64)])


def shift(sky, east, north):
    ra, dec = sky.T
    return np.column_stack((ra+east/(3600.*np.cos(np.radians(dec))), dec+north/3600.))


def translation(image, xy, radius, sigma):
    w, h = image.shape[::-1]
    k = ((xy > radius+1) & (xy < np.array([w, h])-radius-1)).all(1)
    x, y = np.rint(xy[k]).astype(int).T
    t = np.arange(-radius, radius+1)
    cube = image[y[:, None, None]+t[None, :, None], x[:, None, None]+t[None, None, :]].astype(float)
    cube = cube[np.isfinite(cube).mean((1, 2)) > .8]
    require(len(cube) >= 100, "too few optical references")
    med = np.nanmedian(cube, axis=(1, 2))[:, None, None]
    mad = np.nanmedian(abs(cube-med), axis=(1, 2))[:, None, None]
    z = np.nan_to_num(np.clip((cube-med)/(mad+1.e-5), -5, 25))
    z -= gaussian_filter(z, (0, 3., 3.))
    z /= np.sqrt(gaussian_filter(z*z, (0, 3., 3.))+1)
    z = gaussian_filter(z, (0, sigma, sigma))
    ok = np.ones(z.shape[1:], bool)
    metrics = np.array([peak(v.sum(0), ok, max(3, radius//4)) for v in (z, z[::2], z[1::2])])
    return len(cube), metrics


@dataclass
class Visit:
    meta: dict
    wcs: WCS
    offset: np.ndarray

    def project(self, sky):
        return self.wcs.all_world2pix(sky, 0)+self.offset

    @property
    def band(self):
        return self.meta["band"]

    @property
    def name(self):
        return self.meta["product"]


def withhold(stars, refs):
    start = positions(stars)
    scale = np.array([np.cos(np.radians(start[:, 1].mean())), 1.])
    dist = cKDTree(start*scale).query(refs*scale)[0]*3600.
    return refs[dist > 2]


def tie(raw, stars, refs, entries, calibration):
    start = positions(stars)
    visits = []
    for name, row in entries.items():
        with fits.open(raw/"uvis5643"/name) as hd:
            details = inspect(hd, name, row, calibration)
            w = WCS(hd[1].header, fix=False)
            image = hd[1].data
            n, m = translation(image, w.all_world2pix(refs, 0), 9, .8)
            offset = m[0, :2]
            separation = np.linalg.norm(m[1, :2]-m[2, :2])
            require(m[0, 2]-m[0, 3] > 4 and separation < 1 and np.max(abs(offset)) < 8,
                    f"unstable UVIS reference peak {name}")
            visits.append(Visit(dict(details, n_ref=n, dx=offset[0], dy=offset[1], peak=m[0, 2],
                                     next=m[0, 3], split=separation), w, offset))
            if len(visits) == 1:
                require(details["band"] == "F350LP", "first white-light epoch")
                xy = w.all_world2pix(start, 0)
                count, peaks = translation(image, xy, 31, 4.)
                require(np.linalg.norm(peaks[1, :2]-peaks[2, :2]) < 2 and peaks[0, 2]-peaks[0, 3] > 3,
                        "unstable N5643 coordinate stack")
                registered = w.all_pix2world(xy+peaks[0, :2]-offset, 0)
                tie = dict(stacked=count, stack_dx=peaks[0, 0], stack_dy=peaks[0, 1],
                           half1_dx=peaks[1, 0], half1_dy=peaks[1, 1], half2_dx=peaks[2, 0], half2_dy=peaks[2, 1],
                           delta_east=np.median((registered[:, 0]-start[:, 0])*np.cos(np.radians(start[:, 1])))*3600,
                           delta_north=np.median(registered[:, 1]-start[:, 1])*3600)
    return visits, registered, tie


def cut(data, x, y, radius):
    t = np.arange(-radius, radius+1)
    i = y[:, None, None]+t[None, :, None]
    j = x[:, None, None]+t[None, None, :]
    valid = (i >= 0) & (i < data.shape[0]) & (j >= 0) & (j < data.shape[1])
    return np.where(valid, data[i.clip(0, data.shape[0]-1), j.clip(0, data.shape[1]-1)], 0)


def search_rates(raw, visit, sky):
    n = 21
    x, y = np.rint(visit.project(sky)).astype(int).T
    with fits.open(raw/"uvis5643"/visit.name) as hd:
        stamps = cut(hd["SCI"].data, x, y, n).astype(float)
        weights = cut(hd["WHT"].data, x, y, n)
        codes = cut(hd["CTX"].data, x, y, n)
    require(codes.min() >= 0 and codes.max() < len(HITS), "unexpected context bits")
    good = np.isfinite(stamps) & (weights > 0) & (HITS[codes] >= 2)
    src = np.where(good, stamps, 0.)
    corrections = []
    for s in (1., 3.):
        coverage = gaussian_filter(good.astype(float), (0, s, s))
        smooth = gaussian_filter(src, (0, s, s))/np.maximum(coverage, 1.e-5)
        corrections.append(np.where(coverage >= .85, smooth, np.nan))
    differential = corrections[0]-corrections[1]
    offsets = np.column_stack((EAST.ravel(), NORTH.ravel()))
    pts = shift(np.repeat(sky, len(offsets), axis=0), *np.tile(offsets, (len(sky), 1)).T)
    coords = visit.project(pts).reshape(len(x), len(offsets), 2)
    indices = np.broadcast_to(np.arange(len(x))[:, None], coords.shape[:2])
    grid = [indices, coords[:, :, 1]-y[:, None]+n, coords[:, :, 0]-x[:, None]+n]
    # Interpolate validity separately so a zero weight on a missing neighbour
    # never contaminates another object's stamp.
    sample = map_coordinates(np.nan_to_num(differential), grid, order=1)
    support = map_coordinates(np.isfinite(differential).astype(float), grid, order=1)
    sample[support < 1.-1.e-10] = np.nan
    return sample*10**(.4*(26.812-visit.meta["zp"]))


def localize(samples, baseline):
    stamps = np.stack(samples)
    require(stamps.shape[1:] == (len(baseline), EAST.size), "N5643 search dimensions")
    enough = np.isfinite(stamps).sum(0) >= 8
    # Masked cells get no score. The interquantile span suppresses single-epoch spikes.
    v = np.where(enough[None, :, :], stamps, 0.)
    lower, upper = np.nanquantile(v, [.15, .85], axis=0)
    metric = np.where(enough, upper-lower, -np.inf)
    best = np.argmax(metric, axis=1)
    amp = metric[np.arange(len(best)), best]
    valid = np.isfinite(amp) & (amp > 0)
    dx, dy = [u.ravel()[best] for u in (EAST, NORTH)]
    new = shift(baseline, dx, dy)
    new[~valid] = np.nan
    amp[~valid] = np.nan
    return new, valid, np.column_stack((dx, dy, amp))
