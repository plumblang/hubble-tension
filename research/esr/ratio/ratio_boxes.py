"""Cover parameter sets at a specified ratio. Report only one-sided obstructions.

A necessary subset of the 51 restrictions suffices here. Envelope arithmetic
uses ordinary binary64 with explicit slack. These are numerical diagnostics.
"""

from dataclasses import dataclass
from itertools import combinations

import numpy as np

from cluster_fit import baseline, convention, table
from cluster_strict import profiles
from common_rate import CASES
from forest_ratio import Z
from geometry import scaled
from heritage import Z as OLD_Z
from joint import Bench
from peaks import Q
from releases import DH, DM, DV, MODELS, options, write
from ruler_profile import Geometry
from survivor_ratio import FORMS, PAIRS

# Relax each external inequality outwards. Never increase a variance.
PAD = 1e-7
MAX_CELLS = 60000
MAIN = ("p1_148", "p2_17", "fluid", "b2_05_13")
BINS = (
    "expanded",
    "unified",
    "official",
    "narrow",
    "chain",
    "narrow_split",
    "dr1",
    "sdss",
    "plus",
    "low",
)


def basis(k, z):
    x = 1 + np.asarray(z)
    a = 1 - 1 / x
    if k == "p1_148":
        return np.stack([x**3 - 1, x**2 - 1, a * a])
    if k == "p2_17":
        return np.stack([x**3 - 1, a])
    raise ValueError(k)


def mixture(p, z, R):
    l, h = 1 + np.array(z)
    return (1 - R**2) / (R**2 * (h**p - 1) - (l**p - 1))


def vertices(k, z, R):
    # Intersect with a superset of the allowed box before bounding.
    l, h = z
    if k == "p1_148":
        weights = R * basis(k, h) - basis(k, l)
        if not np.all(weights > 0):
            raise ValueError("simplex orientation")
        return np.diag((1 - R) / weights)
    if k == "p2_17":
        u, v = R**2 * basis(k, h) - basis(k, l)
        b = np.array([0.0, 50.0])
        a = (1 - R**2 - v * b) / u
        if u <= 0 or v >= 0 or a.min() <= 0:
            raise ValueError("line orientation")
        return np.stack([a, b], axis=1)
    if k == "fluid":
        # A nonnegative constant term requires R^2 >= (x_low/x_high)^p.
        floor = -np.log(R**2) / np.log((1 + h) / (1 + l))
        return np.array([[floor - 1e-10], [6.0]])
    if k == "b2_05_13":
        m = MODELS[k]

        def affine(b):
            x, y = m.evaluate(z, np.r_[70.0, b])[0]
            return y - R * x

        mid = np.ones(2)
        y = affine(mid)
        u, v = [affine(mid + e) - y for e in np.eye(2)]
        b = np.array([0.02, 50.0])
        a = 1 - (y + v * (b - 1)) / u
        if u == 0 or min(a) <= 0:
            raise ValueError("coefficient support")
        return np.stack([a, b], axis=1)
    raise ValueError(k)


def split(cell, scale):
    i, j = max(
        combinations(range(len(cell)), 2),
        key=lambda ij: np.linalg.norm(scale * (cell[ij[0]] - cell[ij[1]])),
    )
    t = (cell[i] + cell[j]) / 2
    for k in (i, j):
        left = cell.copy()
        left[k] = t
        yield left


@dataclass
class Field:
    name: str
    idx: np.ndarray
    W: np.ndarray
    y: np.ndarray
    cut: float
    exponent: np.ndarray
    multiplier: np.ndarray

    @classmethod
    def make(cls, name, g, cut, z):
        if not scaled(g).all():
            raise ValueError("requires linear geometric scaling")
        exponent = np.select(
            [g.role == DH, g.role == DM, g.role == DV],
            [1.0, 0.0, 1 / 3],
            default=np.nan,
        )
        return cls(
            name,
            np.searchsorted(z, g.z),
            g.W,
            g.W @ g.y,
            np.sqrt(cut),
            exponent,
            np.where(g.role == DV, np.cbrt(g.z), 1),
        )

    def cut_scale(self, bounds, a, b):
        r, d = bounds[:, :, self.idx].transpose(1, 0, 2)
        p = self.multiplier * r**self.exponent * d ** (1 - self.exponent)
        mid = self.W @ ((p[0] + p[1]) / 2)
        delta = np.linalg.norm(abs(self.W) @ ((p[1] - p[0]) / 2)) + PAD
        budget = self.cut + PAD
        # ||A Wp_mid-Wy|| <= sqrt(limit)+A*delta is necessary by the triangle inequality.
        u = mid @ mid - delta**2
        v = mid @ self.y + budget * delta
        w = self.y @ self.y - budget**2
        if u <= 0 or v <= 0 or w <= 0:
            return a, b
        disc = v * v - u * w
        if disc < -PAD * max(v * v, u * w):
            return 1.0, 0.0
        radius = np.sqrt(max(disc, 0.0) + 1e-11 * max(v * v, u * w))
        return max(a, w / (v + radius) - PAD), min(b, (v + radius) / u + PAD)


class Enclosure:
    def __init__(self, z, k, pair, target, steps):
        self.z, self.k, self.pair, self.target = z, k, pair, target
        # A shared midpoint mesh split exactly at every sampled redshift.
        cuts = np.r_[0.0, z]
        n = np.ceil(np.diff(cuts) * steps).astype(int)
        self.width = np.repeat(np.diff(cuts) / n, n)
        self.i = np.cumsum(n) - 1
        self.x = np.r_[z, np.cumsum(self.width) - 0.5 * self.width]
        if k in ("p1_148", "p2_17"):
            self.b = basis(k, self.x)

    def bounds(self, cell):
        z = self.z
        k = self.k
        if k == "b2_05_13":
            y = np.array([MODELS[k].evaluate(z, np.r_[70.0, x]) for x in cell])
            return np.array([y.min(axis=0) - PAD, y.max(axis=0) + PAD])
        if k == "fluid":
            p = cell[:, 0]
            m = mixture(p, self.pair, self.target)
            if m.min() > 0.95 + PAD or m.max() < 0.01 - PAD:
                return None
            # The power and its mixing weight move oppositely. Relax to a rectangle.
            low = 1 + max(0.01, m.min() - PAD) * np.expm1(p.min() * np.log1p(self.x))
            high = 1 + min(0.95, m.max() + PAD) * np.expm1(p.max() * np.log1p(self.x))
            r = np.array([high, low]) ** -0.5
            curvature = 42.0
        else:
            power = 1 if k == "p1_148" else 0.5
            t = 1 + cell @ self.b
            r = np.array([t.max(axis=0), t.min(axis=0)]) ** (-power)
            x = 1 + max(z)
            if k == "p1_148":
                a, b, c = cell.max(axis=0)
                d1, d2 = 3 * x * x * a + 2 * x * b + 0.30 * c, 6 * x * a + 2 * b + 2 * c
            else:
                a, b = cell.max(axis=0)
                d1, d2 = 3 * x * x * a + b, 6 * x * a + 2 * b
            curvature = power * ((power + 1) * d1 * d1 + d2)
        integ = np.cumsum(r[:, len(z) :] * self.width, axis=1)[:, self.i]
        err = curvature * z * self.width.max() ** 2 / 24
        envelope = np.stack([r[:, : len(z)], integ], axis=1)
        envelope[0, 1] -= err
        envelope[1, 1] += err
        envelope[0] -= PAD
        envelope[1] += PAD
        return np.maximum(0.0, envelope)


@dataclass
class Tile:
    key: str
    z: float
    grid: tuple
    values: np.ndarray
    budget: float
    factors: tuple

    def allows(self, r, d, a, b):
        axes = []
        for span, xs, den in zip((r, d), self.grid, self.factors, strict=True):
            lo = max(xs[0], a * span[0] / den - PAD)
            hi = min(xs[-1], b * span[1] / den + PAD)
            if hi < lo:
                return False
            axes.append(np.r_[lo, xs[(xs > lo) & (xs < hi)], hi])
        u, v = axes
        x, y = self.grid
        i, j = [
            np.clip(np.searchsorted(t, q) - 1, 0, len(t) - 2)
            for q, t in zip(axes, self.grid, strict=True)
        ]
        l = ((u - x[i]) / (x[i + 1] - x[i]))[:, None]
        h = (v - y[j]) / (y[j + 1] - y[j])
        g = self.values
        i = i[:, None]
        losses = (1 - l) * ((1 - h) * g[i, j] + h * g[i, j + 1]) + l * (
            (1 - h) * g[i + 1, j] + h * g[i + 1, j + 1]
        )
        return losses.min() <= self.budget + PAD


@dataclass
class Volume:
    name: str
    idx: int
    z: float
    low: float
    high: float

    def cut_scale(self, bounds, a, b):
        r, d = bounds[:, :, self.idx].T
        x, y = np.cbrt(self.z * r * d * d)
        if y <= 0:
            return 1.0, 0.0
        return max(a, (self.low - PAD) / y - PAD), min(
            b, (self.high + PAD) / x + PAD if x else np.inf
        )


class Survey:
    def __init__(self, b, *, supplement=False):
        data = Geometry(b)
        raw = {p.tag: p for p in profiles(b.args.out)}
        pivot = convention(b.args)[2][2]
        forest = data.grids.profiles.lya
        self.tiles = [
            Tile(
                "lya",
                2.334,
                forest.grid,
                forest.values - 9654.560978814961,
                6.398435156291912,
                (8.60106090298697, 39.2035356790606),
            )
        ]
        tests = ["lrg2_wide", "lrg3_smooth", "lrg1_base", "elg2_base", "qso_base"]
        if supplement:
            tests = ["lrg1_smooth", "lrg2_smooth", *tests, "lrg3_base"]
        for tag in tests:
            p = raw[tag]
            factors = np.array(baseline(p.z))[:, 0] * pivot
            self.tiles.append(
                Tile(tag, p.z, (Q, Q), p.grid, next(iter(p.cuts.values())), factors)
            )
        groups = {k: (g, cut) for k, g, _, cut in data.tests}
        self.z = np.unique(
            np.concatenate(
                [
                    np.array(
                        [Z, *[t.z for t in self.tiles], *(OLD_Z if supplement else [])]
                    ),
                    *[groups[k][0].z for k in BINS],
                ]
            )
        )
        self.fields = [Field.make(k, *groups[k], self.z) for k in BINS]
        if supplement:
            for i, (tag, c, regions) in enumerate(
                [
                    ("sixdf", 1.0, [(1.027369826 / 0.366, 1.027369826 / 0.306)]),
                    ("mgs", 148.69 / 638.95, data.grids.mgs),
                    ("elg", 1.0, data.grids.elg),
                ]
            ):
                self.fields.insert(
                    0,
                    Volume(
                        tag,
                        np.searchsorted(self.z, OLD_Z[i]),
                        OLD_Z[i],
                        min(l for l, _ in regions) / c,
                        max(h for _, h in regions) / c,
                    ),
                )
        self.stops = [np.searchsorted(self.z, t.z) for t in self.tiles]
        self.end = np.searchsorted(self.z, Z)
        g = groups["combined"][0]
        y, e = g.y[0], 3 * np.sqrt(g.cov[0, 0])
        self.angular = (y - e - PAD, y + e + PAD)

    def restrict(self, Y, depth_limit=10, *, use_tiles=True):
        if Y is None:
            return "parameter", 0.0, 0.0
        r, d = Y[:, :, self.end].T
        if d[1] < self.angular[0] * r[0] or d[0] > self.angular[1] * r[1]:
            return "combined", 0.0, 0.0
        a, b = 0.0, np.inf
        for block in self.fields:
            a, b = block.cut_scale(Y, a, b)
            if a > b:
                return block.name, a, b
        if not use_tiles or not np.isfinite(b):
            return "", 0.0, np.inf
        # At fixed parameter boxes each tile constrains the same amplitude.
        stack = [(a, b, 0)]
        excluded = set()
        while stack:
            lo, hi, depth = stack.pop()
            for tile, j in zip(self.tiles, self.stops, strict=True):
                if not tile.allows(*Y[:, :, j].T, lo, hi):
                    excluded.add(tile.key)
                    break
            else:
                if depth >= depth_limit:
                    return "", lo, hi
                mid = (lo + hi) / 2
                stack.extend([(lo, mid, depth + 1), (mid, hi, depth + 1)])
        return "|".join(sorted(excluded)), a, b


def cover(s, k, pair, R, steps=1024, max_depth=30):
    bound = Enclosure(s.z, k, pair, R, steps)
    stack = [("", vertices(k, pair, R))]
    leaves = []
    count = 0
    while stack and count < MAX_CELLS:
        path, cell = stack.pop()
        count += 1
        result, a, b = s.restrict(bound.bounds(cell))
        if not result and len(path) < max_depth:
            stack.extend(
                (path + str(j), c)
                for j, c in enumerate(
                    split(cell, basis(k, Z) if k == "p1_148" else 1.0)
                )
            )
            continue
        leaves.append(["r" + path, result or "open", a, b if np.isfinite(b) else ""])
        if not result:
            break
    status = "open" if stack or not leaves or leaves[-1][1] == "open" else "covered"
    if status == "covered" and count != 2 * len(leaves) - 1:
        raise ValueError("incomplete split tree")
    return status, count, leaves


def scan(s, rates):
    used, cells, summary = {}, [], []
    tags = {t.key for t in s.tiles}
    for name, pair, R in CASES:
        for k in MAIN:
            if not any(
                row["case"] == name
                and parent(row["model"]) == k
                and row["result"] == "open"
                for row in rates
            ):
                continue
            decision = "gaussian"
            for steps in (1024, 2048):
                status, count, leaves = cover(s, k, pair, R, steps)
                profiles = sum(bool(tags.intersection(r[1].split("|"))) for r in leaves)
                summary.append(
                    [
                        name,
                        k,
                        steps,
                        status,
                        count,
                        len(leaves),
                        max(len(r[0]) - 1 for r in leaves),
                        profiles,
                    ]
                )
                cells.extend([[name, k, steps, *leaf] for leaf in leaves])
                if status != "covered":
                    decision = "open"
                elif profiles and decision == "gaussian":
                    decision = "on_profiles"
                print(*summary[-1], flush=True)
            used[name, k] = decision
    return used, cells, summary


def parent(k):
    # Support 48 is the face of support 148 with the cubic coefficient zero.
    return "p1_148" if k == "p1_48" else k


def run(b):
    out = b.args.out
    rates = table(out / "common_rate.csv")
    used, cells, summary = scan(Survey(b), rates)
    envelopes = {
        (r["pair"], r["model"]): r
        for r in table(out / "survivor_ratio.csv")
        if r["data"] == "combined"
    }
    ledger = []
    for row in rates:
        case, k, status = row["case"], row["model"], row["result"]
        support = ""
        result = status
        if status == "forest":
            result, support = "excluded_forest", "lcdm"
        elif status == "open":
            if k in FORMS.values():
                pair = tuple(float(row[i]) for i in ("z_low", "z_high"))
                (label,) = [p for p, z in PAIRS.items() if tuple(z) == pair]
                env = envelopes[label, k]
                if float(row["target"]) < float(env["lower_R"]) - 1e-6:
                    result, support = "excluded_forest", label + "_" + k
            elif (case, parent(k)) in used:
                support = parent(k)
                result = {
                    "open": "open",
                    "gaussian": "excluded_numerically",
                    "on_profiles": "absent_on_profiles",
                }[used[case, support]]
        ledger.append(
            [
                case,
                row["sample"],
                k,
                row["target"],
                status,
                result,
                support,
                row["increment"],
            ]
        )
    write(
        out / "rate_cover.csv",
        "case parent resolution status nodes leaves max_depth profiles",
        summary,
    )
    write(
        out / "rate_leaves.csv",
        "case parent resolution path obstruction amplitude_low amplitude_high",
        cells,
    )
    write(
        out / "rate_decisions.csv",
        "case sample model target solver result support extra_training",
        ledger,
    )


if __name__ == "__main__":
    run(Bench(options()))
