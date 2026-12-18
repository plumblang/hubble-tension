"""Test whether the quasar counts can be used to infer radial expansion."""

import numpy as np
from scipy.spatial import cKDTree

from equal_boxes import CENTRES, FID, START
from equal_boxes import read as figures
from fluxes import lusso
from local_summary import candidates
from releases import DH, DM, LOW, MODELS, basis, options, pick, unified, write
from spectra_inputs import SIZE, read

PAIRS = {"bao": (706000, 1490000), "target": (700000, 1500000)}
HALF = (10000, 25000, 50000, 75000, 100000)


def micro(z):
    return np.rint(1.0e6 * np.where(np.isfinite(z), z, -2)).astype("int64")


def windows(z, pair, half):
    return tuple((z >= c - half) & (z < c + half) for c in pair)


def flags(d):
    q = d["eBOSST1"].astype("int64")
    core = (q >= 0) & ((q & 1024) != 0)
    date = d["MJD"]
    flux = d["Fi"]
    p = d["Plate"] * 1.0e9 + date * 1.0e4 + d["Fiber"]
    if len(np.unique(p)) != SIZE or not np.array_equal(q, d["eBOSST1"]) or q.min() < -1:
        raise ValueError("object keys or survey mask")
    return {
        "all": np.ones(SIZE, bool),
        "core": core,
        "other": (q >= 0) & ~core,
        "missing": q < 0,
        "targeted_other": (q > 0) & ~core,
        "unset": q == 0,
        "boss": d["Btarg1"] > 0,
        "early": date < 55000,
        "middle": (date >= 55000) & (date < 56800),
        "late": date >= 56800,
        "bright": flux > 10,
        "faint": (flux > 0) & (flux <= 10),
        "no_flux": ~(flux > 0),
    }


def cross(a, d, z):
    idx, ra, dec, red, *_ = lusso(a)

    def xyz(x, y):
        x, y = np.deg2rad(x), np.deg2rad(y)
        return np.column_stack(
            [np.cos(x) * np.cos(y), np.sin(x) * np.cos(y), np.sin(y)]
        )

    tree = cKDTree(xyz(d["RAJ2000"], d["DEJ2000"]))
    rows = []
    overlap = np.zeros(len(z), bool)
    for offset in (0.0, 1.0):
        dist, j = tree.query(xyz((ra + offset) % 360, dec))
        arc = np.rad2deg(2 * np.arcsin(dist / 2)) * 3600
        for k in np.flatnonzero(arc <= 3):
            i = j[k]
            gap = abs(red[k] - d["z"][i])
            keep = red[k] <= 2.5 and arc[k] <= 1 and gap <= 0.01
            if keep and not offset:
                overlap[i] = True
            rows.append(
                [
                    offset,
                    int(idx[k]),
                    red[k],
                    *[int(d[f][i]) for f in ("Plate", "MJD", "Fiber")],
                    d["z"][i],
                    arc[k],
                    gap,
                    int(keep),
                    int(overlap[i] and offset == 0),
                ]
            )
    write(
        a.out / "spectra_matches.csv",
        "ra_offset recno z_flux plate mjd fiber z_selected arcsec abs_dz in_cut excluded",
        rows,
    )
    return overlap


def counts(a, d, mask, measure):
    rows = []
    ml, hl, mh, hh = measure.y
    raw = {}
    for method, z in (("primary", micro(d["z"])), ("pca", micro(d["zPCA"]))):
        for name, pair in PAIRS.items():
            for half in HALF:
                l, h = windows(z, pair, half)
                eligible = (
                    d["q_zPCA"] == 0 if method == "pca" else np.ones(len(z), bool)
                )
                for k, v in mask.items():
                    ok = eligible & v
                    n1, n2 = [int(np.sum(hit & ok)) for hit in (l, h)]
                    raw[method, name, half, k] = (n1, n2)
                    ratio = n2 / n1 if n1 else ""
                    if name == "bao" and n1:
                        r = ratio * (ml / mh) ** 2
                        tilt = r / (hh / hl)
                    else:
                        r = tilt = ""
                    rows.append(
                        [
                            method,
                            name,
                            half / 5e5,
                            k,
                            int(np.sum(ok)),
                            n1,
                            n2,
                            ratio,
                            r,
                            tilt,
                        ]
                    )
    write(
        a.out / "spectra_counts.csv",
        "redshift pair width mask rows N_low N_high high_over_low R_uniform_point n_ratio_for_radial",
        rows,
    )
    return raw


def strata(d, n):
    # Equal solid angle grid with 2n longitude and n sine-latitude cells.
    return np.floor(d["RAJ2000"] / (180 / n)).astype(int) + 2 * n * np.floor(
        (1 + np.sin(np.deg2rad(d["DEJ2000"]))) * (n / 2)
    ).astype(int)


def partition(cells, l, h, first, second):
    if np.any(first & second) or np.any(l & h):
        raise ValueError("overlap")
    n = int(max(cells)) + 1
    return np.stack(
        [
            np.bincount(cells[x & y], minlength=n)
            for x in (first, second)
            for y in (l, h)
        ],
        axis=1,
    )


def compare(counts, positive=True):
    # Pool only common strata. No independent Poisson or redshift law.
    den = np.sum(counts, axis=1)
    ok = np.min(counts, axis=1) > 0
    if not positive:
        cl, ch, rl, rh = counts.T
        ok = (cl + ch > 0) & (rl + rh > 0) & (cl + rl > 0) & (ch + rh > 0)
    v = counts[ok]
    a, b, c, d = v.T
    num = (b * c) / den[ok]
    div = (a * d) / den[ok]
    if not len(v) or not np.sum(div):
        return [
            np.sum(den > 0),
            len(v),
            np.sum(den),
            np.sum(den[ok]),
            *v.sum(axis=0),
            *([""] * 5),
        ]
    local = (b * c) / (a * d) if positive else None
    loo = (
        (sum(num) - num) / (sum(div) - div)
        if len(v) > 1 and sum(div) > max(div)
        else None
    )
    return [
        int(np.sum(den > 0)),
        len(v),
        int(den.sum()),
        int(den[ok].sum()),
        *v.sum(axis=0),
        np.sum(num) / np.sum(div),
        np.median(local) if positive else "",
        int(np.sum(b * c > a * d)),
        np.min(loo) if loo is not None else "",
        np.max(loo) if loo is not None else "",
    ]


def moments(counts):
    # Uniform labels within a stratum, given its margins. Retain zero cells.
    a, b, c, d = counts.T
    ok = (a + b > 0) & (c + d > 0) & (a + c > 0) & (b + d > 0)
    a, b, c, d = counts[ok].astype(float).T
    n = a + b + c + d
    expected = (a + b) * (b + d) / n
    var = (a + b) * (b + d) * (a + c) * (c + d) / (n**2 * (n - 1))
    obs = int(sum(b))
    extra = obs - sum(expected)

    def cantelli(v):
        return v / (v + extra**2) if extra > 0 else 1.0

    return [
        obs,
        sum(expected),
        extra,
        sum(var),
        cantelli(sum(var)),
        cantelli(sum(np.sqrt(var)) ** 2),
    ]


def split(a, d, mask):
    rows, plates, label_test = [], [], []
    l, h = windows(micro(d["z"]), PAIRS["bao"], 50000)
    keys = {
        "whole": np.zeros(SIZE, int),
        "sky6": strata(d, 6),
        "sky12": strata(d, 12),
        "sky24": strata(d, 24),
        "sky48": strata(d, 48),
        "plate": d["Plate"].astype(int),
        "plate_mjd": np.unique(d["Plate"] * 100000 + d["MJD"], return_inverse=True)[1],
    }
    for k, f, g in (
        ("selection", "core", "other"),
        ("eboss", "core", "targeted_other"),
        ("time", "late", "middle"),
        ("flux", "bright", "faint"),
    ):
        for tag, cells in keys.items():
            c = partition(cells, l, h, mask[f], mask[g])
            if tag == "plate" and k == "selection":
                plates.extend([[i, *c[i]] for i in np.flatnonzero(np.sum(c, axis=1))])
            if k == "selection":
                label_test.append([tag, *moments(c)])
            for both in (False, True):
                rows.append([k, tag, "cells" if both else "margins", *compare(c, both)])
    write(
        a.out / "spectra_strata.csv",
        "contrast unit require active common rows retained first_l first_h second_l second_h MH median above_one loo_min loo_max",
        rows,
    )
    write(
        a.out / "spectra_labels.csv",
        "unit core_high expected excess var_if_independent bound_independent bound_unknown",
        label_test,
    )
    write(a.out / "spectra_plates.csv", "plate core_l core_h other_l other_h", plates)


def compare_figure(a, d):
    data, markers = figures(a)
    z = np.sort(micro(d["z"]))
    rows = []
    for i, s in enumerate(START):
        x = round(1e6 * s)
        left, mid = np.searchsorted(z, [x, x + 100000])
        n = mid - left
        lo, hi = z[mid + n - 1 : mid + n + 1]
        r = (lo - x - 100000) / 1.0e5
        rows.append(
            [
                s,
                n,
                r,
                (hi - x - 100000) / 1.0e5,
                int(lo == hi),
                data[i, 1],
                data[i, 2],
                (r - data[i, 1]) / data[i, 2],
            ]
        )
    write(
        a.out / "spectra_boxes.csv",
        "start first_count lower_open upper_closed tied plotted arm residual_over_arm",
        rows,
    )
    # Different footprint and estimator. Normalize the fiducial density to
    # the same total over the displayed bins and compare only its shape.
    knots = np.arange(2, 21) / 10
    counts = np.diff(np.searchsorted(z, micro(knots)))
    volume = np.diff(MODELS["lcdm"].evaluate(knots, [70, FID])[1] ** 3)
    n = counts / volume * (volume @ markers[:, 1]) / counts.sum()
    write(
        a.out / "spectra_density.csv",
        "centre count volume relative_n plotted arm relative_difference",
        [
            [x, c, v, t, b, s, t / b - 1]
            for x, c, v, t, (_, b, s) in zip(
                CENTRES, counts, volume, n, markers, strict=True
            )
        ],
    )


def projected(a, raw, b):
    # The geometric volume and the central rate are different estimands.
    rows = []
    ml, hl, mh, hh = b.y
    for law, s, k, t, _ in candidates(a):
        m = MODELS[k]
        for label, p in PAIRS.items():
            z = np.array(p) / 1e6
            r, I = m.evaluate(z, t)
            v = I**2 * r
            # Transport the transverse and radial BAO central values only
            # through the short gaps, holding this model's shape fixed.
            rt, it = m.evaluate(np.array(PAIRS["bao"]) / 1e6, t)
            low, high = I / it
            lr, hr = r / rt
            transverse = (ml * low / (mh * high)) ** 2
            radial = (hh / hl) * hr / lr
            for half in HALF:
                h = half / 1e6
                edges = m.evaluate(np.r_[z - h, z + h], t)[1].reshape(2, 2)
                volumes = (edges[1] ** 3 - edges[0] ** 3) / 3
                f = volumes / (2 * h * v)
                nl, nh = raw["primary", label, half, "all"]
                ratio = nh / nl * transverse * f[0] / f[1]
                needed = nh / nl * volumes[0] / volumes[1]
                rows.append(
                    [
                        law,
                        s,
                        k,
                        label,
                        2 * h,
                        r[1] / r[0],
                        radial,
                        f[0],
                        f[1],
                        ratio,
                        ratio / radial,
                        needed,
                    ]
                )
    write(
        a.out / "spectra_models.csv",
        "law sample model pair width predicted radial_transported low_window high_window apparent required_n_bao required_n_model",
        rows,
    )


def coordinates(a):
    d, *_ = basis(a)
    return pick(d, (LOW, DM), (LOW, DH)).with_block(
        pick(unified(a)["narrow"], (1.49, DM), (1.49, DH))
    )


def run(a):
    d = read(a)
    masks = flags(d)
    shared = cross(a, d, d["z"])
    masks["exclude_flux_match"] = ~shared
    b = coordinates(a)
    raw = counts(a, d, masks, b)
    split(a, d, masks)
    compare_figure(a, d)
    projected(a, raw, b)


if __name__ == "__main__":
    run(options())
