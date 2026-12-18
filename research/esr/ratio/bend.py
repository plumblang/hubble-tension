"""A simultaneous, scale-free test of slopes, with a check of dependence on the last bin."""

from itertools import combinations
from math import ceil, floor

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

from family import blocks
from joint import Bench
from predictions import TAIL
from releases import options, write


def cuts(t, kind, bound, trial):
    # A bound on growth of s = d ln H / dt puts a cap on h_j
    # as a multiple of the geometric interpolation of its neighbours.
    # Linearise the concave cap from above at trial>0.
    i, j, k = np.array(list(combinations(range(len(t)), 3))).T
    a, b = t[j] - t[i], t[k] - t[j]
    r = a / (a + b)
    value = {"s_prime": a * b / 2, "s_difference": a * b / (a + b), "drift": 2.0}[kind]
    slope = (np.log(trial[i]) - np.log(trial[k])) / (a + b)
    left = (1 - r) * np.exp(bound * value - a * slope)
    right = r * np.exp(bound * value + b * slope)
    D = (
        np.eye(len(t))[j]
        - left[:, None] * np.eye(len(t))[i]
        - right[:, None] * np.eye(len(t))[k]
    )
    return D, np.column_stack([i, j, k, slope])


def project(g, kind, bound):
    t = np.log1p(g.z)
    s = np.sqrt(np.diag(g.cov))
    y = g.y
    scale = s / y
    i, j, k = np.array(list(combinations(range(len(t)), 3))).T
    a, b = t[j] - t[i], t[k] - t[j]
    r = a / (a + b)
    cap = {"s_prime": a * b / 2, "s_difference": a * b / (a + b), "drift": 2.0}[
        kind
    ] * bound
    B = (
        np.eye(len(t))[j]
        - (1 - r[:, None]) * np.eye(len(t))[i]
        - r[:, None] * np.eye(len(t))[k]
    )
    G = B * scale
    h = cap - B @ np.log(y)

    def obj(u):
        d = np.expm1(scale * u) / scale
        return 0.5 * d @ d, d * np.exp(scale * u)

    sol = minimize(
        obj,
        np.zeros(len(t)),
        jac=True,
        method="SLSQP",
        bounds=[(-10.0, 10.0)] * len(t),
        constraints={"type": "ineq", "fun": lambda u: h - G @ u, "jac": lambda u: -G},
        options={"ftol": 1.0e-10, "maxiter": 300},
    )
    x = y * np.exp(scale * sol.x)
    D, coeff = cuts(t, kind, bound, x)
    w = np.maximum(sol.multipliers, 0) / x[j]
    weight = w @ D
    score = max(0.0, weight @ y) ** 2 / max(weight @ g.cov @ weight, 1.0e-40)
    if abs(score - 2 * sol.fun) > 1.0e-5 or np.max(G @ sol.x - h) > 1.0e-7:
        raise ValueError((kind, bound, sol.message, score, 2 * sol.fun))
    return score, w, coeff, weight, x


def limit(g, kind, cut):
    actual = project(g, kind, 0)
    if actual[0] <= cut + 1.0e-6:
        return None, actual
    l, u = 0.0, (0.2 if kind == "drift" else 5.0)
    for _ in range(24):
        mid = (l + u) / 2
        if project(g, kind, mid)[0] > cut + 1.0e-6:
            l = mid
        else:
            u = mid
    # Rounded downward. A dual witness at this value suffices.
    unit = 1.0e6 if kind == "drift" else 1.0e5
    v = floor(l * unit) / unit
    ans = project(g, kind, v)
    if ans[0] <= cut:
        raise ValueError(("no witness", kind, cut, v, ans[0]))
    return v, ans


def run(b):
    summaries, edges, absence = [], [], []
    for name, g in blocks(b):
        for i, z in enumerate(g.z):
            sub = g.subset(np.arange(len(g.z)) != i)
            test, _, _, _, near = project(sub, "s_prime", 0.0)
            absence.append(
                [
                    name,
                    z,
                    test,
                    chi2.isf(TAIL, len(sub.z) - 1),
                    chi2.isf(0.05, len(sub.z) - 1),
                ]
            )
        for tail, label in [(TAIL, "strict"), (0.05, "point95")]:
            cut = ceil(chi2.isf(tail, len(g.z) - 1) * 1.0e6) / 1.0e6
            for kind in ["constant", "s_prime", "s_difference", "drift"]:
                if kind == "constant":
                    bound, sol = 0.0, project(g, "s_prime", 0.0)
                else:
                    bound, sol = limit(g, kind, cut)
                score, w, params, weight, near = sol
                if bound is None:
                    raise ValueError((name, kind))
                q = kind if kind != "constant" else "s_prime"
                D0, _ = cuts(np.log1p(g.z), q, bound, near)
                slack = np.max(D0 @ near)
                variance = weight @ g.cov @ weight
                worst = (abs(weight) @ np.sqrt(np.diag(g.cov))) ** 2
                threshold = (score / cut - 1) / (worst / variance - 1)
                summaries.append(
                    [
                        name,
                        label,
                        kind,
                        cut,
                        bound,
                        score,
                        slack,
                        threshold,
                        *weight,
                        *([""] * (8 - len(weight))),
                    ]
                )
                for row, c in zip(params, w, strict=True):
                    if c > 0:
                        i, j, k, slope = row
                        edges.append(
                            [
                                name,
                                label,
                                kind,
                                int(i),
                                int(j),
                                int(k),
                                format(slope, ".17g"),
                                format(c, ".17g"),
                            ]
                        )
    write(
        b.args.out / "bend.csv",
        "data rule test budget bound lower_chi2 max_violation rho_limit "
        + " ".join(f"w{i}" for i in range(8)),
        summaries,
    )
    write(
        b.args.out / "bend_support.csv", "data rule test i j k exponent weight", edges
    )
    write(
        b.args.out / "bend_drop.csv", "data removed lower_chi2 strict point95", absence
    )


if __name__ == "__main__":
    run(Bench(options()))
