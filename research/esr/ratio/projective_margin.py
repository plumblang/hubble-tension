"""Numerical sensitivity of the projective obstruction to the common ruler."""

from functools import lru_cache

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2

from cluster_fit import table
from geometry import calc, scaled
from high_forest import variants
from joint import MAIN, Bench, ratio
from local_summary import candidates
from menu_refit import AllLimits
from predictions import TAIL
from projective_proof import measurements
from releases import MODELS, options, write
from shear_degeneracy import QUINTIC, Last, Orbit, beta


def costs(a, v, c):
    return v + c * c * a


def quadratics(m, data, cuts, w, R):
    b = beta(w, R)
    if not -0.250000001 < b < 0.250000001:
        raise ValueError("edge outside family")
    parts = []
    for d, cut in zip(data, cuts, strict=True):
        if not scaled(d).all():
            raise ValueError("nonlinear scale")
        p = d.W @ calc(d, *m.evaluate(d.z, [70.0, w, b]))
        y = d.W @ d.y
        a = p @ p
        mu = (p @ y) / a
        v = np.sum((y - p * mu) ** 2)
        parts.append([a / cut, mu, v / cut])
    return np.asarray(parts).T


def minimax(terms, fraction):
    # Solve the convex maximum at a single-block minimum or an intersection.
    a, mu, v = terms
    if fraction is None:
        return mu, v
    f = np.array([1.0, fraction])
    left, right = np.sort(mu / f)

    def q(x):
        return costs(a, v, x * f - mu)

    def slope(x):
        return np.diff(q(x))[0]

    options = [left, right]
    if slope(left) * slope(right) < 0:
        options.append(brentq(slope, left, right, xtol=1.0e-14))
    x = min(options, key=lambda x: max(q(x)))
    return x * f, q(x)


def scan(law, low, fraction):
    def objective(w):
        return max(minimax(law(w), fraction)[1])

    grid = np.linspace(low, 0.95, 241)
    values = np.array([objective(w) for w in grid])
    best = [grid[0], grid[-1]]
    for i in (
        np.flatnonzero((values[1:-1] <= values[:-2]) & (values[1:-1] <= values[2:])) + 1
    ):
        f = minimize_scalar(
            objective,
            bounds=(grid[i - 1], grid[i + 1]),
            method="bounded",
            options={"xatol": 1.0e-12},
        )
        if not f.success:
            raise ValueError("profile")
        best.append(f.x)
    return min(best, key=objective)


def run(args):
    b = Bench(args)
    m = Orbit()
    full = b.blocks["official"]
    projected, chain = measurements(b)
    cuts = (
        chi2.isf(TAIL, len(full.y)),
        next(
            float(r["limit"])
            for r in table(args.out / "family.csv")
            if r["model"] == "lcdm" and r["data"] == "chain"
        ),
    )
    fits = {
        s: ratio(MODELS[k], t)
        for law, s, k, t, _ in candidates(args)
        if law == "continued" and k == QUINTIC
    }
    cases = [(s, fits[s]) for s in MAIN] + [
        ("edge", 0.6233),
        ("close", 0.6234),
        ("near", 0.6236),
    ]
    limits = Last(AllLimits(b), next(iter(variants(args))))
    limits.use(m)
    model = limits.pool.at(m)
    rows, details = [], []
    for key, R in cases:
        low = brentq(lambda w, R=R: beta(w, R) - 0.25, 0.01, 0.95)
        for tag, first in [("projection", projected), ("full", full)]:

            @lru_cache(None)
            def law(w, first=first, R=R):
                return quadratics(m, (first, chain), cuts, w, R)

            for label, frac in (("common", 1.0), ("chain003", 1.003), ("free", None)):
                w = scan(law, low, frac)
                a, mu, v = law(w)
                A, q = minimax(law(w), frac)
                history = np.array([70.0, w, beta(w, R)])
                if abs(ratio(m, history) - R) > 1.0e-12:
                    raise ValueError("incorrect ratio")
                for g, cut, amp, Q in zip((first, chain), cuts, A, q, strict=True):
                    u = amp * calc(g, *m.evaluate(g.z, history)) - g.y
                    if abs((u @ np.linalg.solve(g.cov, u)) / cut - Q) > 1.0e-10:
                        raise ValueError("different quadratic")
                gap = ""
                if max(v) <= 1:
                    h = np.sqrt((1 - v) / a)
                    gap = (mu[1] - h[1]) / (mu[0] + h[0]) - 1
                # Report every original block at the official scale, even for
                # a two-block sensitivity with independent normalizations.
                x = np.r_[history, A[0]]
                slack = limits.scores(x, model)[0]
                if min(slack) > 0:
                    limits.confirm(m, x, slack)
                # 61 tests give 180 inequalities including grid supports.
                if len(slack) != 181:
                    raise ValueError("changed inventory")
                failed = []
                for k, t in zip(limits.labels[:-1], slack[:-1], strict=True):
                    details.append([key, tag, label, k, t])
                    if t < 0:
                        failed.append(k)
                rows.append(
                    [
                        key,
                        R,
                        tag,
                        label,
                        w,
                        history[-1],
                        *A,
                        *q,
                        np.sqrt(max(q)),
                        *mu,
                        *v,
                        gap,
                        len(failed),
                        "|".join(failed),
                    ]
                )
    write(
        args.out / "projective_margin.csv",
        "target R geometry scale omega b official chain loss1 loss2 radius peak1 peak2 floor1 floor2 gap failed_common blocks_common",
        rows,
    )
    write(
        args.out / "projective_stress.csv",
        "target geometry scale block slack_common",
        details,
    )


if __name__ == "__main__":
    run(options())
