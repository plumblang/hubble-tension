"""Purely transverse, finite-interval expansion ratios with no value for the ruler."""

import numpy as np

from contest import KEYS
from direct import P95, Pair
from joint import MAIN, Bench, load_results, ratio
from releases import DM, TARGET, join, options, pick, write
from supplement import recovered
from tracers import dr1_angular


def mean_bounds(a, b, t):
    # Minimum and maximum of mean(1/H) / (1/H(t)) under 0<=s<=2.
    if not a < t < b:
        raise ValueError("centre must be interior")

    def extreme(u, v):
        return (1 + t) ** 2 * (v - u) / ((1 + u) * (1 + v))

    return np.array(
        [(t - a + extreme(t, b)) / (b - a), (extreme(a, t) + b - t) / (b - a)]
    )


def samples(b):
    extra = join(b.d.subset(b.d.z < 0.8), recovered(b.args.out))
    for key, g in [
        ("narrow", b.blocks["narrow"]),
        ("chain", extra),
        ("unified", b.blocks["unified"]),
        ("official", b.d),
        *dr1_angular(b.args),
    ]:
        if key in ("narrow", "chain"):
            z = (0.51, 0.903, 1.299, 1.828)
        elif key == "unified":
            z = (0.51, 0.95, 1.329, 1.828)
        elif key == "official":
            z = (0.51, 0.934, 1.321, 2.33)
        else:
            # The upper angular bin is at 1.49. This interval does not straddle 1.5.
            z = (0.51, 0.93, 1.32, 1.49)
        yield key, pick(g, *[(i, DM) for i in z])


def run(b):
    rows, detail = [], []
    fits = {
        (s, t): load_results(b.args.out, s, t, b.panel(s, t))
        for s in MAIN
        for t in ["absent_rulers", "expanded"]
    }
    for name, g in samples(b):
        z = g.z
        A = np.array([[0, 0, -1, 1], [-1, 1, 0, 0]]) / np.diff(z)[::-2, None]
        v = A @ g.y
        C = A @ g.cov @ A.T
        R = Pair(name, TARGET, v, C, "disjoint bins")

        # If an angular-only difference is poorly determined, never clip an
        # unbounded or negative interval to imitate a successful detection.
        def interval(q, R=R, v=v, C=C):
            try:
                return R.bounds(q)
            except ValueError:
                if min(v**2 / np.diag(C)) > q:
                    raise
                return ["", ""]

        ci = interval(P95)
        correction = ["", ""]
        bound = ["", ""]
        if z[-1] > TARGET[1]:
            correction = (
                mean_bounds(*z[:2], TARGET[0]) / mean_bounds(*z[2:], TARGET[1])[::-1]
            )
            if ci[0] != "":
                bound = correction * ci
        rows.append(
            [
                name,
                *z,
                *v,
                *np.sqrt(np.diag(C)),
                R.rho,
                R.value,
                *interval(1),
                *ci,
                *correction,
                *bound,
            ]
        )
        for (s, t), curves in fits.items():
            for k in KEYS:
                p = curves[k]
                I = p.model.evaluate(z, p.theta)[1]
                y, x = A @ I
                center = ratio(p.model, p.theta)
                detail.append([name, s, t, k, y / x, center, R.cost(y / x)])
    write(
        b.args.out / "transverse.csv",
        "data a b c d slope_hi slope_lo err_hi err_lo rho ratio lo1 hi1 lo95 hi95 factor_min factor_max target_min target_max",
        rows,
    )
    write(
        b.args.out / "transverse_tests.csv",
        "data sample training model window point chi2",
        detail,
    )


if __name__ == "__main__":
    run(Bench(options()))
