"""Deep and shallow DES differential check and contrasts orthogonal to reported corrections."""

import numpy as np
from scipy.stats import norm

from acceleration import MAG, TAIL, centered
from releases import options, write
from sn_calibration import catalogs


def geometry_budget(d, w):
    # F = mu - 5 log10((1+z_hel)*z); under 0<=s<=2, -MAG <= dF/dt <= 0.
    j = np.argsort(d.z)
    if abs(sum(w)) > 1.0e-10:
        raise ValueError("not a contrast")
    dt = np.diff(np.log1p(d.z[j]))
    mass = np.cumsum(w[j][::-1])[::-1][1:]
    return -MAG * sum(dt * np.maximum(mass, 0)), -MAG * sum(dt * np.minimum(mass, 0))


def matched(d, deep, width, split, alone=False):
    use = d.support()
    high = d.z >= split
    unit = 1 / np.diag(d.cov)
    a = np.floor((d.z - 0.1) / width + 1e-8)
    result = []
    for side in [False, True]:
        left = use & (high == side)
        v = np.zeros(len(left))
        for k in np.unique(a[left]):
            rows = left & (a == k)
            if alone:
                rows &= np.array(["+" not in f for f in d.column("FIELD", str)])
            x = unit * (rows & deep)
            y = unit * (rows & ~deep)
            if min(x.sum(), y.sum()) <= 0:
                continue
            prec = 1 / (1 / x.sum() + 1 / y.sum())
            v += prec * (x / x.sum() - y / y.sum())
        if v.max() <= 0:
            raise ValueError("overlap")
        result.append(v / v[v > 0].sum())
    return result[1] - result[0]


def protect(d, labels, X):
    # Minimize no observed distance residual. Only use the proposed response,
    # supplied design columns, redshifts and reported marginal errors.
    z = d.z
    t = np.log1p(z)
    sd = np.sqrt(np.diag(d.cov))
    use = d.support()
    ref = centered(z, sd, use, labels)
    intercept = [(labels == g).astype(float) for g in np.unique(labels[use])]
    design = np.column_stack([*intercept, *X])
    if not np.isfinite(design[use]).all():
        raise ValueError("design fields")
    live = ref != 0
    for _ in range(len(z)):
        A = design[live] / sd[live, None]
        b = t[live] / sd[live]
        beta = np.linalg.lstsq(A, b, rcond=1.0e-11)[0]
        w = np.zeros_like(t)
        w[live] = (b - A @ beta) / sd[live]
        if w.max() < 1.0e-10:
            raise ValueError("lost support")
        bad = ref * w < 0
        if not bad.any():
            break
        live &= ~bad
    if (w * ref < 0).any():
        raise ValueError("orientation")
    w /= w[w > 0].sum()
    if np.max(abs(w @ design)) > 1.0e-9:
        raise ValueError("response mismatch")
    return w


def directions(d, field, deep):
    bias = -d.column("biasCor_mu")
    label = np.zeros(len(bias))
    parts = [bias * deep, bias * ~deep]
    props = [
        d.column("x1"),
        d.column("c"),
        (d.column("HOST_LOGMASS") >= 10).astype(float),
    ]
    yield "base", label, []
    yield "global", label, [bias]
    yield "depth", deep, parts
    yield "depth_props", deep, [*parts, *props]
    yield "field", field, [bias]
    yield "field_depth", field, parts
    yield "field_props", field, [*parts, *props]
    yield (
        "distinct",
        field,
        [bias * (field == f) for f in np.unique(field[d.support()])],
    )
    yield (
        "distinct_props",
        field,
        [*[bias * (field == f) for f in np.unique(field[d.support()])], *props],
    )


def run(args):
    _, d = catalogs(args)
    field = d.column("FIELD", str)
    deep = np.array([("X3" in s or "C3" in s) for s in field])
    bias = -d.column("biasCor_mu")
    raw = d.mu - MAG * (np.log1p(d.hel) + np.log(d.z))
    rows, members = [], []
    for width in [0.01, 0.02, 0.05]:
        for split in [0.30, 0.40, 0.50]:
            for single in [False, True]:
                w = matched(d, deep, width, split, single)
                if max(abs(sum(w[deep])), abs(sum(w[~deep]))) > 1.0e-10:
                    raise ValueError("depth offsets")
                lo, hi = geometry_budget(d, w)
                value = w @ raw
                err = np.sqrt(w @ d.cov @ w)
                beta = w @ bias
                if abs(beta) < 1.0e-5:
                    raise ValueError("weak response")
                low, high = sorted(
                    [
                        1 + (lo - 1.95996398454 * err - value) / beta,
                        1 + (hi + 1.95996398454 * err - value) / beta,
                    ]
                )
                rows.append(
                    [
                        width,
                        split,
                        int(single),
                        sum((w != 0) & deep),
                        sum((w != 0) & ~deep),
                        value,
                        err,
                        lo,
                        hi,
                        beta,
                        value - beta,
                        low,
                        high,
                    ]
                )
                if width == 0.02 and split == 0.4 and not single:
                    members.extend(
                        [
                            ["matched", i, d.ids[i][0], field[i], d.z[i], w[i]]
                            for i in np.flatnonzero(w)
                        ]
                    )
    write(
        args.out / "depth_check.csv",
        "width split single deep shallow difference sigma lower upper bias_column without_column f95_lo f95_hi",
        rows,
    )
    ramps = list(directions(d, field, deep))
    count = 115 + len(ramps) + 2 * len(rows)
    crit = norm.isf(TAIL / count)
    tests = []
    for k, labels, X in ramps:
        w = protect(d, labels, X)
        c, sd, dt, resp = d.contrast(w)
        tests.append(
            [
                k,
                sum((w != 0) & deep),
                sum((w != 0) & ~deep),
                dt,
                c,
                sd,
                c / sd,
                resp,
                w @ (bias * deep),
                w @ (bias * ~deep),
                count,
                crit,
                c - crit * sd,
            ]
        )
        members.extend(
            [[k, i, d.ids[i][0], field[i], d.z[i], w[i]] for i in np.flatnonzero(w)]
        )
    write(
        args.out / "orthogonal.csv",
        "case deep shallow delta_t contrast sigma Z bias_column deep_response shallow_response count cutoff excess",
        tests,
    )
    write(args.out / "depth_members.csv", "case row id field z weight", members)


if __name__ == "__main__":
    run(options())
