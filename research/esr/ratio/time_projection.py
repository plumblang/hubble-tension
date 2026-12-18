"""Finite elapsed times from radial coordinates and clocks without fixing a ruler."""

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

from joint import Bench
from radial_vectors import vectors
from releases import options, write

# isort: split
from observations import K

FOCUS = "narrow_mock"
AGES = {"high": (1.8, 2.2), "low": (0.7, 1.5)}
RULES = ("near", "omit1965", "all")
TAIL = {"ratio": 0.025, "time": 0.0125}


def select(b):
    for name, direct, block in vectors(b):
        if (
            not direct
            and block.z[0] < 0.7
            and block.z[-1] >= 2.2
            and name not in ("forest_zero", "forest_mock")
        ):
            yield name, block


def weights(z, age):
    """Linear lower and upper bounds on the dimensionless time integral."""
    t = np.log1p(z)
    edges = np.r_[-np.inf, (t[:-1] + t[1:]) / 2, np.inf]
    v, w = np.log1p(age)
    out = np.zeros((2, len(z)))
    for i, a in enumerate(t):
        l, h = max(v, edges[i]), min(w, edges[i + 1])
        if h <= l:
            continue
        m = np.clip(a, l, h)
        out[0, i] = m - l + (np.exp(2 * (a - m)) - np.exp(2 * (a - h))) / 2
        out[1, i] = h - m + (np.exp(2 * (a - l)) - np.exp(2 * (a - m))) / 2
    if np.min(out) < 0 or not out[0].sum() <= w - v <= out[1].sum():
        raise ValueError("integral coefficients")
    return out


def match(cc, g, policy):
    a, b = 1 + cc.z, 1 + g.z
    gap = np.abs(np.log(a[:, None] / b))
    j = gap.argmin(axis=1)
    i = np.flatnonzero((gap.min(axis=1) <= 0.06) | (policy == "all"))
    if policy == "omit1965":
        i = i[cc.z[i] < 1.965]
    if len(i) == 0:
        raise ValueError("no matched clocks")
    j = j[i]
    w = a[i] ** 2 / np.diag(cc.cov)[i]
    w /= w.sum()
    x = b[j]
    delta = a[i] / x
    # B is between H_i U_j times the low/high transport factors. Write
    # Y_i=x_j U_j and absorb the rest into the two clock functionals.
    op = np.zeros((2, len(cc.z)))
    op[0, i] = w * np.maximum(1, delta**-2) / x
    op[1, i] = w * np.minimum(1, delta**-2) / x
    q = np.bincount(j, weights=w * x, minlength=len(b))
    # For Y_i/Y_l between x_j/x_k and its reciprocal, the extreme
    # pair sum is x_j/x_k + x_k/x_j. No random Kantorovich range.
    limit = (w @ x) * (w @ (1 / x))
    return op, q, limit, np.column_stack([i, j, w])


def sd(g, a, worst):
    if worst:
        return abs(a) @ np.sqrt(g.cov.diagonal())
    return np.linalg.norm(g.W @ (g.cov @ a))


def project(g, a, b, size, side, worst):
    def pivot(R):
        v = a - R * b
        return v @ g.y + side * size * sd(g, v, worst)

    if b @ g.y <= size * sd(g, b, worst):
        return 0 if side < 0 else np.inf
    if pivot(0) <= 0:
        return 0
    r = (a @ g.y + size * sd(g, a, worst)) / (b @ g.y - size * sd(g, b, worst))
    return brentq(pivot, 0, r * 1.01, xtol=1.0e-15)


def duration(g, cc, w, pair, worst, nominal=True):
    op, q, limit, _ = pair
    n = norm.isf(TAIL["time"]) if nominal else 0
    result = []
    for i, sign in enumerate((-1, 1)):
        num = project(g, w[i], q, n, sign, worst)
        cw = op[i]
        bound = cw @ cc.y - sign * n * sd(cc, cw, worst)
        t = (K * num * (limit if i else 1) / bound) if bound > 0 else np.inf
        result.extend([cw @ cc.y, sd(cc, cw, worst), bound, num, t])
    return result


def run(b):
    times, ratios, shapes, comps, contacts = [], [], [], [], []
    cc = b.study.cc
    for key, g in select(b):
        W = {name: weights(g.z, age) for name, age in AGES.items()}
        for j, z in enumerate(g.z):
            shapes.append([key, j, z, *W["high"][:, j], *W["low"][:, j]])
        for policy in RULES:
            pair = match(cc, g, policy)
            op, q, limit, uses = pair
            for i, j, w in uses:
                i, j = int(i), int(j)
                contacts.append([key, policy, i, j, cc.z[i], g.z[j], w, *op[:, i]])
            for j, v in enumerate(q):
                if v > 0:
                    comps.append([key, policy, j, g.z[j], v])
            for error, worst, nominal in [
                ("centres", False, False),
                ("reported", False, True),
                ("any", True, True),
            ]:
                for age, w in W.items():
                    times.append(
                        [
                            key,
                            age,
                            policy,
                            error,
                            len(uses),
                            limit,
                            *duration(g, cc, w, pair, worst, nominal),
                        ]
                    )
                if policy == "near":
                    cut = norm.isf(TAIL["ratio"]) if nominal else 0
                    row = [key, error]
                    for w in W.values():
                        row.extend(
                            w @ g.y
                            + np.array([-1, 1])
                            * cut
                            * np.array([sd(g, u, worst) for u in w])
                        )
                    for i, sign in enumerate((-1, 1)):
                        row.append(
                            project(g, W["high"][i], W["low"][1 - i], cut, sign, worst)
                        )
                    ratios.append(row)
    for label, header, rows in [
        ("weights", "panel index z early_lo early_hi late_lo late_hi", shapes),
        (
            "match",
            "panel policy clock_index ruler_index clock_z ruler_z weight X_high X_low",
            contacts,
        ),
        ("scale", "panel policy index z Y", comps),
        (
            "ratio",
            "panel errors early_lo early_hi late_lo late_hi ratio_lo ratio_hi",
            ratios,
        ),
        (
            "projection",
            "panel age policy errors n factor X_high sigma_high upper_clock lower_ratio lower_Gyr X_low sigma_low lower_clock upper_ratio upper_Gyr",
            times,
        ),
    ]:
        write(b.args.out / f"time_{label}.csv", header, rows)


if __name__ == "__main__":
    run(Bench(options()))
