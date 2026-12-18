"""All histories with a slope ceiling and a nondecreasing non-dust density."""

from fractions import Fraction as Q
from itertools import pairwise
from math import sqrt

import numpy as np
from scipy.optimize import linprog

from radial_network import FIDS, SPEED, TARGET, inputs
from releases import options, write


def rational(x):
    return Q(str(x))


def scales(v, w):
    l, u = v.value - w * v.sd, v.value + w * v.sd
    if l <= 0:
        raise ValueError("nonpositive rate bound")
    if not v.direct:
        return 1000 / u**2, 1000 / l**2
    if v.panel == "bc03":
        return (l / 100) ** 2, (u / 100) ** 2
    return 1000 * (l * FIDS / SPEED) ** 2, 1000 * (u * FIDS / SPEED) ** 2


def unique(columns, rhs):
    # Solve a full-column-rank, possibly overdetermined system over Q.
    b = [
        list(row) + [v] for row, v in zip(zip(*columns, strict=True), rhs, strict=True)
    ]
    n = len(columns)
    for j in range(n):
        i = next(i for i in range(j, len(b)) if b[i][j])
        b[j], b[i] = b[i], b[j]
        w = b[j][j]
        b[j] = [x / w for x in b[j]]
        for i, r in enumerate(b):
            if i != j and r[j]:
                b[i] = [u - r[j] * v for u, v in zip(r, b[j], strict=True)]
    if any(row[-1] for row in b[n:]):
        raise ValueError("dual residual")
    return [r[-1] for r in b[:n]]


class Law:
    def __init__(self, data, d):
        self.points = [v for panel in data.values() for v in panel]
        self.z = sorted({0.0, *TARGET, *(v.z for v in self.points)})
        self.d = d
        self.fixed = d == "lcdm"
        self.free = d == "max" or self.fixed
        self.labels = (
            ["F0", "matter", "A2", "clock"]
            if self.fixed
            else [
                *["z" + str(z) for z in self.z],
                *(["matter"] if self.free else []),
                "A2",
                "clock",
            ]
        )
        n = len(self.labels)
        self.eye = eye = np.array(
            [[Q(int(j == i)) for j in range(n)] for i in range(n)], dtype=object
        )
        x = [1 + rational(z) for z in self.z]
        self.matter = eye[-3] if self.free else eye[0] * rational(d)
        self.F = (
            [eye[0] + self.matter * (v**3 - 1) for v in x]
            if self.fixed
            else list(eye[: len(x)])
        )
        self.F = np.asarray(self.F)
        self.names = []
        rows = []

        def add(tag, r):
            self.names.append(tag)
            rows.append(r)

        if self.free:
            add("dust", self.matter)
            add("density", eye[0] - self.matter)
        if not self.fixed:
            for i, (a, b) in enumerate(pairwise(x)):
                add(
                    "kinetic_" + str(i),
                    self.F[i + 1] - self.F[i] - (b**3 - a**3) * self.matter,
                )
                add("slope_" + str(i), (b / a) ** 4 * self.F[i] - self.F[i + 1])
        self.base = len(rows)
        for v in self.points:
            F = self.F[self.z.index(v.z)]
            add(v.key + "-", F.copy())
            add(v.key + "+", -F)
        self.B = np.array(rows)
        self.z0, self.z1 = map(self.z.index, TARGET)

    def array(self, w, exact=False):
        G = self.B.copy() if exact else self.B.astype(float)
        for i, v in enumerate(self.points):
            j = self.base + 2 * i
            k = -1 if v.panel == "bc03" else -2
            if exact:
                y, h, t = map(rational, (v.value, v.sd, w))
                l, u = y - t * h, y + t * h
                if k == -1:
                    a, b = (l / 100) ** 2, (u / 100) ** 2
                elif v.direct:
                    m = rational(FIDS) / rational(SPEED)
                    a, b = 1000 * (l * m) ** 2, 1000 * (u * m) ** 2
                else:
                    a, b = 1000 / u**2, 1000 / l**2
            else:
                a, b = scales(v, w)
            G[j, k] = -a
            G[j + 1, k] = b
        return G

    def system(self, w, goal, exact=False):
        B = self.array(w, exact)
        if goal == "gap":
            G = np.column_stack([B, np.full(len(B), -1 if not exact else Q(-1))])
            e = np.r_[self.eye[0] * 0, Q(1)]
            f = np.r_[self.eye[0], Q(0)]
        elif goal in ("cold", "hot"):
            G, e, f = B, (1 if goal == "cold" else -1) * self.eye[-1], self.eye[0]
        elif goal in ("small", "large"):
            G, e, f = B, (1 if goal == "large" else -1) * self.eye[-2], self.eye[0]
        elif goal == "omega":
            G, e, f = B, self.matter, self.eye[-1]
        elif goal == "dust":
            G, e, f = B, self.matter, self.eye[0]
        elif goal in ("low", "high"):
            G, e, f = B, (-1 if goal == "low" else 1) * self.F[self.z0], self.F[self.z1]
        else:
            raise ValueError("objective")
        return G, e if exact else e.astype(float), f if exact else f.astype(float)

    def solve(self, w, goal):
        G, e, f = self.system(w, goal)
        a = linprog(
            -e,
            A_ub=-G,
            b_ub=np.zeros(len(G)),
            A_eq=f[None, :],
            b_eq=[1.0],
            bounds=(None, None),
            method="highs-ds",
            options={
                "dual_feasibility_tolerance": 1e-9,
                "primal_feasibility_tolerance": 1e-9,
            },
        )
        if not a.success:
            raise ValueError((self.d, w, goal, a.message))
        return -a.fun, a.x, -a.ineqlin.marginals

    def dual(self, w, goal, val, weights):
        G, e, f = self.system(w, goal, True)
        ids = np.flatnonzero(weights > 1e-12)
        *mul, cap = unique([*G[ids], -f], -e)
        if (
            min(mul) < 0
            or abs(float(cap) - val) > 1.0e-7
            or np.any(np.array(mul) @ G[ids] + e != cap * f)
        ):
            raise ValueError(("invalid exact upper", self.d, w, goal, val))
        return cap, dict(zip(ids, mul, strict=True))

    def threshold(self):
        a, b = 0.0, 2.5
        for _ in range(23):
            t = (a + b) / 2
            if self.solve(t, "gap")[0] < 0:
                a = t
            else:
                b = t
        return round(a - 0.000001, 7), round(b + 0.000001, 7)

    def interior(self, w, y, proposed):
        B = self.array(w, True)
        # Mix the rounded optimum with a point strictly inside every face.
        for f in (1.0e-9, 1.0e-8, 1.0e-7, 1.0e-6, 1.0e-5, 1.0):
            q = np.array(
                [rational(v) for v in (1 - f) * proposed / proposed[0] + f * y]
            )
            if min(B @ q) > 0:
                return q / q[0]
        raise ValueError("interior point")

    def point(self, v):
        f = self.F @ v
        s = f[0]
        if min(f) <= 0 or min(v[-2:]) <= 0:
            raise ValueError("state")
        return [
            sqrt(f[self.z0] / f[self.z1]),
            100 / sqrt(v[-1] / s),
            sqrt(1000 * v[-2] / s),
            float((self.matter @ v) / s),
        ]


def physical(goal, v):
    if goal in ("hot", "cold"):
        return 100 / sqrt(abs(v))
    if goal in ("small", "large"):
        return sqrt(1000 * abs(v))
    if goal in ("low", "high"):
        return sqrt(abs(v))
    return float(v)


def removal(data, d, w):
    ids = [key for key in data if key != "bc03"] + [r.key for r in data["bc03"]]
    for key in ["none", *ids]:
        reduced = {
            name: [v for v in panel if v.key != key]
            for name, panel in data.items()
            if name != key
        }
        law = Law(reduced, d)
        val, _, mul = law.solve(w, "hot")
        cap, q = law.dual(w, "hot", val, mul)
        support = "|".join(law.names[i] for i in q if i >= law.base)
        yield d, w, key, len(law.points), physical("hot", cap), support


def run(a):
    data = inputs(a.out)[0]
    results, pairs, dual, primal, delete = [], [], [], [], []

    def record(law, w, goal, y):
        i = len(results)
        u, x, mul = law.solve(w, goal)
        p, q = law.dual(w, goal, u, mul)
        number = physical(goal, p)
        vals = [""] * 4
        inner = ""
        if goal == "gap" and p >= 0:
            raise ValueError("expected conflict")
        if goal != "gap":
            v = law.interior(w, y, x)
            _, e, f = law.system(w, goal, True)
            attained = (e @ v) / (f @ v)
            if attained > p or p - attained > Q(1, 1000000):
                raise ValueError((law.d, w, goal, float(p - attained)))
            inner = physical(goal, attained)
            vals = law.point(v)
            primal.extend([i, k, str(j)] for k, j in zip(law.labels, v, strict=True))
        dual.extend([i, law.names[j], str(m)] for j, m in q.items())
        support = "|".join(law.names[j] for j in q if j >= law.base)
        results.append([i, law.d, w, goal, str(p), number, inner, *vals, support])

    for d in (0.0, 0.25, 0.30, "lcdm", "max"):
        law = Law(data, d)
        lo, hi = law.threshold()
        record(law, lo, "gap", None)
        pairs.append([d, lo, hi])
        for w in (hi, 1.34, 1.50, 1.96, 3.562281):
            margin, u, _ = law.solve(w, "gap")
            if margin <= 0:
                record(law, w, "gap", None)
                continue
            goals = (
                ["dust", "omega"]
                if d == "max"
                else ["low", "high", "hot", "cold", "small", "large"]
            )
            for goal in goals:
                record(law, w, goal, u[:-1])
        if d in (0.25, 0.30):
            delete.extend(removal(data, d, 1.34))
    write(
        a.out / "radial_dust.csv",
        "case dust width goal exact outer inner R H0 A d inputs",
        results,
    )
    write(a.out / "radial_dust_limits.csv", "dust lower upper", pairs)
    write(a.out / "radial_dust_weights.csv", "case edge weight", dual)
    write(a.out / "radial_dust_points.csv", "case variable value", primal)
    write(a.out / "radial_dust_drop.csv", "dust width without n ceiling inputs", delete)


if __name__ == "__main__":
    run(options())
