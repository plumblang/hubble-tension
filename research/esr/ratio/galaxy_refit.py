"""Refit the same radial candidates with alternative pair weights on the actual selections."""

from copy import copy

import numpy as np
from scipy.sparse import csr_matrix

from cluster_fit import table
from galaxy_bounds import project, response
from galaxy_projection import cases, points
from gas_refit import LIMIT
from joint import MAIN, Bench, ratio
from radial_evaluate import parameters
from radial_joint import Constrained, Peaks
from radial_joint import response as point_basis
from radial_local import Attempt, cross_check
from radial_local_proof import curves
from radial_network import FIDS, SPEED
from radial_scalar import Field
from radial_spline import Local
from releases import MODELS, options, write
from resolving_refit import clusters

# isort: split
from disk_refit import CUT


class WindowPeaks(Peaks):
    """Replace the entry, or require the original and both alternative projections."""

    lower_stop = -1.0

    def __init__(self, base, out, kernels, policy):
        X = copy(base)
        if policy not in ("moved", "robust"):
            raise ValueError(policy)
        self.policy = policy
        methods = ("radial", "wide") if policy == "robust" else ("radial",)
        rows = cases(out)
        self.zdata = base.z.copy()
        xvalues = [base.z]
        mapping = {}
        indices = list(range(len(base.names)))
        names = list(base.names)
        idx = list(base.idx)
        for mode in methods:
            for name, r in rows:
                code = (name, r.z, mode)
                if code not in mapping:
                    mapping[code] = project(kernels, (name, mode, "path"), r.z)
                    xvalues.append(mapping[code][0])
                i = base.names.index(r.key)
                last = len(base.z) + list(mapping).index(code)
                if policy == "robust":
                    indices.append(i)
                    names.append(mode + "_" + r.key)
                    idx.append(last)
                else:
                    idx[i] = last
                    names[i] = mode + "_" + r.key
        X.names = names
        X.idx = np.asarray(idx)
        X.inv, X.y, X.s = base.inv[indices], base.y[indices], base.s[indices]
        super().__init__(X, "linked")
        grid = copy(base)
        grid.z = np.unique(np.concatenate(xvalues))
        self.grid = grid
        self.maps = list(mapping.items())
        row = list(range(len(base.z)))
        col = np.searchsorted(grid.z, base.z).tolist()
        coef = [1.0] * len(base.z)
        for j, (_, (z, w)) in enumerate(self.maps):
            row.extend([j + len(base.z)] * len(w))
            col.extend(np.searchsorted(grid.z, z))
            coef.extend(w)
        self.M = csr_matrix(
            (coef, (row, col)), shape=(len(base.z) + len(mapping), len(grid.z))
        )
        self.identity = Peaks(base, "linked")

    def bind(self, m):
        self.m = m
        self.key = ("local" if isinstance(m, Local) else "analytic",)
        if isinstance(m, Local):
            self.fn = m.radial(self.grid.z)
        else:
            self.fn = point_basis(self.grid, m)
        return self

    def averaged(self, t):
        v, J = self.fn(t)
        return self.M @ v, self.M @ J

    def values(self, x, eval_shape, all_rows=False):
        return super().values(x, self.averaged, all_rows)

    def audit(self, x):
        t = x[:-1]
        r = points(self.key, self.m, t, self.grid.z)
        p = r[np.searchsorted(self.grid.z, self.zdata)]
        q = [w @ r[np.searchsorted(self.grid.z, z)] for _, (z, w) in self.maps]
        return np.r_[p, q]

    def evaluate(self, x):
        X = self.X
        entries = self.audit(x)
        r = entries[X.idx]
        estimate = np.choose(
            self.code, [x[0] / r, x[-1] * r, SPEED / (x[-1] * FIDS * r)]
        )
        return r, estimate, (estimate - X.y) / X.s

    def direct(self, m, x):
        if m is not self.m:
            raise ValueError("model mismatch")
        s = self.evaluate(x)[-1]
        j = np.argmax(abs(s))
        return abs(s[j]), self.X.names[j] + ("+" if s[j] >= 0 else "-")

    def pointwidth(self, x):
        def center(t):
            r = points(self.key, self.m, t, self.zdata)
            return r, np.zeros((len(r), len(t)))

        return max(self.identity.values(x, center, True)[0])


def catalog(a):
    for stage in ("joint", "scalar"):
        for r in table(a.out / f"radial_{stage}.csv"):
            if stage == "joint" and (r["slope"] != "1" or r["mode"] != "linked"):
                continue
            m = MODELS[r["model"]]
            key = stage + r.get("dust", ""), r["sample"], r["model"]
            yield (
                key,
                m,
                np.r_[parameters(r), float(r["A"])],
                float(r["dust"]) if "dust" in r else None,
            )
    for row, m, v in curves(a):
        if row["scope"] == "joint" and float(row["width"]) <= 1.34:
            yield (
                ("local", row["sample"], "spline" + row["id"]),
                m,
                np.array(v, float),
                m.d,
            )


def fit(solver, trial, entry, starts):
    key, m, prior, d = entry
    stage, s, k = key
    trial.bind(m)
    if stage == "local":
        t = Attempt(solver, m, s, True)
        x, sequence = t.fit(True, prior)
        for j, v in enumerate(sequence):
            starts.append([trial.policy, *key, str(j), *v[:2], v[5], v[9], v[2], v[4]])
        q = sequence[-1][5:]
        extra = max(cross_check(t, x, True))
        cost, step, flow, margin = q[4], q[5], q[7], q[6]
        if min(q[11:14]) <= 0:
            raise ValueError("local controls")
    else:
        physics = (
            Field(m, d, [("positive", prior[:-1], prior[-1])])
            if d is not None
            else None
        )
        solver.fitted = {("linked", True, s, k): prior}
        start = len(solver.attempts)
        sol = solver.fit("linked", True, s, k, physics=physics)
        if not sol:
            raise ValueError(("missing witness", key))
        x, q = sol
        for v in solver.attempts[start:]:
            starts.append([trial.policy, *key, *v[4:7], v[11], v[9], v[7], v[13]])
        cost, step, flow, margin = q[12], q[9], q[14], q[15]
        extra = max(q[-2:])
    w, edge = trial.direct(m, x)
    diff = abs(w - max(trial.values(x, None, True)[0]))
    if cost > LIMIT or flow > CUT or margin < 0 or diff > 1e-7:
        raise ValueError((key, cost, flow, margin, diff))
    return x, [
        trial.pointwidth(prior),
        trial.direct(m, prior)[0],
        trial.pointwidth(x),
        w,
        edge,
        ratio(m, prior[:-1]),
        ratio(m, x[:-1]),
        x[0],
        x[-1],
        step,
        cost,
        flow,
        margin,
        diff,
        extra,
    ]


def run(a):
    kernels = response(a.out)
    solver = Constrained(Bench(a))
    refs = [("lcdm", solver.f.baselines[s].theta) for s in MAIN]
    estimates, starts, params, terms, grid = [], [], [], [], []
    for policy in ("moved", "robust"):
        trial = WindowPeaks(solver.X, a.out, kernels, policy)
        solver.tests["linked"] = trial
        for entry in catalog(a):
            key, m, _, _ = entry
            i = len(estimates)
            x, res = fit(solver, trial, entry, starts)
            estimates.append(([i, policy, *key, *res], m, x[:-1]))
            params.extend([i, j, format(u, ".17g")] for j, u in enumerate(x))
            for name, r, v, t in zip(trial.X.names, *trial.evaluate(x), strict=True):
                grid.append([i, name, format(r, ".17g"), v, t])
            print(i, policy, *key, *res[:5], flush=True)
    labels, deltas = clusters(a, [*refs, *[(m, t) for _, m, t in estimates]])
    rows = []
    for i, (row, m, t) in enumerate(estimates):
        differences = deltas[i + len(MAIN)] - deltas[MAIN.index(row[3])]
        j = np.argmax(differences)
        terms.append([i, *differences])
        rows.append([*row, labels[j], differences[j], int(differences[j] <= LIMIT)])
    for basename, columns, data in [
        (
            "refit",
            "id policy stage sample model original projected refit_point width edge original_R R H0 A step cost flow margin gap external cluster max_cluster within",
            rows,
        ),
        (
            "trials",
            "policy stage sample model start status iterations width cost slack failed",
            starts,
        ),
        ("coefficients", "id position value", params),
        ("clusters", "id " + " ".join(labels), terms),
        ("audit", "id name rate prediction residual", grid),
    ]:
        write(a.out / f"galaxy_{basename}.csv", columns, data)


if __name__ == "__main__":
    run(options())
