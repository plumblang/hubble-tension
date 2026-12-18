"""Outer envelopes on simplexes, conditional on the actual numerical training panel."""

from collections import Counter
from itertools import combinations

import numpy as np

from cluster_fit import table
from control_design import windows
from gas_refit import LIMIT
from joint import MAIN, Bench
from releases import MODELS, options, write
from reserve import NONE
from resolving import retained
from resolving_cone import TRIALS
from resolving_refit import BOUND, INDEX, I, J, basis
from separation import narrow

# isort: split
from fitting import MAG
from histories import basis as design
from monotone import Form, atoms, stencil

# Outward numerical cushions, unrelated to physical or statistical uncertainties.
EPS = 1.0e-8
COST_EPS = 1.0e-4
MAX_NODES = 4000


def expand(x):
    return np.concatenate([np.ones((*x.shape[:-1], 1)), x], axis=-1)


def affine_extremes(grad, low, high):
    positive, negative = np.maximum(grad, 0), np.minimum(grad, 0)
    return low @ positive + high @ negative, high @ positive + low @ negative


def training(photometry, center, lower, upper):
    a, y = photometry
    r = a @ center - y
    v = 2 * (a.T @ r)
    return (
        r @ r
        + (lower - center) @ np.maximum(v, 0)
        + (upper - center) @ np.minimum(v, 0)
    )


def clock(W, y, center, lower, upper):
    # Let V=W v(theta), Y=Wy. Min over any real scale is Y.Y-(V.Y)^2/(V.V).
    # Tangent minorant u of V.V. Quadratic-over-linear is convex in
    # (V.Y,u), so Jensen yields a barycentric lower bound on the cost.
    v = W @ center
    a = affine_extremes(2 * (W.T @ v), lower, upper)[0] - v @ v
    l, h = affine_extremes(W.T @ y, lower, upper)
    if min(a) < 1e-8:
        return np.zeros(len(a))
    result = y @ y - np.maximum(l * l, h * h) / a
    return result if result.max() > 0 else np.zeros_like(result)


def logs_at(F, w):
    # ln of a positive weighted sum of reciprocals is convex. Its tangent
    # minorizes the function and the vertex interpolant majorizes it.
    D = (w / F).sum(2)
    C = F.mean(0)
    z = w / C
    d = z.sum(1)
    v = np.log(d)
    return v, v + 1 - (F * (z / C / d[:, None])).sum(2), np.log(D)


def harmonic(F, w):
    # mean reciprocal is convex, harmonic mean is concave homogeneous.
    c = F.mean(0)
    u = w / c
    d = u.sum(1)
    return 1 / (w / F).sum(2), (F * (u / c / d[:, None] ** 2)).sum(2)


class Panel:
    def __init__(self, b):
        self.retained = retained(b.args)
        first = b.panel(MAIN[0], NONE)
        self.z = first.sn.z
        self.c = first.cc
        self.photos = []
        self.cuts = []
        self.v = self.c.W @ self.c.y
        for s in MAIN:
            p = b.panel(s, NONE)
            r = p.result(MODELS["lcdm"], self.retained[s, "lcdm"][1])
            self.cuts.append(r.chi + LIMIT + COST_EPS)
            m = p.sn
            if (
                not np.array_equal(m.z, self.z)
                or m.ladder
                or np.max(abs(m.A[:, :-1].sum(axis=1))) > 1e-8
            ):
                raise ValueError("normalization must cancel")
            self.photos.append((MAG * m.A[:, :-1], m.yw))
        self.frames = {}
        for r in table(b.args.out / "resolving_joint.csv"):
            self.frames[r["mock"]] = np.array(
                [float(r[j]) for j in ("low", "mid", "high")]
            )


class Cells:
    def __init__(self, panel, k):
        self.k = k
        self.p = panel
        m = MODELS[k]
        self.power = isinstance(m, Form)
        d = len(m.support) + 1
        self.i, self.j = np.array(list(combinations(range(d), 2))).T
        if self.power:
            if m.root != 1:
                raise ValueError("linear rate required")

            def M(z):
                return expand(atoms(z)[..., m.support])

            self.norm = M(np.array([0.7]))[0]
            self.c = M(panel.c.z)
            _, v, w = stencil(panel.z.tobytes(), 32)
            self.sn = expand(v[..., m.support])
            self.weight = w / panel.z[:, None]
            z, w = windows(64)
            self.bin = M(z[INDEX])
            self.winweight = w
        else:

            def direct(z, c):
                return narrow(m, design(z, m.p, m.n)[c])

            self.norm = direct(np.array([0.7]), 0)[0]
            self.c = direct(panel.c.z, 0)
            self.sn = direct(panel.z, 1) / panel.z[:, None]
            self.bin = basis(m, 64)
        self.start = np.diag(1 / self.norm)
        self.scale = np.linalg.norm(self.start, axis=0)
        self.lo, self.hi = [q[1:] for q in m.box()[:2]]

    def exterior(self, V, mu, power):
        if self.power:
            lo, hi = harmonic(np.moveaxis(self.bin @ V.T, -1, 0), self.winweight)
            a, b = lo * mu, hi * mu
        else:
            a = b = (V @ self.bin.T) / mu
        return np.exp(power * BOUND) * b[:, J] - a[:, I]

    def training(self, V):
        c = V @ self.c.T
        if self.power:
            v, l, h = logs_at(np.moveaxis(self.sn @ V.T, -1, 0), self.weight)
            cc = clock(self.p.c.W, self.p.v, c.mean(0), c, c)
        else:
            d = V @ self.sn.T
            mean = d.mean(0)
            v = np.log(mean)
            l = np.log(d)
            h = v + d / mean - 1
            cv = 1 / c.mean(0)
            cc = clock(self.p.c.W, self.p.v, cv, cv * (2 - c * cv), 1 / c)
        return np.array(
            [
                top - training(photo, v, l, h) - cc
                for photo, top in zip(self.p.photos, self.p.cuts, strict=True)
            ]
        ).T

    def split(self, V):
        # Bisect the longest edge in normalized coordinates.
        d = (V[self.i] - V[self.j]) / self.scale
        ind = np.argmax((d * d).sum(axis=1))
        a, b = self.i[ind], self.j[ind]
        v = (V[a] + V[b]) * 0.5
        x, y = V.copy(), V.copy()
        x[a], y[b] = v, v
        return x, y

    def test(self, V, mu, power):
        bound = V[:, [0]]
        if np.any(np.max(V[:, 1:] - bound * self.lo, axis=0) < -EPS) or np.any(
            np.max(bound * self.hi - V[:, 1:], axis=0) < -EPS
        ):
            return "prior"
        q = self.exterior(V, mu, power)
        if min(q.max(0)) < -EPS:
            return "triplet"
        cut = self.training(V)
        if max(cut.max(0)) < -EPS:
            return "training"
        return ""

    def cover(self, mu, power, budget=MAX_NODES):
        queue = [(self.start, 0)]
        freq = Counter()
        depth = 0
        steps = 0
        while queue and steps < budget:
            V, d = queue.pop()
            depth = max(d, depth)
            steps += 1
            status = self.test(V, mu, power)
            if status:
                freq[status] += 1
            elif d >= 68:
                queue.append((V, d))
                break
            else:
                queue.extend((v, d + 1) for v in self.split(V))
        return [
            "open" if queue else "covered",
            steps,
            depth,
            len(queue),
            freq["prior"],
            freq["triplet"],
            freq["training"],
        ]


def pending(out):
    points = table(out / "resolving_joint.csv")
    closed = {
        (r["mock"], r["rule"], r["model"]) for r in table(out / "resolving_cone.csv")
    }
    for mock in MAIN:
        data = [q for q in points if q["mock"] == mock]
        for rule in TRIALS:
            keys = {q["model"] for q in data} - {
                q["model"] for q in data if q[rule] == "1"
            }
            for k in sorted(keys):
                if (mock, rule, k) not in closed:
                    yield mock, rule, k


def run(b):
    p = Panel(b)
    report = []
    for mock, rule, k in pending(b.args.out):
        row = [mock, rule, k, *Cells(p, k).cover(p.frames[mock], TRIALS[rule])]
        print(*row, flush=True)
        report.append(row)
    write(
        b.args.out / "resolving_simplex.csv",
        "mock rule model result cells depth remaining prior triplet training",
        report,
    )


if __name__ == "__main__":
    run(Bench(options()))
