"""Resolve competing variability peaks when two blind optical apertures intersect."""

from astropy.coordinates import angular_separation
import numpy as np

from inputs import require
from uvis_flux import optical
from uvis_periods import frequency_grid, phase_gain, power
from uvis_positions import EAST, NORTH, shift


def distance(a, b):
    ra, dec = np.radians(a).T
    rb, db = np.radians(b).T
    return np.degrees(angular_separation(ra, dec, rb, db))*3600


def area_fraction(d, radius):
    """Shared area of two circular source apertures as a fraction of one aperture."""
    require(radius > 0 and np.all(d >= 0), "invalid aperture geometry")
    u = np.minimum(d/(2*radius), 1)
    return 2/np.pi*(np.arccos(u)-u*np.sqrt(1-u**2))


def locate(t, periods, values):
    require(len(t) == 10 and values.shape == (10, EAST.size) and len(periods) == 2,
            "two-period search axes")
    phi = (2*np.pi*t[:, None])/periods
    x = np.column_stack((np.ones(len(t)), np.cos(phi), np.sin(phi)))
    require(np.linalg.cond(x) < 100, "unresolved two-period design")
    keep = np.isfinite(values).all(0)
    require(keep.any(), "no complete overlap series")
    coef = np.linalg.lstsq(x, values[:, keep], rcond=None)[0]
    amp = np.hypot(coef[1], coef[3])
    k = amp.argmax()
    require(amp[k] > 0, "no joint variability")
    cell = np.flatnonzero(keep)[k]
    return EAST.ravel()[cell], NORTH.ravel()[cell], amp[k], np.linalg.cond(x)


def overlaps(raw, calib, white, stars, samples, t, p, center, blind, valid, series):
    valid_idx, = np.where(valid)
    i, j = np.triu_indices(len(valid_idx), 1)
    a, b = valid_idx[i], valid_idx[j]
    d = distance(blind[a], blind[b])
    use = d < 2*.12
    first, second = a[use], b[use]
    k = np.ravel(np.column_stack((first, second)))
    require(len(k) == 4 and len(set(k)) == len(k), "expected two disjoint pairs")
    other = np.arange(len(k)) ^ 1
    u = np.stack([locate(t[:10], p[[i, j]], samples[:, i]) for i, j in zip(k, k[other], strict=True)])
    deblended = shift(center[k], u[:, 0], u[:, 1])
    widths = distance(deblended, deblended[other])
    grid = frequency_grid(t)
    data = [optical(raw, v, deblended, calib) for v in white]
    out = []
    for key in ("rate08", "rate12"):
        rates = np.array([r[key] for r in data]).T
        before = series[key][k]
        require(np.isfinite(rates).all() and np.isfinite(before).all(), "incomplete pair measurements")
        for m, i in enumerate(k):
            n, j = other[m], k[other[m]]
            w = distance(blind[i], blind[j])
            row = dict(equation0=stars[i].index, other0=stars[j].index, estimator=key,
                       P=p[i], other_P=p[j], blind_distance=w, joint_distance=widths[m],
                       east=u[m, 0], north=u[m, 1], amplitude=u[m, 2], condition=u[m, 3])
            for label, curves, dist in (("blind", before, w), ("joint", rates, widths[m])):
                y = curves[m]
                trial = p[[i, j]]
                coh = power(t, y, trial)
                row[label+"_overlap"] = area_fraction(dist, .12 if key == "rate12" else .08)
                row[label+"_correlation"] = np.corrcoef(y, curves[n])[0, 1]
                row[label+"_peak"] = grid[np.argmax(power(t, y, grid))]
                row[label+"_own"] = coh[0]
                row[label+"_other"] = coh[1]
                row[label+"_gain"] = phase_gain(t, y, trial)[0]
            out.append(row)
    return out
