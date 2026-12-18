"""Generate candidate-wide separating contrasts using the linear parts of the data.

Each Gaussian ball supplies a lower limit on any one signed contrast. Adding
valid inequalities needs no stochastic independence, but supplies no global
significance. The numerical solver only proposes weights.
"""

from dataclasses import dataclass

import clarabel as cb
import numpy as np
from scipy.sparse import csc_matrix
from scipy.spatial import ConvexHull

from cluster_fit import Q, baseline, convention, table
from cluster_strict import profiles
from family import blocks
from heritage import Z
from joint import Bench
from joint_audit import Contrast
from releases import AP, DH, DM, MODELS, options, write
from ruler_profile import Geometry
from sn_calibration import MAG, catalogs

# isort: split
from histories import basis


@dataclass
class Gaussian:
    key: str
    g: object
    radius: float
    index: np.ndarray

    def lower(self, w):
        return w @ self.g.y - self.radius * np.sqrt(w @ self.g.cov @ w)


def hull(axes, loss, cut, steps=8):
    # Enclose the exact bilinear accept set. Keep every grid vertex below
    # threshold and every corner of each potentially intersecting subcell.
    x, y = axes
    z = loss - cut - 1e-9
    terms = [np.column_stack([x[i], y[j]]) for i, j in [np.nonzero(z <= 0)]]
    corners = np.stack([z[:-1, :-1], z[1:, :-1], z[:-1, 1:], z[1:, 1:]])
    i, j = np.nonzero((corners.min(0) <= 0) & (corners.max(0) > 0))
    if len(i):
        u = np.linspace(0, 1, steps + 1)
        a, b, c, d = corners[:, i, j, None, None]
        w = u[:, None]
        Z = (1 - w) * ((1 - u) * a + u * c) + w * ((1 - u) * b + u * d)
        l, r, t = np.nonzero(
            np.minimum.reduce(
                [Z[:, :-1, :-1], Z[:, 1:, :-1], Z[:, :-1, 1:], Z[:, 1:, 1:]]
            )
            <= 0
        )
        for p, q in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            X = x[i[l]] + u[r + p] * (x[i[l] + 1] - x[i[l]])
            Y = y[j[l]] + u[t + q] * (y[j[l] + 1] - y[j[l]])
            terms.append(np.column_stack([X, Y]))
    points = np.vstack(terms)
    poly = ConvexHull(points)
    # Recalculate each support over the full outer vertex set.
    H = -poly.equations[:, :2]
    return np.column_stack([H, (H @ points.T).min(axis=1) - 1e-7])


def narrow(m, data):
    use = np.zeros(m.n + 1, bool)
    use[list(m.support)] = True
    return np.column_stack([data[:, ~use].sum(axis=1), data[:, use]])


def candle(d, T):
    # Necessary lower and upper contrast inequalities. AM bounds the
    # numerator and superadditivity of weighted GM bounds the denominator.
    if T.min() <= 0:
        raise ValueError("positive basis needed")
    plus, minus = np.maximum(d.w, 0), np.maximum(-d.w, 0)
    lo, hi = np.exp((d.mean + np.array([-4.2, 4.2]) * d.sigma) / MAG)
    return [
        plus @ T - lo * np.exp(minus @ np.log(T)),
        hi * (minus @ T) - np.exp(plus @ np.log(T)),
    ]


class Limits:
    def __init__(self, b):
        geom = Geometry(b)
        gs = [(k, g, kmax) for k, g, j, kmax in geom.tests]
        limits = {
            r["data"]: float(r["limit"])
            for r in table(b.args.out / "family.csv")
            if r["model"] == "lcdm"
        }
        gs.extend(("radial_" + k, g, limits[k]) for k, g in blocks(b))
        self.des = dict(
            zip(("yfive", "dovekie"), map(Contrast, catalogs(b.args)), strict=True)
        )
        self.basis_values = {}
        self.extra = {}
        self.grids = {}
        pivot = convention(b.args)[2][2]
        forest = geom.grids.profiles.lya
        self.grids["lya"] = (
            2.334,
            hull(
                (forest.grid[0] * 8.60106090298697, forest.grid[1] * 39.2035356790606),
                forest.values,
                9654.560978814961 + 6.398435156291912,
            ),
        )
        for p in profiles(b.args.out):
            axes = tuple(Q * u[0] * pivot for u in baseline(p.z))
            self.grids[p.tag] = (p.z, hull(axes, p.grid, next(iter(p.cuts.values()))))
        self.volumes = []
        for j, (key, c, intervals) in enumerate(
            [
                ("sixdf", 1.0, [(1.027369826 / 0.366, 1.027369826 / 0.306)]),
                ("mgs", 148.69 / 638.95, geom.grids.mgs),
                ("elg", 1.0, geom.grids.elg),
            ]
        ):
            self.volumes.append(
                (
                    key,
                    Z[j],
                    min(lo for lo, _ in intervals) / c,
                    max(hi for _, hi in intervals) / c,
                )
            )
        self.z = np.unique(np.r_[geom.z, [p[0] for p in self.grids.values()]])
        n = len(self.z)
        self.gaussian = []
        self.fixed = []
        for k, g, cut in gs:
            radius = np.sqrt(cut)
            keep = np.isin(g.role, [DM, DH])
            if np.any(keep):
                sub = g.subset(keep)
                idx = np.searchsorted(self.z, sub.z)
                if not np.array_equal(self.z[idx], sub.z):
                    raise ValueError("redshift")
                self.gaussian.append(
                    Gaussian(k, sub, radius, idx + n * (sub.role == DM))
                )
            if np.array_equal(g.role, [AP]):
                j = np.searchsorted(self.z, g.z[0])
                low, high = g.y[0] + np.array([-1.0, 1.0]) * radius * np.sqrt(
                    g.cov[0, 0]
                )
                x, y = np.eye(2 * n)[[j, j + n]]
                self.fixed.extend(
                    [(k + "_low", y - low * x, 0.0), (k + "_high", high * x - y, 0.0)]
                )
        if not self.fixed:
            raise ValueError("no AP")

    def values(self, p, n):
        if (p, n) not in self.basis_values:
            self.basis_values[p, n] = np.vstack(basis(self.z, p, n))
        return self.basis_values[p, n]

    def matrix(self, m):
        return narrow(m, self.values(m.p, m.n))

    def faces(self, m):
        if m in self.extra:
            return self.extra[m]
        Q = self.matrix(m)
        names = [("angular", k, x @ Q, y) for k, x, y in self.fixed]
        for key, d in self.des.items():
            tag = (key, m.p, m.n)
            if tag not in self.basis_values:
                self.basis_values[tag] = basis(d.z, m.p, m.n)[1] / d.coast[:, None]
            for label, x in zip(
                ("low", "high"),
                candle(d, narrow(m, self.basis_values[tag])),
                strict=True,
            ):
                names.append(("candle", key + "_" + label, x + 1e-10, 0.0))
        # D_V=(z h d^2)^(1/3). The tangent at any positive h:d is an
        # upper bound by AM-GM. Superadditivity gives the opposite bound.
        for key, z, lo, hi in self.volumes:
            j = np.searchsorted(self.z, z)
            if self.z[j] != z:
                raise ValueError("volume coordinate")
            r, d = Q[[j, j + len(self.z)]]
            for t, c in enumerate((1.0, 1.015, 1.025, 1.07, 1.15)):
                names.append(
                    (
                        "volume",
                        key + "_low_" + str(t),
                        (z * c**2 * r + 2 * d / c) / 3,
                        lo - 1e-8,
                    )
                )
            names.append(
                ("volume", key + "_high", -np.cbrt(z * r * d * d) + 1e-10, -hi - 1e-8)
            )
        for key, (z, h) in self.grids.items():
            j = np.searchsorted(self.z, z)
            rows = h[:, :2] @ Q[[j, j + len(self.z)]]
            for u, (row, v) in enumerate(zip(rows, h[:, 2], strict=True)):
                names.append(
                    ("forest" if key == "lya" else "peak", key + "_" + str(u), row, v)
                )
        self.extra[m] = names
        return names

    def proposal(self, m, fixed, *, primal=False):
        Q = self.matrix(m)
        d = Q.shape[1] + 1
        unit = np.eye(d)
        lo, hi, _ = m.box()
        # y=(A, A b_j, ..., t). Minimize a common outward slack t.
        inequalities = [
            unit[0],
            *(unit[1:-1] - lo[1:, None] * unit[0]),
            *(hi[1:, None] * unit[0] - unit[1:-1]),
        ]
        bound = np.array([x[3] for x in fixed])
        cones = [cb.NonnegativeConeT(len(inequalities) + len(fixed))]
        As = [
            -np.array(inequalities),
            -np.column_stack([np.array([x[2] for x in fixed]), np.ones(len(fixed))]),
        ]
        bs = [np.zeros(len(inequalities)), -bound]
        for s in self.gaussian:
            As.extend(
                [
                    -s.radius * unit[-1],
                    np.c_[s.g.W @ Q[s.index], np.zeros(len(s.index))],
                ]
            )
            bs.extend([np.array([s.radius]), s.g.W @ s.g.y])
            cones.append(cb.SecondOrderConeT(len(s.index) + 1))
        opt = cb.DefaultSettings()
        opt.verbose = False
        opt.max_threads = 1
        opt.max_iter = 200
        opt.tol_feas = opt.tol_gap_abs = opt.tol_gap_rel = 1e-9
        obj = cb.DefaultSolver(
            csc_matrix((d, d)),
            unit[-1],
            csc_matrix(np.vstack(As)),
            np.concatenate(bs),
            cones,
            opt,
        ).solve()
        if primal:
            return np.asarray(obj.x)
        z = np.asarray(obj.z)
        j = len(inequalities) + len(fixed)
        h = np.maximum(z[len(inequalities) : j], 0)
        weights = {}
        for s in self.gaussian:
            w = -s.g.W.T @ z[j + 1 : j + len(s.index) + 1]
            j += len(s.index) + 1
            weights[s.key] = w
        if j != len(z):
            raise ValueError("coordinate order")
        return obj.x[-1], weights, h

    def evaluate(self, m, weights, h):
        a = np.zeros(2 * len(self.z))
        c = 0.0
        for s in self.gaussian:
            w = weights[s.key]
            c += s.lower(w)
            np.add.at(a, s.index, w)
        coeff = a @ self.matrix(m)
        for w, (_, _, x, y) in zip(h, self.faces(m)[: len(h)], strict=True):
            coeff += w * x
            c += w * y
        lo, hi, _ = m.box()
        upper = coeff[0] + np.maximum(coeff[1:] * lo[1:], coeff[1:] * hi[1:]).sum()
        return c, upper, coeff

    def separate(self, m, fixed):
        cost, weights, h = self.proposal(m, fixed)
        if not cost > 1e-8:
            return None
        # Leave a strict margin on BOTH sides by subtracting a small
        # positive multiple of one measured upper bound.
        c = self.evaluate(m, weights, h)[0]
        if not c > 1e-8:
            return None
        s = next(g for g in self.gaussian if g.key == "radial_official")
        e = np.zeros(len(s.index))
        e[0] = -1
        weights[s.key] += 0.25 * c / (-s.lower(e)) * e
        for digits in [8, 11, 14]:
            w = {k: np.round(t, digits) for k, t in weights.items()}
            v = np.round(h, digits)
            lower, upper, a = self.evaluate(m, w, v)
            if lower > 1e-8 and upper < -1e-8:
                return lower, upper, w, v, a
        return None


def sweep(out, bounds, prefix, models):
    results, projections, priors = [], [], []
    for k in models:
        if not k.startswith("b"):
            continue
        m = MODELS[k]
        faces = bounds.faces(m)
        for group in ("angular", "candle", "volume", "forest", "peak"):
            n = max(i for i, x in enumerate(faces) if x[0] == group) + 1
            ans = bounds.separate(m, faces[:n])
            if ans is None:
                continue
            lower, upper, w, h, _ = ans
            used = [g for g, t in w.items() if np.any(t)] + [
                s[1] for u, s in zip(h, faces[:n], strict=True) if u
            ]
            print(k, group, lower, upper, len(used), flush=True)
            results.append([k, group, lower, upper, "|".join(used)])
            for name, t in w.items():
                projections.extend(
                    [k, name, j, format(v, ".17g")] for j, v in enumerate(t) if v
                )
            priors.extend(
                [k, item[1], format(v, ".17g")]
                for v, item in zip(h, faces[:n], strict=True)
                if v
            )
            break
        else:
            print(k, "open", flush=True)
    write(out / (prefix + "_weights.csv"), "model block row weight", projections)
    write(out / (prefix + "_faces.csv"), "model key weight", priors)
    write(out / (prefix + ".csv"), "model group lower upper source", results)


if __name__ == "__main__":
    b = Bench(options())
    sweep(
        b.args.out,
        Limits(b),
        "separation",
        (r["model"] for r in table(b.args.out / "common_fits.csv")),
    )
