"""Rate-only diagnostics with an unrestricted scale per reduction, including triples."""

from itertools import combinations

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import chi2

from cluster_fit import table
from continuation import radial
from control_design import FOCUS
from cross_survey import BOSS_H, INVERSE, panels
from high_pairs import split
from joint import Bench
from local_summary import candidates
from releases import DH, MODELS, Block, options, write

CENTRES = [0.3, 1.2, 2.7]
PRIORITY = [0.706, 1.49, 2.81]


def vectors(b):
    yield "bc03", True, b.study.cc
    d = panels(b)
    for key in [
        "sdss",
        "plus",
        "boss",
        "boss_plus",
        "dr14",
        "dr1",
        "official",
        "unified",
        "narrow",
        "expanded",
        "chain",
    ]:
        measure = ("H_scaled" if key == "dr14" else BOSS_H) if key in INVERSE else DH
        use = d[key].role == measure
        if sum(use) < 3:
            raise ValueError(("redshift count", key))
        yield key, key in INVERSE, d[key].subset(use)
    z, y, sd = np.array([(e.z, e.y, e.sigma) for e in split(b.args)]).T
    corr = np.eye(3)
    for r in table(b.args.out / "high_correlations.csv"):
        if r["parameter"] == "alpha_par":
            i, j = np.searchsorted(z, [float(r["low"]), float(r["high"])])
            corr[i, j] = corr[j, i] = float(r["reported"])
    for suffix, cov in [("mock", corr), ("zero", np.eye(3))]:
        top = Block(z, y, cov * np.outer(sd, sd), np.array([DH] * len(z)))
        yield "forest_" + suffix, False, top
        for key in ["official", "narrow", "chain"]:
            g = d[key]
            part = g.subset((g.role == DH) & (g.z < 2.0))
            yield key + "_" + suffix, False, part.with_block(top)


def normalized(measured, shape):
    amp = (shape @ measured) / np.sum(shape**2, axis=-1)
    return np.sum((amp[..., None] * shape - measured) ** 2, axis=-1), amp


def fit_reference(g, direct, y):
    u = (1 + g.z) ** 3 - 1
    white = g.W @ y

    def score(om):
        v = (1 + np.asarray(om)[..., None] * u) ** (0.5 if direct else -0.5)
        return normalized(white, v @ g.W.T)

    x = np.linspace(0, 1, 257)
    costs, amps = score(x)
    if np.min(amps) <= 0:
        raise ValueError("scale sign")
    js = np.flatnonzero((costs[1:-1] < costs[:-2]) & (costs[1:-1] <= costs[2:])) + 1
    best = [(costs[i], x[i]) for i in (0, -1)]
    for i in js:
        r = minimize_scalar(
            lambda t: score(t)[0],
            bounds=(x[i - 1], x[i + 1]),
            method="bounded",
            options={"xatol": 1e-13},
        )
        if not r.success:
            raise ValueError("profile")
        best.append((r.fun, r.x))
    cost, om = min(best)
    if len(js) > 1 or cost > np.min(costs) + 1.0e-10:
        raise ValueError("disconnected profile")

    def limit(endpoint):
        def f(t):
            return score(t)[0] - cost - 1

        return (
            endpoint
            if f(endpoint) <= 0
            else brentq(f, min(om, endpoint), max(om, endpoint))
        )

    return cost, om, score(om)[1], limit(0), limit(1)


def interval(g, direct, size=3):
    # Feasibility at a fixed individual marginal radius and arbitrary
    # dependence. Pairwise intersections of positive scale intervals suffice.
    u = (1 + g.z) ** 3 - 1
    dy = size * np.sqrt(np.diag(g.cov))
    a, b = np.maximum(g.y - dy, 0) ** 2, (g.y + dy) ** 2
    i, j = np.indices((len(u), len(u)))
    v = (a[i] * u[j] - b[j] * u[i]) if direct else (a[i] * u[i] - b[j] * u[j])
    w = b[j] - a[i]
    if np.any(w[v == 0] < 0):
        return 1.0, 0.0
    return max(0, np.max(w[v < 0] / v[v < 0], initial=0)), min(
        1, np.min(w[v > 0] / v[v > 0], initial=1)
    )


def sets(g):
    if not np.all(np.diff(g.z) > 0):
        raise ValueError(g.z)
    yield "all", g
    if len(g.z) > 3:
        j = min(
            combinations(range(len(g.z)), 3),
            key=lambda s: np.linalg.norm(g.z[list(s)] - CENTRES),
        )
        chosen = g.subset(list(j))
        yield "nearest", chosen
        mark = np.isin(g.z, PRIORITY)
        if sum(mark) == 3 and not np.array_equal(chosen.z, PRIORITY):
            yield "ratio_high", g.subset(mark)


def run(b):
    stocks = list(candidates(b.args))
    rows, comparisons, inputs, covariance = [], [], [], []
    for key, direct, raw in vectors(b):
        for i, z in enumerate(raw.z):
            inputs.append([key, int(direct), i, z, raw.y[i], np.sqrt(raw.cov[i, i])])
            for j in range(i + 1):
                covariance.append([key, i, j, raw.cov[i, j]])
        for selection, g in sets(raw):
            n = len(g.z)
            c, om, amp, lo, hi = fit_reference(g, direct, g.y)
            bound = interval(g, direct)
            # Under any specified true matter fraction the amplitude-only
            # residual is chi-square(n-1). Further profiling can only reduce it.
            rows.append(
                [
                    key,
                    selection,
                    n,
                    "|".join(map(str, g.z)),
                    int(direct),
                    om,
                    amp,
                    c,
                    lo,
                    hi,
                    chi2.sf(c, n - 1),
                    *bound,
                ]
            )
            sd = np.sqrt(np.diag(g.cov))
            for law, s, k, t, _ in stocks:
                r = radial(MODELS[k], t, g.z)
                v = 1 / r if direct else r
                chi, a = normalized(g.W @ g.y, g.W @ v)
                if a <= 0 or min(v) <= 0:
                    raise ValueError("model sign")
                gap = np.max(
                    abs(g.y[:, None] * v - v[:, None] * g.y)
                    / (sd[:, None] * v + v[:, None] * sd)
                )
                if gap**2 > chi + 1.0e-7:
                    raise ValueError("box vs norm")
                if (k, law) in FOCUS or law == "menu" or k == "lcdm":
                    vcost, target, *_ = fit_reference(g, direct, a * v)
                else:
                    vcost, target = "", ""
                comparisons.append(
                    [
                        key,
                        selection,
                        law,
                        s,
                        k,
                        a,
                        chi,
                        chi - c,
                        gap,
                        vcost,
                        target,
                    ]
                )
    for name, header, lines in [
        ("inputs", "panel direct i z value sd", inputs),
        ("cov", "panel i j value", covariance),
        (
            "null",
            "panel selection n redshifts direct omega amplitude chi lo1 hi1 tail_ceiling lo3m hi3m",
            rows,
        ),
        (
            "fixed",
            "panel selection law sample model amplitude chi vs_null marginal required_chi required_omega",
            comparisons,
        ),
    ]:
        write(b.args.out / f"radial_{name}.csv", header, lines)


if __name__ == "__main__":
    run(Bench(options()))
