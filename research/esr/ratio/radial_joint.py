"""Try to lower the worst radial residual while keeping a single earlier witness."""

from functools import lru_cache

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from continuation import radial
from gas_data import gas
from gas_fraction import Model, observables
from gas_refit import LIMIT, MODES, profile_gradient
from heritage import FIDS, SPEED
from joint import MAIN, Bench, MixedPool, check, ratio
from local_repair import additional
from radial_bounded import TARGETS, slopes
from radial_evaluate import parameters, trials
from radial_minimax import Experiment, Linear, linear
from radial_network import inputs, panels
from releases import MODELS, options, write
from resolving_refit import Fit, clusters

# isort: split
from disk_refit import CUT, cost
from external import masers
from physics import rates


def response(X, m):
    if linear(m):
        v = Linear(X, m)
        if m.label == "cubic":
            raise ValueError("unexpected surviving cubic")
        p = -1 / v.e

        def shape(t):
            y = v.B[:, 0] + v.B[:, 1:] @ t[1:]
            h = y**p
            return h, np.c_[np.zeros(len(h)), (p * h / y)[:, None] * v.B[:, 1:]]
    else:

        def shape(t):
            return radial(m, t, X.z), np.stack(
                [
                    radial(m, t + 1.0e-20j * k, X.z).imag / 1.0e-20
                    for k in np.eye(len(t))
                ],
                axis=1,
            )

    return shape


class Peaks:
    lower_stop = 1.3399831

    def __init__(self, X, mode):
        self.X, self.mode = X, mode
        clock = np.array([k.startswith("bc03.") for k in X.names])
        self.code = np.where(clock, 0, np.where(X.inv, 1, 2))
        # Multiple panels repeat the exact same inequalities. Solve once,
        # then re-evaluate all 136 original entries.
        if mode == "free":
            ids = np.where(X.inv[X.i], X.idx[X.j], X.idx[X.i])
            oth = np.where(X.inv[X.i], X.idx[X.i], X.idx[X.j])
            self.keep = np.sort(
                np.unique(
                    np.c_[ids, oth, X.a, X.b, X.c, X.d], axis=0, return_index=True
                )[1]
            )
        else:
            self.keep = np.sort(
                np.unique(np.c_[X.idx, X.y, X.s, self.code], axis=0, return_index=True)[
                    1
                ]
            )

    def values(self, x, eval_shape, all_rows=False):
        X = self.X
        k = slice(None) if all_rows else self.keep
        r, Q = eval_shape(x[:-1])
        if self.mode == "free":
            # H_i/H_j or its reciprocal. Multiply through by the two rates.
            a = np.where(X.inv[X.i[k]], X.idx[X.j[k]], X.idx[X.i[k]])
            b = np.where(X.inv[X.i[k]], X.idx[X.i[k]], X.idx[X.j[k]])
            # E_i/E_j = r_j/r_i. Cost = (y_i r_i - y_j r_j)/(s_i r_i+s_j r_j).
            h, u = r[a], r[b]
            scale = X.c[k] * h + X.d[k] * u
            w = (X.a[k] * h - X.b[k] * u) / scale
            grad = (
                (X.a[k] - X.c[k] * w)[:, None] * Q[a]
                - (X.b[k] + X.d[k] * w)[:, None] * Q[b]
            ) / scale[:, None]
            return w, np.c_[grad, np.zeros(len(w))]
        groups = self.code[k]
        j = X.idx[k]
        A = x[-1]
        u = r[j]
        coeff = np.choose(groups, [x[0], A, SPEED / (A * FIDS)])
        y = coeff * np.where(groups == 1, u, 1 / u)
        J = np.c_[
            (np.where(groups == 1, 1.0, -1.0) * y / u)[:, None] * Q[j],
            np.where(groups == 0, 0, np.where(groups == 1, y, -y)) / A,
        ]
        J[:, 0] += np.where(groups == 0, 1 / u, 0.0)
        w = (y - X.y[k]) / X.s[k]
        G = J / X.s[k, None]
        return np.r_[w, -w], np.vstack([G, -G])

    def direct(self, m, x):
        X = self.X
        r = radial(m, x[:-1], X.z)[X.idx]
        if self.mode == "free":
            return X.compute(m, x[:-1])
        h = x[0] / r
        y = np.where(X.inv, x[-1] * r, SPEED / (x[-1] * FIDS * r))
        y = np.where(self.code == 0, h, y)
        res = (y - X.y) / X.s
        j = np.argmax(abs(res))
        return abs(res[j]), X.names[j] + ("+" if res[j] >= 0 else "-")


FLOOR_BAND = 1.34


class Constrained:
    def __init__(self, b):
        self.f = Fit(b)
        self.trials = trials(b.args)
        self.X = Experiment(dict(panels(inputs(b.args.out)[0]))["all"])
        self.tests = {mode: Peaks(self.X, mode) for mode in ("free", "linked")}
        self.gas = gas(b.args)
        self.pool = MixedPool(self.gas.z)
        self.limits = {}
        for s, g in self.f.baselines.items():
            anchor = Model(self.gas, *observables(g.model, g.theta, self.gas.z))
            self.limits[s] = {q: anchor.profile(q).cost + LIMIT for q in MODES}
        self.attempts = []
        self.fitted = {}
        self.contrast = MixedPool(np.array([0.7, 1.5]))

    def fit(self, mode, bounded, s, k, direction=0, physics=None):
        f = self.f
        box = f.box
        m = MODELS[k]
        box.use(m)
        fn = box.pool.at(m)
        eval_shape = response(self.X, m)
        radial_test = self.tests[mode]
        panel, ref = f.panels[s], f.baselines[s]
        predictor = panel.predictor(m)
        _, t, A = f.data[s, k]
        low, high, _ = m.box()
        scale = np.r_[8.0, np.maximum(0.10, abs(t[1:]) * 0.25), 1.0, np.ones(5), 1.0]
        lo = np.r_[low, 1.0e-5, -4 * np.ones(5), 0.0]
        hi = np.r_[high, 1.0e5, 4 * np.ones(5), 1000.0]
        if direction:
            hi[-1] = FLOOR_BAND - 1.0e-6
        bounds = list(zip(lo / scale, hi / scale, strict=True))
        G = slopes(m, 16, True) if bounded and k != "lcdm" else np.empty((0, len(t)))
        B = G.copy()
        B[:, 0] = 0.0
        gas_eval = self.pool.at(m)
        required = []
        active = []
        best = None
        evaluate_R = self.contrast.at(m)

        def inspect(tag, x, status, it):
            nonlocal best
            slack = box.scores(x, fn)[0]
            u = x[:-1]
            g = panel.result(m, u)
            flow = cost(m, u, f.v)
            slope = np.min(G[:, 0] + B @ u, initial=1.0)
            w, edge = radial_test.direct(m, x)
            vals = radial_test.values(x, eval_shape, True)[0]
            if abs(w - max(vals)) > 1.0e-7:
                raise ValueError(("radial check", s, k, mode, w, max(vals)))
            ok = bool(
                min(slack) >= GUARD * 0.5
                and flow <= CUT
                and g.chi <= ref.chi + LIMIT
                and slope >= 0
                and (not direction or w <= FLOOR_BAND)
            )
            kinetic = min(physics(u)[0]) if physics else None
            if physics:
                ok = ok and kinetic > 0
            gap = {}
            if ok:
                anchor = Model(self.gas, *observables(m, u, self.gas.z))
                gap = {q: anchor.profile(q).cost - self.limits[s][q] for q in MODES}
            failed = [q for q in MODES if gap.get(q, 0.0) > 0]
            ok = ok and not failed
            self.attempts.append(
                [
                    mode,
                    int(bounded),
                    s,
                    k,
                    tag,
                    status,
                    it,
                    min(slack),
                    slope,
                    g.chi - ref.chi,
                    flow,
                    w,
                    "|".join(required),
                    "|".join(failed),
                    int(ok),
                    *([kinetic] if physics else []),
                ]
            )
            if ok and (
                best is None
                or (
                    direction * ratio(m, u) < direction * ratio(m, best[1][:-1])
                    if direction
                    else w < best[0]
                )
            ):
                best = (w, x.copy(), slack, flow, edge, g, tag, slope)
            return failed

        def objective(y):
            g = np.zeros_like(y)
            if direction:
                q, _, J, _ = evaluate_R((y * scale)[:-7])
                v = direction * 20 * q[1] / q[0]
                g[:-7] = v * (J[1] / q[1] - J[0] / q[0]) * scale[:-7]
                return v, g
            g[-1] = 1.0
            return y[-1], g

        @lru_cache(maxsize=1)
        def constraint(key):
            y = np.frombuffer(key, dtype=float) * scale
            x, u = y[:-6], y[:-7]
            l, L = box.scores(x, fn)
            a, P = additional(m, y[:-1], f.v)
            e, F = predictor(u)
            w, J = radial_test.values(x, eval_shape)
            v = np.r_[
                l - GUARD,
                a - GUARD,
                (ref.chi + LIMIT - e @ e) / 10 - GUARD,
                G[:, 0] + B @ u - GUARD,
                y[-1] - w,
            ]
            grad = np.zeros((len(v), len(y)))
            i, j = len(l), len(l) + len(a)
            grad[:i, :-6] = L
            grad[i:j, :-1] = P
            grad[j, :-7] = -e @ F / 5
            grad[j + 1 : j + 1 + len(G), :-7] = B
            grad[-len(w) :, :-6] = -J
            grad[-len(w) :, -1] = 1.0
            for q in required:
                value, diff = profile_gradient(self.gas, m, gas_eval, u, q)
                v = np.r_[v, self.limits[s][q] - value - GUARD]
                grad = np.vstack([grad, np.r_[-diff, np.zeros(7)]])
            if physics:
                vals, jac = physics(u)
                v = np.r_[v, vals - GUARD]
                grad = np.vstack([grad, np.pad(jac, ((0, 0), (0, 7)))])
            return v, grad * scale

        inspect("earlier", np.r_[t, A], 0, 0)
        seed = [(q, *f.data[q, k][1:]) for q in (s, *[v for v in MAIN if v != s])]
        if bounded and k != "lcdm":
            trial = parameters(self.trials["bounded", k])
            seed.append(("radial", np.r_[t[0], trial[1:]], A))
        if direction:
            seed = []
            for sample in MAIN:
                point = self.fitted.get((mode, bounded, sample, k))
                if point is not None:
                    seed.append(("near_" + sample, point[:-1], point[-1]))
                    inspect("from_" + sample, point, 0, 0)
        else:
            for key in (("free", bounded, s, k), (mode, True, s, k)):
                if key in self.fitted:
                    point = self.fitted[key]
                    label = "from_" + key[0] + "_" + str(int(key[1]))
                    inspect(label, point, 0, 0)
                    seed.append((label, point[:-1], point[-1]))
        if physics:
            seed = physics.seed
            for label, start, ruler in seed:
                inspect(label + "_given", np.r_[start, ruler], 0, 0)
        for label, start, ruler in seed:
            if (
                not direction
                and mode == "linked"
                and best
                and best[0] < radial_test.lower_stop
            ):
                break
            eps = np.array([r[-1] for r in masers(panel.result(m, start), f.sample)])
            x0 = np.r_[start, ruler]
            y0 = np.r_[x0, np.clip(eps, -4, 4), radial_test.direct(m, x0)[0]]
            while True:
                constraint.cache_clear()
                sol = minimize(
                    objective,
                    y0 / scale,
                    jac=True,
                    method="SLSQP",
                    bounds=bounds,
                    constraints={
                        "type": "ineq",
                        "fun": lambda y: constraint(y.tobytes())[0],
                        "jac": lambda y: constraint(y.tobytes())[1],
                    },
                    options={"maxiter": 180, "ftol": 1.0e-10},
                )
                result = np.clip(sol.x * scale, lo, hi)
                active = inspect(label, result[:-6], sol.status, sol.nit)
                more = [q for q in active if q not in required]
                if not more:
                    break
                required.extend(more)
                y0 = result
        if best is None and physics:
            return None
        if best is None:
            raise ValueError(("no joint fit", mode, bounded, s, k, self.attempts[-4:]))
        w, x, slack, flow, edge, g, tag, slope = best
        box.confirm(m, x, slack)
        direct = check(panel, g)
        delta = abs(flow - sum(r[-1] ** 2 for r in masers(g, f.sample)))
        if delta > 1.0e-6:
            raise ValueError((s, k, "maser profile", delta))
        z = np.linspace(0, 2.81, 2811)
        v = rates(m, g.theta, z)
        exponent = 1.5 * v[:, 1] / v[:, 0]
        baseline = radial_test.direct(m, np.r_[t, A])[0]
        row = [
            mode,
            int(bounded),
            s,
            k,
            tag,
            baseline,
            w,
            edge,
            ratio(m, g.theta),
            g.offset,
            g.sn - ref.sn,
            g.clocks - ref.clocks,
            g.chi - ref.chi,
            g.score - ref.score,
            flow,
            min(slack),
            slope,
            min(exponent),
            max(exponent),
            direct,
            delta,
        ]
        if not direction:
            self.fitted[mode, bounded, s, k] = x
        return x, row


def run(b):
    a = b.args
    solver = Constrained(b)
    results = []
    keys = sorted({k for s, k in solver.f.data})
    for bounded in (True, False):
        for mode in ("free", "linked"):
            for s in MAIN:
                for i, k in enumerate(keys):
                    if bounded and k not in (*TARGETS, "lcdm"):
                        continue
                    x, r = solver.fit(mode, bounded, s, k)
                    results.append((x, r))
                    if bounded or i % 30 == 0:
                        print(mode, bounded, s, i, k, r[6], flush=True)
    f = solver.f
    refs = [("lcdm", f.baselines[s].theta) for s in MAIN]
    data = refs + [(row[3], x[:-1]) for x, row in results]
    labels, C = clusters(a, data)
    rows, terms = [], []
    for j, (x, r) in enumerate(results):
        diffs = C[j + len(MAIN)] - C[MAIN.index(r[2])]
        i = np.argmax(diffs)
        if diffs[i] > LIMIT:
            raise ValueError((r[:5], labels[i], diffs[i]))
        rows.append(
            [
                *r,
                diffs[i],
                labels[i],
                *(format(v, ".17g") for v in [x[-1], *x[:-1]]),
                *([""] * (14 - len(x))),
            ]
        )
        terms.append([*r[:4], *diffs])
    write(
        a.out / "radial_joint.csv",
        "mode slope sample model start prior width edge R step dSN dCC training dQ flow margin slope_margin min_s max_s direct_gap flow_gap max_cluster worst A h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )
    write(
        a.out / "radial_joint_terms.csv",
        "mode slope sample model " + " ".join(labels),
        terms,
    )
    write(
        a.out / "radial_joint_starts.csv",
        "mode slope sample model start status iterations margin slope_margin training flow width active failed accepted",
        solver.attempts,
    )


if __name__ == "__main__":
    run(Bench(options()))
