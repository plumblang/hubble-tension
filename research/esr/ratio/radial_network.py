"""Project overlapping rate releases onto a point ratio with arbitrary shared errors."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import pairwise, permutations
from math import exp, log, log1p, sqrt

import numpy as np
from scipy.optimize import linprog
from scipy.stats import norm

from cluster_fit import table
from heritage import FIDS, SPEED
from releases import options, write
from time_envelopes import Box
from time_projection import AGES

# isort: split
from observations import K

TARGET = (0.7, 1.5)
PAIR = (0.706, 1.49)
RANGES = {
    "bounded": (0.0, 2.0),
    "matter_cap": (0.0, 1.5),
    "wider": (-1.0, 3.0),
    "unrestricted": None,
}
MODES = ("free", "common", "one_percent", "three_percent", "contrasts")
ALLOW = {"one_percent": 0.01, "three_percent": 0.03}
LOCKED = (
    "official",
    "narrow_mock",
    "bc03",
    "legacy",
    "wide",
    "all",
    "without_dr2",
    "remove_pair",
    "remove_neighbourhood",
)
THRESHOLDS = (1.0, 1.959963984540054, 3.0)
TOL = 2.0e-11


def label(z):
    return "h" + str(float(z))


@dataclass(frozen=True)
class Value:
    key: str
    panel: str
    i: int
    direct: bool
    z: float
    value: float
    sd: float

    @property
    def shift(self):
        if self.direct and self.panel != "bc03":
            if self.panel not in ("boss", "boss_plus", "dr14"):
                raise ValueError("fiducial ruler transfer not specified")
            return log(FIDS / SPEED)
        return 0.0


def inputs(out):
    data = defaultdict(list)
    for r in table(out / "radial_inputs.csv"):
        key = r["panel"]
        data[key].append(
            Value(
                key + "." + r["i"],
                key,
                int(r["i"]),
                bool(int(r["direct"])),
                float(r["z"]),
                float(r["value"]),
                float(r["sd"]),
            )
        )
    cov = {}
    for r in table(out / "radial_cov.csv"):
        key, i, j = r["panel"], int(r["i"]), int(r["j"])
        cov[key, i, j] = cov[key, j, i] = float(r["value"])
    for k, v in data.items():
        if len({q.direct for q in v}) != 1 or len({q.z for q in v}) != len(v):
            raise ValueError("ambiguous redshift or direction")
        if any(
            q.i != i or abs(q.sd**2 / cov[k, i, i] - 1) > 1e-8 for i, q in enumerate(v)
        ):
            raise ValueError("axis mismatch")
    return dict(data), cov


def groups(data):
    for k in data:
        yield k, [k]
    legacy = ["sdss", "plus", "boss", "boss_plus", "dr14"]
    yield "legacy", legacy
    yield "without_dr2", ["bc03", "dr1", *legacy]
    yield "narrow_clocks", ["bc03", "narrow_mock"]
    yield "wide", ["bc03", "dr1", "narrow_mock", *legacy]
    yield "rulers", [k for k in data if k != "bc03"]
    yield "all", list(data)


def panels(data):
    for name, keys in groups(data):
        yield name, [data[k] for k in keys]
    for name in ("remove_pair", "remove_neighbourhood"):

        def use(x, name=name):
            if name == "remove_pair":
                return x.z not in PAIR
            return min(abs(x.z - z) for z in TARGET) > 0.10 + 1.0e-9

        blocks = [[q for q in values if use(q)] for values in data.values()]
        yield name, [v for v in blocks if len(v) >= 2]


def upper(x, y, t, cov):
    # Largest admissible x/y by inversion of the fixed Gaussian contrast.
    # If zero is possible for the denominator this side is not bounded.
    a = y.value**2 - (t * y.sd) ** 2
    b = x.value * y.value - t * t * cov
    c = x.value**2 - (t * x.sd) ** 2
    if y.value <= t * y.sd:
        return None
    # Expand the discriminant before subtraction. This vanishes exactly at t=0.
    delta = t * sqrt(
        (x.sd * y.value) ** 2
        + (y.sd * x.value) ** 2
        - 2 * cov * x.value * y.value
        - t * t * ((x.sd * y.sd) ** 2 - cov * cov)
    )
    root = (b + delta) / a if b >= 0 else c / (b - delta)
    if not root > 0:
        raise ValueError("positive Fieller limit required")
    return log(root)


@dataclass(frozen=True)
class Edge:
    tail: str
    head: str
    length: float
    source: str


def survey(sets, cov, mode, t):
    for values in sets:
        key = values[0].panel
        if mode == "contrasts":
            for a, b in permutations(values, 2):
                v = upper(a, b, t, cov[key, a.i, b.i])
                if v is not None:
                    i, j = (a, b) if a.direct else (b, a)
                    yield Edge(label(j.z), label(i.z), v, a.key + "/" + b.key)
            continue
        s = "scale_" + key
        if key != "bc03":
            if mode == "common":
                s = "ruler"
            elif mode in ALLOW:
                yield Edge("ruler", s, ALLOW[mode], "drift")
                yield Edge(s, "ruler", ALLOW[mode], "drift")
            elif mode != "free":
                raise ValueError(mode)
        for q in values:
            low, high = q.value - t * q.sd, q.value + t * q.sd
            h = label(q.z)
            if q.direct:
                yield Edge(s, h, log(high) + q.shift, q.key + "+")
                if low > 0:
                    yield Edge(h, s, -log(low) - q.shift, q.key + "-")
            else:
                yield Edge(h, s, log(high), q.key + "+")
                if low > 0:
                    yield Edge(s, h, -log(low), q.key + "-")


def links(sets, cov, mode, t, slope):
    z = sorted({*TARGET, *PAIR, *AGES["high"], *(r.z for v in sets for r in v)})
    edges = list(survey(sets, cov, mode, t))
    if slope is not None:
        a, b = slope
        for x, y in pairwise(z):
            dt = log1p(y) - log1p(x)
            edges.append(Edge(label(x), label(y), b * dt, "max_slope"))
            edges.append(Edge(label(y), label(x), -a * dt, "min_slope"))
    return z, edges


class Graph:
    def __init__(self, z, edges):
        self.z = z
        self.keys = sorted(
            {*(label(v) for v in z), *(e.head for e in edges), *(e.tail for e in edges)}
        )
        self.ids = {k: i for i, k in enumerate(self.keys)}
        self.edges = edges
        n = len(self.keys)
        self.u = np.array([self.ids[e.tail] for e in edges])
        self.v = np.array([self.ids[e.head] for e in edges])
        self.w = np.array([e.length for e in edges])
        d = np.full((n, n), np.inf)
        np.fill_diagonal(d, 0.0)
        np.minimum.at(d, (self.u, self.v), self.w)
        for j in range(n):
            d = np.minimum(d, d[:, [j]] + d[[j]])
            if min(np.diag(d)) < -TOL:
                self.d = None
                return
        self.d = d

    def interval(self, pair):
        i, j = [self.ids[label(z)] for z in pair]
        return exp(-self.d[i, j]), exp(self.d[j, i])

    def path(self, s, t):
        i, j = self.ids[s], self.ids[t]
        target = self.d[i, j]
        if not np.isfinite(target):
            return []
        q = [(i, [])]
        seen = {i}
        for k, path in q:
            if k == j:
                if abs(sum(self.w[path]) - target) > 1e-8:
                    raise ValueError("wrong path length")
                return path
            for p in np.flatnonzero(self.u == k):
                l = self.v[p]
                if (
                    l not in seen
                    and abs(self.d[i, k] + self.w[p] + self.d[l, j] - target) < 1e-10
                ):
                    q.append((l, path + [int(p)]))
                    seen.add(l)
        raise ValueError("missing extremal path")

    def witness(self, s):
        x = self.d[self.ids[s]]
        if (
            not np.all(np.isfinite(x))
            or np.max(x[self.v] - x[self.u] - self.w) > 1.0e-9
        ):
            raise ValueError("cannot attain endpoint")
        return x

    def dual_check(self, pair):
        # Independent LP with no discretization between the listed redshifts.
        M = np.eye(len(self.keys))
        i, j = [self.ids[label(z)] for z in pair]
        A = M[self.v] - M[self.u]
        lo, hi = self.interval(pair)
        for p, s in [(1, lo), (-1, hi)]:
            result = linprog(
                p * (M[i] - M[j]), A, self.w, bounds=(None, None), method="highs"
            )
            if not result.success or abs(exp(p * result.fun) - s) > 1e-8:
                raise ValueError("LP mismatch")

    def elapsed(self):
        j = self.ids["scale_bc03"]
        ix = [self.ids[label(z)] for z in self.z]
        # Fix the clock offset to zero. Shortest paths give simultaneous
        # extrema of the inverse rates at all observed redshifts.
        lo = np.exp(-self.d[j, ix])
        hi = np.exp(self.d[ix, j])
        if not np.all(np.isfinite(hi)):
            raise ValueError("unbounded clock envelope")
        box = Box(np.array(self.z), lo, hi, np.zeros(len(lo), bool), 2.0)
        return [
            K * box.curve(interval, 1.0, sign)[0]
            for interval in AGES.values()
            for sign in (-1, 1)
        ]


def cycle(g):
    # Recover one negative cycle using predecessor edges. No likelihood sum.
    n = len(g.keys)
    d = np.zeros(n)
    pred = np.full(n, -1, dtype=int)
    for _ in range(n):
        vals = d[g.u] + g.w
        u = d.copy()
        np.minimum.at(d, g.v, vals)
        ind = np.flatnonzero((vals == d[g.v]) & (vals < u[g.v]))
        pred[g.v[ind]] = ind
        if not len(ind):
            raise ValueError("negative cycle expected")
    v = g.v[ind[0]]
    for _ in range(n):
        if pred[v] < 0:
            raise ValueError("unreachable cycle")
        v = g.u[pred[v]]
    i = v
    result = []
    while True:
        j = pred[v]
        if j < 0 or len(result) > n:
            raise ValueError("bad cycle")
        result.append(j)
        v = g.u[j]
        if v == i:
            break
    if not sum(g.w[result]) < 0:
        raise ValueError("nonnegative cycle")
    return result[::-1]


def bands(sets, cov, mode, slope):
    count = sum(
        len(v) * (len(v) - 1) // 2 if mode == "contrasts" else len(v) for v in sets
    )

    def build(t):
        return Graph(*links(sets, cov, mode, t, slope))

    a, b = 0.0, 5.0
    if build(a).d is not None:
        return count, 0.0, None, [], build
    if build(b).d is None:
        raise ValueError("cannot bracket")
    for _ in range(38):
        c = 0.5 * (a + b)
        if build(c).d is None:
            a = c
        else:
            b = c
    g = build(max(0.0, a - 1.0e-6))
    return count, b, g, cycle(g), build


def run(a):
    data, cov = inputs(a.out)
    ranges, decisions, paths, cycles, points = [], [], [], [], []
    for team, sets in panels(data):
        keys = [s[0].panel for s in sets]
        for mode in MODES if len(keys) > 1 else ("free", "contrasts"):
            base = [team, mode]
            for kind, slope in RANGES.items():
                if kind != "bounded" and team not in (
                    "all",
                    "wide",
                    "narrow_mock",
                    "official",
                ):
                    continue
                n, b, g, ids, build = bands(sets, cov, mode, slope)
                main = [*base, kind]
                decisions.append(
                    [*main, n, b, "|".join(g.edges[j].source for j in ids)]
                )
                for index, j in enumerate(ids):
                    e = g.edges[j]
                    cycles.append(
                        [
                            *main,
                            max(0.0, b - 5.0 / 2**38 - 1.0e-6),
                            index,
                            e.tail,
                            e.head,
                            e.source,
                            e.length,
                        ]
                    )
                for name, t in [
                    ("one", THRESHOLDS[0]),
                    ("marginal95", THRESHOLDS[1]),
                    ("three", THRESHOLDS[2]),
                    ("union95", norm.isf(0.025 / n)),
                ]:
                    g = build(t)
                    header = [*main, name, n, t]
                    if g.d is None:
                        ranges.append([*header, "empty", *([""] * 8)])
                        continue
                    low, high = g.interval(TARGET)
                    age = (
                        g.elapsed()
                        if "bc03" in keys and mode != "contrasts" and kind == "bounded"
                        else [""] * 4
                    )
                    ranges.append(
                        [*header, "within", low, high, *g.interval(PAIR), *age]
                    )
                    if team in LOCKED and kind == "bounded":
                        g.dual_check(TARGET)
                        for end, (s, u) in [("low", TARGET), ("high", TARGET[::-1])]:
                            x = g.witness(label(s))
                            for k, v in zip(g.keys, x, strict=True):
                                points.append([*main, name, end, k, format(v, ".17g")])
                            for j, p in enumerate(g.path(label(s), label(u))):
                                e = g.edges[p]
                                paths.append(
                                    [
                                        *main,
                                        name,
                                        end,
                                        j,
                                        e.tail,
                                        e.head,
                                        e.source,
                                        e.length,
                                    ]
                                )
    write(
        a.out / "radial_network.csv",
        "panels scale slope band n width result low high pair_low pair_high high_Gyr_min high_Gyr_max low_Gyr_min low_Gyr_max",
        ranges,
    )
    write(
        a.out / "radial_breaks.csv",
        "panels scale slope n minimum first_cycle",
        decisions,
    )
    write(
        a.out / "radial_cycles.csv",
        "panels scale slope width i tail head source weight",
        cycles,
    )
    write(
        a.out / "radial_paths.csv",
        "panels scale slope band end i tail head source weight",
        paths,
    )
    write(
        a.out / "radial_reach.csv",
        "panels scale slope band end vertex log_value",
        points,
    )


if __name__ == "__main__":
    run(options())
