"""Minimize the largest standardized radial residual across overlapping reductions."""

from itertools import permutations

import clarabel as cb
import numpy as np
from scipy.sparse import csc_matrix

from continuation import extension, radial
from joint import ratio
from radial_network import inputs, panels
from releases import MODELS, options, write
from separation import narrow

# isort: split
from histories import coordinate
from monotone import Form, atoms
from physics import bernstein, rates

CONTROL = 0.000005
WIDTH = 0.00002
BANDS = (
    "suite model nshape lower upper gap R min_s max_s max_abs_z limiting h "
    + " ".join(f"p{i}" for i in range(1, 13))
)
ADJUST = ("lcdm", "cubic")


class Experiment:
    def __init__(self, values):
        self.panels = values
        flat = [r for g in values for r in g]
        self.z, self.idx = np.unique(np.array([v.z for v in flat]), return_inverse=True)
        self.y = np.array([v.value for v in flat])
        self.s = np.array([v.sd for v in flat])
        self.inv = np.array([not v.direct for v in flat])
        self.names = [v.key for v in flat]
        self.sets = np.cumsum([0, *[len(a) for a in values]])
        self.i, self.j = np.array(
            [
                (i, j)
                for l, h in zip(self.sets[:-1], self.sets[1:], strict=True)
                for i, j in permutations(range(l, h), 2)
            ]
        ).T
        self.edges = [
            flat[i].key + "/" + flat[j].key for i, j in zip(self.i, self.j, strict=True)
        ]
        self.a, self.b = [self.y[idx] for idx in (self.i, self.j)]
        self.c, self.d = [self.s[idx] for idx in (self.i, self.j)]

    def width(self, H):
        expected = np.where(self.inv, 1.0 / H[self.idx], H[self.idx])
        h = expected[self.i]
        k = expected[self.j]
        costs = (self.a * k - self.b * h) / (self.c * k + self.d * h)
        ix = np.argmax(costs)
        return float(costs[ix]), self.edges[ix]

    def compute(self, m, t):
        h = 1 / radial(m, t, self.z)
        if np.any(h <= 0) or not np.isfinite(h).all():
            raise ValueError("outside the expanding branch")
        return self.width(h)

    def profile(self, m, t):
        H = 1 / radial(m, t, self.z)
        v = np.where(self.inv, 1 / H[self.idx], H[self.idx])
        widths = []
        for j, g in enumerate(self.panels):
            lo, hi = self.sets[j : j + 2]
            # Direct scalar bisection, independent of the ordered pairs.
            p, q = v[lo:hi], self.y[lo:hi]
            w = self.s[lo:hi]
            low, high = 0.0, (q / w).max()
            for _ in range(47):
                r = (low + high) / 2.0
                if np.max((q - w * r) / p) > np.min((q + w * r) / p):
                    low = r
                else:
                    high = r
            scale = np.min((q + w * high) / p)
            res = (p * scale - q) / w
            if scale <= 0 or abs(max(abs(res)) - high) > 1.0e-8:
                raise ValueError("scale profile")
            widths.append(
                [g[0].panel, high, scale, g[np.argmin(res)].i, g[np.argmax(res)].i]
            )
        if abs(max(q[1] for q in widths) - self.width(H)[0]) > 1e-8:
            raise ValueError("different calculation")
        return widths


def settings():
    z = cb.DefaultSettings()
    z.verbose = False
    z.max_threads = 1
    z.max_iter = 150
    z.tol_feas = z.tol_gap_abs = z.tol_gap_rel = 1e-10
    return z


class Linear:
    def __init__(self, X, m):
        self.data = X
        self.m = m
        low, high, start = m.box()
        self.lo, self.hi = low[1:], high[1:]
        self.start = start[1:]
        self.control = np.empty((0, len(start)))
        if isinstance(m, Form):
            self.e = m.root
            self.feature = lambda z: np.c_[np.ones(len(z)), atoms(z)[:, m.support]]
        elif m.label == "lcdm":
            self.e = 2
            self.feature = lambda z: np.c_[np.ones(len(z)), (1 + z) ** 3 - 1]
        elif m.label == "cubic":
            self.e = 2
            self.feature = lambda z: np.c_[(1 + z) ** 2, z * (1 + z) ** 2]
            self.lo, self.hi = 1 / high**2, 1 / low**2
            self.start = 1 / start**2
            self.control = np.empty((0, 2))
        elif m.n:
            self.e = -1

            def feature(z):
                u, _ = coordinate(z, m.p)
                return narrow(m, bernstein(u, m.n)) * (1 + z[:, None]) ** (-1 - m.p)

            self.feature = feature
            q, J = extension(m)(np.r_[70.0, np.zeros_like(self.lo)])
            self.control = np.c_[q[2:] - CONTROL, J[2:, 1:]]
        else:
            raise ValueError(m.label)
        self.B = self.feature(X.z)
        direct = (self.e > 0) != X.inv[X.i]
        self.one = np.where(direct, X.idx[X.i], X.idx[X.j])
        self.two = np.where(direct, X.idx[X.j], X.idx[X.i])
        self.F = self.B[self.one]
        self.G = self.B[self.two]
        self.names = X.edges + [f"control{i}" for i in range(len(self.control))]
        self.cols = len(self.lo)
        self.opt = settings()
        self.curve = np.maximum(abs(self.start), 1.0e-6)
        self.active = []

    def theta(self, u):
        if self.m.label == "cubic":
            return 1 / np.sqrt(u)
        # H0 is unidentifiable and cancels except for the cubic.
        return np.r_[70.0, u]

    def matrix(self, w):
        x = self.data
        a = (np.maximum(0.0, x.a - x.c * w) / (x.b + x.d * w)) ** abs(self.e)
        G = self.F - a[:, None] * self.G
        return np.vstack([G, self.control])

    def proposal(self, G, indices):
        # Maximize a common additive slack in scaled coordinates.
        B = G[indices]
        n = self.cols
        t = np.eye(n)
        L = np.vstack([-B[:, 1:] * self.curve, t, -t])
        A = np.c_[L, np.r_[np.ones(len(B)), np.zeros(2 * n)]]
        b = np.r_[B[:, 0], self.hi / self.curve, -self.lo / self.curve]
        sol = cb.DefaultSolver(
            csc_matrix((n + 1, n + 1)),
            np.r_[np.zeros(n), -1.0],
            csc_matrix(A),
            b,
            [cb.NonnegativeConeT(len(b))],
            self.opt,
        ).solve()
        theta = np.clip(np.array(sol.x[:n]) * self.curve, self.lo, self.hi)
        y = np.maximum(0, np.array(sol.z[: len(B)]))
        return theta, y / max(y.sum(), 1.0e-30)

    def support(self, coef):
        return coef[0] + np.maximum(coef[1:] * self.lo, coef[1:] * self.hi).sum()

    def step(self, w):
        raw = self.matrix(w)
        den = np.maximum(1.0e-6, abs(raw[:, 0]) + abs(raw[:, 1:]) @ self.curve)
        G = raw / den[:, None]
        limit = min(2 * self.cols + 6, len(G))
        indices = list(self.active)
        u = self.start
        for iteration in range(20):
            r = G[:, 0] + G[:, 1:] @ u
            if min(r) >= -1.0e-12:
                return u, None
            if iteration == 19:
                indices = list(range(len(G)))
            else:
                new = np.argsort(r, kind="stable")[:limit]
                indices = sorted(set(indices).union(new[r[new] < 0]))
            u, weights = self.proposal(G, indices)
            self.active = [j for j, x in zip(indices, weights, strict=True) if x > 1e-7]
            for cutoff in (1.0e-8, 0.0):
                use = weights > cutoff
                idx = np.array(indices)[use]
                vals = weights[use] / den[idx]
                bound = self.support(vals @ raw[idx])
                if bound < -1.0e-10:
                    return None, (w, idx, vals, bound)
        return u, None

    def observed(self, u):
        if (
            len(self.control)
            and min(self.control[:, 0] + self.control[:, 1:] @ u) < -1.0e-10
        ):
            return np.inf
        h = self.B[:, 0] + self.B[:, 1:] @ u
        if np.any(h <= 0):
            return np.inf
        return self.data.width(h ** (1 / self.e))[0]

    def solve(self):
        init = self.start
        high = self.observed(init)
        if not np.isfinite(high):
            init = np.clip(np.ones(self.cols), self.lo, self.hi)
            high = self.observed(init)
        best = init
        low = 0.0
        proof = None
        for _ in range(48):
            if high - low < WIDTH:
                break
            w = (high + low) * 0.5
            u, cert = self.step(w)
            if cert is not None:
                low = w
                proof = cert
            else:
                value = self.observed(u)
                if value < high:
                    high, best = value, u
                if value > w + WIDTH / 3:
                    raise ValueError((self.m.label, w, value, "uncertain solver"))
        if not high - low < WIDTH or proof is None:
            raise ValueError("missing bracket")
        t = self.theta(best)
        if abs(self.data.compute(self.m, t)[0] - high) > 1e-7:
            raise ValueError("different identity")
        return t, proof


def summary(X, suite, k, t, lower):
    m = MODELS[k]
    width, edge = X.compute(m, t)
    z = np.linspace(0, 2.81, 2811)
    values = rates(m, t, z)
    slope = 1.5 * values[:, 1] / values[:, 0]
    d = len(t) - 1 + int(k in ("cubic", "stretch", "doubleexp"))
    return [
        suite,
        k,
        d,
        lower,
        width,
        width - lower if lower != "" else "",
        ratio(m, t),
        min(slope),
        max(slope),
        z[np.argmax(abs(slope))],
        edge,
        *[format(v, ".17g") for v in t],
        *([""] * (13 - len(t))),
    ]


def linear(m):
    return isinstance(m, Form) or m.n or m.label in ADJUST


def run(a):
    data, _ = inputs(a.out)
    X = Experiment(dict(panels(data))["all"])
    rows = []
    weights = []
    for i, (k, m) in enumerate(MODELS.items()):
        if not linear(m):
            continue
        v = Linear(X, m)
        t, (w, ids, u, cap) = v.solve()
        rows.append(summary(X, "all", k, t, w))
        weights.extend(
            [k, v.names[j], j, format(w, ".17g"), format(x, ".17g"), cap]
            for j, x in zip(ids, u, strict=True)
        )
        if i % 100 == 0:
            print(i, k, w, flush=True)
    write(a.out / "radial_linear.csv", BANDS, rows)
    write(a.out / "radial_separation.csv", "model term j lower weight cap", weights)


if __name__ == "__main__":
    run(options())
