"""Flat-geometry alternative without a common ruler, a candle or a clock.

F=D_M/D_H obeys F'=1+sF/(1+z). Extreme derivatives join the two arcs
F=x+beta and F=alpha*x*x-x, with x=1+z. See the argument in the study.
"""

import itertools
from dataclasses import dataclass

import numpy as np
from scipy.integrate import quad
from scipy.stats import chi2

from direct import fieller
from joint import MAIN, Bench, load_results, ratio
from joint_shape import History
from releases import AP, DH, DM, TARGET, Block, options, pick, write


class Ratios(History):
    def __init__(self, d, cc=None):
        self.observations = d
        z = np.array([p.z for p in d])
        # Placeholder block supplies coordinates only. No Gaussian on divided values.
        block = Block(z, np.ones(len(z)), np.eye(len(z)), np.repeat(AP, len(z)))
        super().__init__(cc, block)
        self.y, self.v, self.c, self.u = map(
            np.array,
            zip(*[(p.y, p.c[0, 0], p.c[0, 1], p.c[1, 1]) for p in d], strict=True),
        )

    def geometry_cost(self, x):
        a, b = self.y.T
        dev = a - x * b
        var = self.v + x * x * self.u - 2 * x * self.c
        g = dev / var
        return dev @ g, 1.0, -2 * (g * b + (x * self.u - self.c) * g**2)


def pairs(d):
    for z in np.unique(d.z):
        if not np.any((d.z == z) & (d.role == DH)):
            continue
        sub = pick(d, (z, DM), (z, DH))
        yield Contrast(z, sub.y, sub.cov)


@dataclass
class Contrast:
    z: float
    y: np.ndarray
    c: np.ndarray

    def __post_init__(self):
        if min(self.y) <= 0 or np.any(~np.isfinite(self.y)):
            raise ValueError("AP coordinates")
        np.linalg.cholesky(self.c)

    @property
    def value(self):
        return self.y[0] / self.y[1]

    def bounds(self, q):
        return fieller(self.y, self.c, q)


def propagate(z, box, query):
    u = 1 + np.asarray(z)
    v = (1 + np.atleast_1d(query))[:, None]
    a = v - u

    def flow(value):
        return np.stack([value + a, (value + u) * (v / u) ** 2 - v])

    l, h = box.T
    lowest = flow(l).min(axis=0).max(axis=1)
    highest = flow(h).max(axis=0).min(axis=1)
    if np.any(lowest > highest + 1e-9):
        raise ValueError("inconsistent anisotropy intervals")
    return lowest, highest


def join_arcs(a, b, left, right, upper_F):
    x, y = 1 + a, 1 + b
    if upper_F:
        alpha = (left + x) / x**2
        beta = right - y
    else:
        alpha = (right + y) / y**2
        beta = left - x
    t = (1 + np.sqrt(max(0.0, 1 + alpha * beta))) / alpha
    if not x - 1e-7 <= t <= y + 1e-7:
        raise ValueError(("invalid switch", x, y, left, right, t))
    t = min(max(x, t), y)
    q = (x / t) ** 2 if upper_F else (t / y) ** 2

    def inv(u):
        return 1 / ((alpha * u - 1) * u if (u < t) == upper_F else u + beta)

    check = quad(inv, x, y, points=[t], epsabs=1e-13)[0]
    if abs(q - left / right * np.exp(check)) > 1e-9:
        raise ValueError("AP identity")
    return q, t - 1


def sharp(z, box, at=TARGET):
    # Add distance zero, propagate all constraints to both endpoints.
    z = np.r_[0.0, z]
    box = np.vstack([np.zeros(2), box])
    a, b = at
    knots = np.unique(np.r_[a, z[(z > a) & (z < b)], b])
    lo, hi = propagate(z, box, knots)
    edges, paths = [], []
    for extremum, start in [("min", lo[0]), ("max", hi[0])]:
        lower, upper = propagate(np.r_[z, a], np.vstack([box, [start, start]]), knots)
        f = upper if extremum == "min" else lower
        if np.any(f <= 0):
            raise ValueError("nonpositive F")
        value = 1.0
        for j, (left, right) in enumerate(itertools.pairwise(f)):
            q, t = join_arcs(knots[j], knots[j + 1], left, right, extremum == "min")
            paths.append([extremum, knots[j], knots[j + 1], left, right, t, q])
            value *= q
        edges.append(value)
    return edges, paths


def panels(b):
    for name, g in [
        ("eq2", b.blocks["narrow"]),
        ("official", b.blocks["official"]),
        ("unified", b.blocks["unified"]),
    ]:
        values = list(pairs(g))
        yield name, [p for p in values if 0.6 < p.z < 1.6]
        yield name + "_full", values
    for key in ("dr16_bao", "dr16_plus"):
        yield key, list(pairs(b.blocks[key]))


def run(b):
    args = b.args
    rows, stats, paths, raw, scores = [], [], [], [], []
    fits = {
        s: load_results(args.out, s, "expanded", b.panel(s, "expanded")) for s in MAIN
    }
    for name, d in panels(b):
        z = np.array([p.z for p in d])
        mid = np.array([p.value for p in d])
        if len(z) != len(np.unique(z)):
            raise ValueError("unmatched pairs")
        q = chi2.ppf(1 - 0.05 / len(z), 1)
        bounds = np.array([p.bounds(q) for p in d])
        for loc, F, end in zip(z, mid, bounds, strict=True):
            raw.append([name, loc, F, *end])
        native = (z[0], z[-1]) if not name.endswith("_full") else None
        for coordinates, target in [("target", TARGET), ("native", native)]:
            if target is None:
                continue
            for label, box in [
                ("centres", np.column_stack((mid, mid))),
                ("simultaneous95", bounds),
            ]:
                try:
                    r, w = sharp(z, box, target)
                except ValueError as exc:
                    if not (
                        str(exc) == "inconsistent anisotropy intervals"
                        and label == "centres"
                    ):
                        raise
                    rows.append(
                        [name, coordinates, *target, label, "infeasible", "", ""]
                    )
                    continue
                rows.append([name, coordinates, *target, label, "feasible", *r])
                paths.extend([name, coordinates, label, *v] for v in w)
        for clocks in [False, True]:
            p = Ratios(d, b.study.cc if clocks else None)
            best, spread = p.fit()
            for key, budget in [
                ("plus1", 1.0),
                ("plus3.84", chi2.ppf(0.95, 1)),
                ("plus9", 9.0),
            ]:
                l, h = p.endpoints(best, budget)
                stats.append(
                    [
                        name,
                        int(clocks),
                        key,
                        best.cost,
                        spread,
                        l.R,
                        h.R,
                        l.cost,
                        h.cost,
                    ]
                )
            for sample in MAIN:
                for k in ("lcdm", "p1_148", "b4_05_12345"):
                    r = fits[sample][k]
                    x = ratio(r.model, r.theta)
                    v = p.optimize(best.t, fixed=x)
                    u, I = r.model.evaluate(z, r.theta)
                    scores.append(
                        [
                            name,
                            int(clocks),
                            sample,
                            k,
                            x,
                            v.cost - best.cost,
                            p.geometry_cost(I / u)[0],
                        ]
                    )
        print(name, rows[-1][-2:], stats[-6][5:7], flush=True)
    write(
        args.out / "ap_limits.csv",
        "sample endpoints z1 z2 inputs outcome lower upper",
        rows,
    )
    write(args.out / "ap_observations.csv", "sample z F family_lo family_hi", raw)
    write(
        args.out / "ap_paths.csv",
        "sample endpoints inputs extremum a b Fa Fb switch R",
        paths,
    )
    write(
        args.out / "ap_profiles.csv",
        "sample clocks budget chi2 start_spread low high low_cost high_cost",
        stats,
    )
    write(
        args.out / "ap_targets.csv",
        "sample clocks panel model R extra_chi2 fixed_ap_chi2",
        scores,
    )


if __name__ == "__main__":
    run(Bench(options()))
