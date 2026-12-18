"""Tighter necessary inequalities for the cells left open by training and windows."""

from collections import Counter

import clarabel as cb
import numpy as np
from scipy.sparse import csc_matrix

from cluster_fit import table
from gas_data import gas
from gas_fraction import CENTER, Model, observables
from gas_refit import LIMIT
from high_forest import variants
from high_separation import Extended
from joint import MAIN, Bench
from releases import MODELS, options, write
from resolving_cone import TRIALS
from resolving_simplex import COST_EPS, EPS, Cells, Panel, expand, logs_at
from separation import narrow

# isort: split
from histories import basis
from monotone import stencil
from observations import C


def ratio_support(V, Q):
    # x = (barycentric coordinates, 20 / normalized ruler). Every
    # condition has the form row.x >= 0. Test the sign of the weighted
    # sum at ALL coordinate vertices, regardless of the solver status.
    G = np.vstack([np.c_[V.T, np.zeros(V.shape[1])], Q])
    scale = np.max(abs(G), axis=1)
    G = G / np.maximum(1e-9, scale[:, None])
    if min(G.max(1)) < -EPS:
        return True
    m, n = G.shape
    opt = cb.DefaultSettings()
    opt.verbose = False
    opt.max_threads = 1
    opt.tol_feas = opt.tol_gap_abs = opt.tol_gap_rel = 1e-9
    # max t, subject to G x >= t and sum(x)=1, x>=0.
    A = np.vstack(
        [np.r_[np.ones(n), 0.0], np.c_[-np.eye(n), np.zeros(n)], np.c_[-G, np.ones(m)]]
    )
    sol = cb.DefaultSolver(
        csc_matrix((n + 1, n + 1)),
        np.r_[np.zeros(n), -1.0],
        csc_matrix(A),
        np.r_[1.0, np.zeros(n + m)],
        [cb.ZeroConeT(1), cb.NonnegativeConeT(n + m)],
        opt,
    ).solve()
    w = np.maximum(0, np.array(sol.z[-m:]))
    if not np.isfinite(w).all() or sum(w) <= 0:
        return False
    return bool(np.max((w / w.sum()) @ G) < -EPS)


def projection(cone, m, rows):
    if not m.label.startswith("b"):
        return np.empty((0, len(m.support) + 2))
    matrix = cone.matrix(m)
    vec = [np.r_[r, -h / 20] for _, _, r, h in cone.faces(m)]
    for s in cone.gaussian:
        y, C = s.g.y, s.g.cov
        B = matrix[s.index]
        directions = [*np.eye(len(y)), *(-np.eye(len(y)))]
        for u in rows:
            directions.append(np.linalg.solve(C, y - B @ u))
        for w in directions:
            if max(abs(w)) < 1e-12:
                continue
            w = w / max(abs(w))
            vec.append(np.r_[w @ B, -s.lower(w) / 20])
    return np.array(vec) + EPS


def concave(d):
    m = d.mean(0)
    return np.log(m), np.log(d), np.log(m) + d / m - 1


class Gas:
    def __init__(self, p, g):
        model = Model(g, np.ones(len(g.z)), C / (1 + g.z))
        self.z = g.z
        self.base = model.log_residual(CENTER)
        self.w = 1 / model.variance(CENTER)
        self.cuts = np.array(
            [
                Model(g, *observables(MODELS["lcdm"], p.retained[s, "lcdm"][1], self.z))
                .profile("fixed")
                .chi
                + LIMIT
                + COST_EPS
                for s in MAIN
            ]
        )
        if CENTER[0] != 0.39 or np.any(CENTER[2:5]):
            raise ValueError("unexpected gas model")

    def bound(self, r, d):
        center, _, hi = r
        middle, _, dh = d
        y = self.base - 0.39 * center - 1.11 * middle
        y = y - self.w @ y / self.w.sum()
        score = self.w * y
        g = -2 * score
        # The profiled quadratic has a supporting plane in log radii.
        dr = np.where(g >= 0, r[1], hi) - center
        dd = np.where(g >= 0, d[1], dh) - middle
        q = y @ score + (0.39 * dr + 1.11 * dd) @ g
        return self.cuts - q[:, None]


class Additional(Cells):
    def __init__(self, p, k, g, cone, rows):
        super().__init__(p, k)
        m = MODELS[k]
        self.g = g
        self.Q = projection(cone, m, rows)
        if self.power:
            R, D, w = stencil(g.z.tobytes(), 64)
            self.R = expand(R[:, m.support])
            self.D = expand(D[..., m.support])
            self.w = w
        else:
            self.R, self.D = [narrow(m, M) for M in basis(g.z, m.p, m.n)]

    def cluster(self, V):
        r = V @ self.R.T
        if self.power:
            rho = logs_at(r[:, :, None], np.ones(1))
            dist = logs_at(np.moveaxis(self.D @ V.T, -1, 0), self.w)
        else:
            rho = concave(r)
            dist = concave(V @ self.D.T)
        return self.g.bound(rho, dist)

    def test(self, V, mu, power):
        shape = (
            np.c_[
                V[:, 1:] - V[:, [0]] * self.lo,
                V[:, [0]] * self.hi - V[:, 1:],
                self.exterior(V, mu, power),
            ]
            + EPS
        )
        if min(shape.max(0)) < 0:
            return "shape"
        loss = self.training(V)
        if max(loss.max(0)) < 0:
            return "training"
        gas = self.cluster(V)
        if max(np.minimum(loss.max(0), gas.max(0))) < 0:
            return "gas"
        Q = np.c_[self.Q[:, :-1] @ V.T, self.Q[:, -1]]
        # Without earlier geometry the last variable is immaterial.
        if self.power:
            Q = np.array([np.r_[np.ones(len(V)), -1.0]])
        if all(
            ratio_support(np.c_[shape, loss[:, i], gas[:, i]], Q)
            for i in range(len(MAIN))
        ):
            return "separation"
        return ""

    def sweep(self, mu, power):
        queue = [(self.start, 0)]
        freq = Counter()
        n = 0
        deepest = 0
        while queue and n < 12000:
            V, d = queue.pop()
            n += 1
            deepest = max(deepest, d)
            result = self.test(V, mu, power)
            if result:
                freq[result] += 1
            elif d >= 68:
                queue.append((V, d))
                break
            else:
                queue.extend((v, d + 1) for v in self.split(V))
        return [
            "open" if queue else "covered",
            n,
            deepest,
            len(queue),
            *[freq[s] for s in ("shape", "training", "gas", "separation")],
        ]


def run(b):
    a = b.args
    p = Panel(b)
    c = Extended(b, next(variants(a)))
    g = Gas(p, gas(a))
    data = table(a.out / "resolving_joint.csv")
    report = []
    for r in table(a.out / "resolving_simplex.csv"):
        if r["result"] != "open":
            continue
        mock, k, rule = r["mock"], r["model"], r["rule"]
        rows = []
        for q in data:
            if q["model"] == k:
                rows.append(
                    float(q["ruler"])
                    * np.array(
                        [1] + [float(q[f"p{i}"]) for i in range(1, 13) if q[f"p{i}"]]
                    )
                )
        t = Additional(p, k, g, c, rows)
        row = [mock, rule, k, *t.sweep(p.frames[mock], TRIALS[rule])]
        report.append(row)
        print(*row, flush=True)
    write(
        a.out / "resolving_screen.csv",
        "mock rule model result cells depth remaining shape training gas separation",
        report,
    )


if __name__ == "__main__":
    run(Bench(options()))
