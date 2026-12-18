"""Conservative outer bounds on the joint likelihood at a fixed radial width."""

from itertools import pairwise

import clarabel as cb
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix

from cluster_fit import table
from joint import MAIN, Bench
from radial_evaluate import parameters
from radial_gate import Gates
from radial_joint import FLOOR_BAND
from radial_minimax import settings
from radial_scalar import shortlist
from releases import MODELS, options, write
from resolving_simplex import Panel

# isort: split
from histories import basis

PAD = 1.0e-7


class LinearRanges:
    def __init__(self, rows, rhs):
        r = np.maximum(np.maximum(abs(rows).sum(axis=1), abs(rhs) / 30), 1.0e-10)
        self.L = rows / r[:, None]
        self.b = rhs / r
        # At z=0.51 the inverse measurements and 0<=s<=2 imply
        # 10 <= A <= 60. The coefficient prior then gives X_i <= 3000.
        self.max = np.r_[60.0, np.full(rows.shape[1] - 1, 3000.0)]
        self.support = []

    def lower(self, c):
        res = linprog(
            c, A_ub=-self.L, b_ub=-self.b, bounds=(None, None), method="highs-ds"
        )
        if not res.success:
            raise ValueError(res.message)
        v = np.maximum(-res.ineqlin.marginals, 0)
        keep = np.flatnonzero(v)
        residual = c - v[keep] @ self.L[keep]
        result = v[keep] @ self.b[keep] + np.minimum(residual, 0) @ self.max
        if result > res.fun + 1.0e-6:
            raise ValueError("signed lower bound")
        self.support.append((keep, v[keep], result - PAD))
        return result - PAD

    def limits(self, T):
        bounds = np.array([[self.lower(c), -self.lower(-c)] for c in T])
        if min(bounds[:, 0]) <= 0 or min(np.diff(bounds, axis=1).ravel()) <= 0:
            raise ValueError("empty or nonpositive bound")
        return bounds.T


def polytope(cone, m):
    rows = cone.faces(m)
    q = np.stack([r[2] for r in rows])
    h = np.array([r[3] for r in rows])
    e = np.eye(m.n + 1)
    L = np.vstack([q, e[0], -e[0], e[1:] - 0.02 * e[0], 50 * e[0] - e[1:]])
    z = np.r_[h, 10.0, -60.0, np.zeros(2 * m.n)]
    return LinearRanges(L, z)


def bands(poly, Y, R, clk, w):
    a, b = poly.limits(Y)
    l, u = poly.limits(R)
    v = w * np.sqrt(clk.cov.diagonal())
    # The archived radial vectors are rounded independently of this covariance.
    p, q = clk.y - v - 1.0e-6, clk.y + v + 1.0e-6
    K0, K1 = max(l * p), min(u * q)
    if K0 > K1:
        raise ValueError("clock scale")
    p = np.maximum(p, K0 / u)
    q = np.minimum(q, K1 / l)
    return a, b, l, u, p, q, K0, K1


class Training:
    def __init__(self, cone, p, m, width, supplied=None):
        self.poly = polytope(cone, m)
        self.panel = p
        g = p.c
        Y = basis(p.z, m.p, m.n)[1] / p.z[:, None]
        R = basis(g.z, m.p, m.n)[0]
        ns, nr = len(Y), len(R)
        a, b, l, u, h, j, K0, K1 = (
            bands(self.poly, Y, R, g, width) if supplied is None else supplied
        )
        self.intervals = a, b, l, u, h, j, K0, K1
        n = m.n + 1
        self.Y, self.R = Y, R
        self.c0, self.c1 = n, n + ns
        self.n = n + ns + nr + 1
        eye = np.eye(self.n)
        q = eye[n : n + ns]
        v = eye[n + ns : -1]
        k = eye[-1]
        self.box = (
            np.r_[np.zeros(n), np.log(a), h, K0],
            np.r_[self.poly.max, np.log(b), j, K1],
        )
        x = np.pad(Y, ((0, 0), (0, self.n - n)))
        z = np.pad(R, ((0, 0), (0, self.n - n)))
        rows = [np.pad(self.poly.L, ((0, 0), (0, self.n - n)))]
        rhs = [self.poly.b]

        def add(mat, y):
            rows.append(mat)
            rhs.append(y)

        # Chord below ln y and tangents above it.
        slope = np.log(b / a) / (b - a)
        add(q - slope[:, None] * x, np.log(a) - slope * a)
        for f in np.linspace(0, 1, 5):
            t = a + f * (b - a)
            add(x / t[:, None] - q, 1 - np.log(t))
        # McCormick envelopes of (A r_i) H_i = A H0.
        for c, d in ((l, h), (u, j)):
            add(k - c[:, None] * v - d[:, None] * z, -c * d)
        for c, d in ((u, h), (l, j)):
            add(c[:, None] * v + d[:, None] * z - k, c * d)
        add(v, h)
        add(-v, -j)
        add(k[None, :], np.array([K0]))
        add(-k[None, :], np.array([-K1]))
        self.L = np.vstack(rows)
        self.b = np.concatenate(rhs) - 1.0e-9
        # Scale the optimization columns. All certificates use original units.
        self.scale = np.r_[np.full(n, 30.0), np.full(ns, 3.0), g.y, 2000.0]

    def system(self, s):
        W, y = self.panel.photos[s]
        C = np.zeros((len(y) + len(self.panel.v), self.n))
        C[: len(y), self.c0 : self.c1] = W
        C[len(y) :, self.c1 : -1] = self.panel.c.W
        rhs = np.r_[y, self.panel.v]
        return C, rhs

    def test(self, s):
        C, rhs = self.system(s)
        L, b = self.L, self.b
        t = np.sqrt(self.panel.cuts[s])
        unit = np.maximum(np.max(abs(L) * self.scale, axis=1), 1.0e-8)
        # Minimize the norm of the candle and clock residual over the
        # enlarged feasible set. Retain the dual even if the optimizer stalls.
        A = np.block(
            [
                [-L * self.scale / unit[:, None], np.zeros((len(L), 1))],
                [np.zeros((1, self.n)), np.array([[-1.0]])],
                [-C * self.scale, np.zeros((len(C), 1))],
            ]
        )
        sol = cb.DefaultSolver(
            csc_matrix((self.n + 1, self.n + 1)),
            np.r_[np.zeros(self.n), 1.0],
            csc_matrix(A),
            np.r_[-b / unit, 0.0, -rhs],
            [cb.NonnegativeConeT(len(L)), cb.SecondOrderConeT(1 + len(C))],
            settings(),
        ).solve()
        z = np.asarray(sol.z)
        w = z[len(L) + 1 :]
        if not np.linalg.norm(w) > 0:
            raise ValueError("no projection")
        den = np.linalg.norm(w)
        w = w / den
        v = np.maximum(z[: len(L)], 0) / (den * unit)
        # For any admissible point, w·(rhs-Cx)>=w·rhs + v·b - sup (wC+vL)·x.
        d = w @ C + v @ L
        lo, hi = self.box
        floor = w @ rhs + v @ b - np.maximum(d * lo, d * hi).sum()
        self.primal = np.asarray(sol.x[:-1]) * self.scale
        return floor, t, float(sol.obj_val), v, w, C, rhs


# Partition only the ambiguous test. All six cells together cover A in [10,60].
DIVIDE = (10.0, 30.3, 30.55, 30.7, 30.8, 31.3, 60.0)
PAD_DUAL = 1.0e-8


def metrics(test, s):
    _, t, opt, v, w, C, rhs = test.test(s)
    # Thin only the nonnegative multipliers. Recompute the support afterwards.
    v[v < 1.0e-12] = 0.0
    w *= 1 - 1.0e-10
    if not 0 < w @ w < 1:
        raise ValueError("dual norm")
    coeff = w @ C + v @ test.L
    lo, hi = test.box
    floor = w @ rhs + v @ test.b - np.maximum(coeff * lo, coeff * hi).sum() - PAD_DUAL
    if floor < 0 or floor > opt + 1.0e-6:
        raise ValueError("invalid lower bound")
    return floor, t, opt, v, w, C, rhs


def targets(a):
    original = shortlist(a)
    fitted = {
        (r["sample"], r["model"], float(r["dust"])): r
        for r in table(a.out / "radial_scalar.csv")
    }
    for k in sorted({k for _, k in original}, reverse=True):
        for d in (0.25, 0.30):
            yield k, d, FLOOR_BAND, None, "floor", []
            if d == 0.25 and k.startswith("b4_"):
                for cell in pairwise(DIVIDE):
                    yield k, d, FLOOR_BAND, cell, "split", []
            for width in [1.35] if d == 0.25 else [1.40, 1.45, 1.50, 1.55]:
                yield k, d, width, None, "scan", []
            known = [fitted[s, k, d] for s in MAIN]
            width = max(float(r["width"]) for r in known) + 0.0001
            yield k, d, width, None, "control", known
        yield k, 0.0, FLOOR_BAND, None, "control", [original[s, k] for s in MAIN]


def empirical(test, m, r, C, rhs):
    # Re-inject an actual joint fit with its original H0 and ruler.
    t = parameters(r)
    A = float(r["A"])
    v = A * m.coefficients(t)
    H = t[0] * A / (test.R @ v)
    x = np.r_[v, np.log(test.Y @ v), H, A * t[0]]
    lo, hi = test.box
    y = C @ x - rhs
    margin = min(min(x - lo), min(hi - x), min(test.L @ x - test.b))
    if margin < -1.0e-7:
        raise ValueError(("falsely excluded", r, margin))
    return margin, y @ y


def run(a):
    b = Bench(a)
    p = Panel(b)
    family = Gates(a)
    results, weights, vertices, spans, programs, checks = [], [], [], [], [], []
    for i, (k, d, width, cell, phase, known) in enumerate(targets(a)):
        m = MODELS[k]
        g = family.configure(m, d, width, cell)
        test = Training(g, p, m, width)
        for j, (group, vals) in enumerate(
            zip(
                (
                    "Y_min",
                    "Y_max",
                    "U_min",
                    "U_max",
                    "H_min",
                    "H_max",
                    "K_min",
                    "K_max",
                ),
                test.intervals,
                strict=True,
            )
        ):
            spans.extend(
                [i, group, z, format(value, ".17g")]
                for z, value in enumerate(np.atleast_1d(vals))
            )
        for j, (ids, v, vmin) in enumerate(test.poly.support):
            programs.extend(
                [i, j, int(h), format(q, ".17g")] for h, q in zip(ids, v, strict=True)
            )
        for h, s in enumerate(MAIN):
            f, t, opt, v, w, C, rhs = metrics(test, h)
            gap = f * f - t * t
            row = [
                i,
                k,
                d,
                s,
                phase,
                format(width, ".17g"),
                *(cell or (10.0, 60.0)),
                t * t,
                f * f,
                gap,
                opt * opt,
                int(gap > 0),
            ]
            results.append(row)
            for name, q in [("cut", v), ("residual", w)]:
                weights.extend(
                    [i, s, name, j, format(q[j], ".17g")] for j in np.flatnonzero(q)
                )
            if known:
                margin, chi = empirical(test, m, known[h], C, rhs)
                baseline = p.cuts[h] - 3.84 - 1.0e-4
                discrepancy = abs(chi - baseline - float(known[h]["training"]))
                if gap > 0 or chi > t * t or chi < f * f or discrepancy > 1.0e-5:
                    raise ValueError(("invalid control", row, chi, discrepancy))
                checks.append(
                    [i, s, k, d, width, margin, chi, discrepancy, chi - f * f]
                )
            print(i, k, d, s, phase, *row[6:8], gap, flush=True)
        a0, a1 = test.box
        vertices.extend(
            [i, j, format(l, ".17g"), format(u, ".17g")]
            for j, (l, u) in enumerate(zip(a0, a1, strict=True))
        )
    write(
        a.out / "radial_training.csv",
        "case model dust sample phase width lo_A hi_A allowed lower gap optimum excluded",
        results,
    )
    write(
        a.out / "radial_training_controls.csv",
        "case sample model dust width margin chi discrepancy room",
        checks,
    )
    write(a.out / "radial_training_weights.csv", "case sample type row weight", weights)
    write(a.out / "radial_training_box.csv", "case coordinate lower upper", vertices)
    write(a.out / "radial_training_features.csv", "case basis node bound", spans)
    write(a.out / "radial_training_ranges.csv", "case target row weight", programs)


if __name__ == "__main__":
    run(options())
