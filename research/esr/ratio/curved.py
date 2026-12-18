"""Test non-acceleration for arbitrary spatial curvature, without calibrating a ruler."""

import numpy as np
from scipy.linalg import solve

from acceleration import MAG, primitive
from depth import directions
from releases import DH, DM, Library, options, pick, unified, write
from sn_calibration import catalogs
from transition_proof import SCALE

PIVOT = 0.36
TRIALS = ((0.45, 0.0), (0.60, 0.0), (0.60, 0.01))
LEVEL = 4.2


def distance(t, a, K):
    # Under q >= -a use tau, not ordinary log-redshift, as the integral axis.
    u = primitive(t, -a)
    return np.sinh(np.sqrt(K) * u) / np.sqrt(K) if K else u


def bound(z, a, K):
    T = np.log1p(z)
    u = primitive(T, -a)
    c = np.sqrt(K)
    split = u - np.tanh(c * u) / c
    return split, (1 + z) ** (1 - a) * distance(T, a, K)


def quantize(w, labels):
    ticks = np.rint(w * SCALE).astype(np.int64)
    for f in np.unique(labels[w != 0]):
        jj = np.flatnonzero((labels == f) & (w != 0))
        ticks[jj[np.argmax(abs(w[jj]))]] -= sum(ticks[jj])
    return ticks


def controlled(d, labels, X, goal):
    # Only covariates and reported noise determine support and weights.
    t = np.log1p(d.z)
    live = d.support()
    columns = [(labels == v).astype(float) for v in np.unique(labels[live])]
    design = np.column_stack([*columns, *X])
    if not np.all(np.isfinite(design[live])):
        raise ValueError("design")
    for _ in range(len(live)):
        q = solve(
            d.cov[np.ix_(live, live)],
            np.column_stack([design, goal])[live],
            assume_a="pos",
        )
        A, y = q[:, :-1], q[:, -1]
        beta = np.linalg.lstsq(design[live].T @ A, design[live].T @ y, rcond=1.0e-12)[0]
        w = np.zeros(len(live))
        w[live] = y - A @ beta
        bad = live & (w * (t - PIVOT) <= 0)
        if not bad.any():
            break
        live &= ~bad
    if not w.max() > 0:
        raise ValueError("empty contrast")
    ticks = quantize(w / sum(w[w > 0]), labels)
    if np.max(abs((ticks / SCALE) @ design)) > 1e-10:
        raise ValueError("nuisance response")
    return ticks


def contrasts(args):
    old, new = catalogs(args)
    for tag, d in [("dove", new), ("earlier", old)]:
        t = np.log1p(d.z)
        labels = np.zeros(len(t), int)
        raw = quantize(d.weight(), labels)
        pivot = (max(t[raw < 0]) + min(t[raw > 0])) / 2
        yield tag + "_marginal", d, labels, [], raw, pivot
        yield tag + "_gls", d, labels, [], controlled(d, labels, [], t), PIVOT
    t = np.log1p(new.z)
    field = new.column("FIELD", str)
    deep = np.array(["X3" in f or "C3" in f for f in field])
    for key, groups, X in directions(new, field, deep):
        if key == "distinct_props":
            for tag, goal in [("guard", t), ("guard_log", np.log(t))]:
                yield tag, new, groups, X, controlled(new, groups, X, goal), PIVOT


def observations(args):
    data = Library(args.std).block("desi_dr2_bao")
    for key, z, block in [
        ("dr2", 0.934, data),
        ("eq", 0.903, unified(args)["narrow"]),
    ]:
        yield key, z, pick(block, (z, DH), (z, DM)), pick(data, (2.33, DH))


def projected(g, m):
    w = np.array([m, -1.0])
    v = w @ g.y
    u = np.sqrt(w @ g.cov @ w)
    s = abs(w) @ np.sqrt(np.diag(g.cov))
    return v, u, s, v / u, v / s, v - LEVEL * u, v - LEVEL * s


def run(args):
    candles, members, data, radial = [], [], [], []
    for key, d, groups, X, ticks, pivot in contrasts(args):
        t = np.log1p(d.z)
        if not max(t[ticks < 0]) < pivot < min(t[ticks > 0]):
            raise ValueError("split")
        w = ticks / SCALE
        sigma = np.sqrt(w @ d.cov @ w)
        raw = d.mu - MAG * np.log1p(d.hel)
        off = max(abs(w @ col) for col in X) if X else 0
        for j in np.flatnonzero(ticks):
            members.append(
                [
                    key,
                    j,
                    d.ids[j][0],
                    groups[j],
                    ticks[j],
                    *[format(x, ".17g") for x in (d.z[j], d.hel[j], d.mu[j])],
                ]
            )
        for K, a in TRIALS:
            val = w @ (raw - MAG * np.log(distance(t, a, K)))
            candles.append(
                [
                    key,
                    K,
                    a,
                    pivot,
                    np.count_nonzero(ticks),
                    val,
                    sigma,
                    val / sigma,
                    val - LEVEL * sigma,
                    off,
                ]
            )
    for key, z, g, high in observations(args):
        v = g.y[0] * (1 + z)
        u = np.sqrt(g.cov[0, 0]) * (1 + z)
        y = 3.33 * high.y[0]
        s = 3.33 * np.sqrt(high.cov[0, 0])
        slope = np.log(3.33 / (1 + z))
        lower = np.log((v - LEVEL * u) / (y + LEVEL * s)) / slope
        radial.append([key, z, v, u, y, s, (v - y) / (u + s), lower])
        for K, a in TRIALS:
            split, f = bound(z, a, K)
            if split > min(primitive(c[3], -a) for c in candles):
                raise ValueError("tangent sign")
            data.append([key, z, K, a, split, g.y[1] / g.y[0], f, *projected(g, f)])
    write(
        args.out / "curved_candles.csv",
        "tag K a pivot n contrast sigma Z margin response",
        candles,
    )
    write(
        args.out / "curved_members.csv", "tag index cid group ticks z hel mu", members
    )
    write(
        args.out / "curved_ap.csv",
        "tag z K a pivot_min F lower contrast sigma worst Z Z_worst margin margin_worst",
        data,
    )
    write(
        args.out / "curved_radial.csv",
        "tag z left sigma_left right sigma_right Z_worst q_lower",
        radial,
    )


if __name__ == "__main__":
    run(options())
