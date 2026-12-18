"""Attempt to imitate each ΛCDM triplet with all retained forms, including previous costs."""

from functools import lru_cache
from itertools import permutations

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from cluster_fit import table
from continuation import radial
from control_design import Z, logs, windows
from gas_data import distances, gas, pressure
from gas_distance import CONVENTIONS, PRESSURE, REF, Mixture, fit_d, fit_p
from gas_fraction import Model, observables
from gas_refit import LIMIT, MODES
from high_fit import Extension
from high_forest import variants
from joint import MAIN, Bench, check, ratio
from local_disks import hosts
from local_repair import additional
from menu_refit import AllLimits
from releases import MODELS, options, write
from reserve import NONE
from resolving import TOL, retained

# isort: split
from disk_refit import CUT, cost
from external import masers
from monotone import Form, atoms

BOUND = 0.005
INDEX = [1, 15, 25]
I, J = np.asarray(list(permutations(range(3), 2))).T


def embedding(k, m, t):
    if k == "lcdm":
        return t
    if k == "fluid":
        return np.r_[t, 3.0]
    if k == "cpl":
        return np.r_[t, -1.0, 0.0]
    if isinstance(m, Form) and m.root == 2 and 0 in m.support:
        return np.r_[t[0], np.where(np.asarray(m.support) == 0, t[1], 0.0)]
    return None


def basis(m, n=32):
    # First column multiplies 1. Unselected controls also equal 1.
    z, w = windows(n)
    z = z[INDEX]
    k = len(m.box()[2])

    def apply(t):
        return radial(m, t, z.ravel()).reshape(z.shape) @ w

    b = apply(np.zeros(k))
    return np.stack([b] + [apply(t) - b for t in np.eye(k)[1:]], axis=1)


def kernel(m):
    if isinstance(m, Form):
        z, w = windows(32)
        b = atoms(z[INDEX])[:, :, m.support]
        p = -1 / m.root

        def evaluate(t):
            y = 1 + b @ t[1:]
            v = y**p
            g = ((p * v / y * w)[:, None, :] @ b)[:, 0]
            return v @ w, np.c_[np.zeros(len(v)), g]
    else:
        a = basis(m)
        G = a.copy()
        G[:, 0] = 0

        def evaluate(t):
            return a @ np.r_[1.0, t[1:]], G

    return evaluate


def radius(v):
    if min(v) <= 0:
        raise ValueError("non-positive synthetic reading")
    return np.ptp(np.log(v)) / 2


class Fit:
    def __init__(self, b):
        self.data = retained(b.args)
        self.panels = {s: b.panel(s, NONE) for s in MAIN}
        self.baselines = {
            s: self.panels[s].result(MODELS["lcdm"], self.data[s, "lcdm"][1])
            for s in MAIN
        }
        self.box = Extension(AllLimits(b), next(variants(b.args)))
        self.sample = hosts(b.args)
        self.v = np.asarray([values for _, values in self.sample])
        self.fine = windows(64)
        self.mocks = {
            s: np.exp(logs(MODELS["lcdm"], r.theta, self.fine)[INDEX])
            for s, r in self.baselines.items()
        }

    def attempt(self, target, s, k, restrictions=None):
        panel = self.panels[s]
        m = MODELS[k]
        ref = self.baselines[s]
        _, t, A = self.data[s, k]
        mu = self.mocks[target]
        box = self.box
        box.use(m)
        fn = box.pool.at(m)
        fit = panel.predictor(m)

        def direct(x):
            return radius(np.exp(logs(m, x, self.fine)[INDEX]) / mu)

        initial = direct(t)
        cap = ref.chi + LIMIT
        best = None
        scans = []

        def inspect(tag, x, code, it):
            nonlocal best
            slack = box.scores(x, fn)[0]
            t = x[:-1]
            g = panel.result(m, t)
            flow = cost(m, t, self.v)
            passed = bool(min(slack) >= 0.5 * GUARD and flow <= CUT and g.chi <= cap)
            if passed and restrictions is not None:
                passed = bool(min(restrictions(t)[0]) >= 0)
            value = direct(t) if min(slack) >= 0 else np.nan
            scans.append(
                [
                    target,
                    s,
                    k,
                    tag,
                    code,
                    it,
                    g.chi - ref.chi,
                    flow,
                    min(slack),
                    value if np.isfinite(value) else "",
                    int(passed),
                ]
            )
            if not passed or (best is not None and value >= best[0]):
                return
            best = (value, x, g, flow, slack, tag)

        inspect("previous", np.r_[t, A], 0, 0)
        if best is None:
            raise ValueError((target, s, k, "invalid baseline", scans))
        exact = embedding(k, m, self.baselines[target].theta)
        if exact is not None:
            inspect("embedded", np.r_[exact, self.data[target, "lcdm"][-1]], 0, 0)
            if best[0] > 1e-10:
                raise ValueError((s, k, "missing embedding", scans))
        else:
            if not isinstance(m, Form) and not m.n:
                raise ValueError("unknown windows")
            predict = kernel(m)
            lo, hi, _ = m.box()
            lower = np.r_[lo, 1.0e-5, -4 * np.ones(5), 0.0]
            upper = np.r_[hi, 1.0e5, 4 * np.ones(5), 5.0]
            scale = np.r_[
                8.0, np.maximum(0.1, abs(t[1:]) * 0.25), 1.0, np.ones(5), 0.02
            ]
            bounds = list(zip(lower / scale, upper / scale, strict=True))

            def objective(y):
                v = np.zeros_like(y)
                v[-1] = 1.0
                return y[-1], v

            @lru_cache(maxsize=1)
            def constraint(key):
                x = np.frombuffer(key, dtype=float) * scale
                th = x[:-7]
                l, L = box.scores(x[:-6], fn)
                a, G = additional(m, x[:-1], self.v)
                w, F = fit(th)
                q, D = predict(th)
                ratio = q / mu
                grad = D / mu[:, None]
                # A common free scale exists iff max(q/mu)/min(q/mu) <= 1+E.
                edges = (1 + x[-1]) * ratio[J] - ratio[I]
                vals = np.r_[l - GUARD, a - GUARD, (cap - w @ w) / 10 - GUARD, edges]
                jac = np.zeros((len(vals), len(x)))
                i, j = len(l), len(l) + len(a)
                jac[:i, :-6] = L
                jac[i:j, :-1] = G
                jac[j, :-7] = -w @ F / 5
                jac[j + 1 :, :-7] = (1 + x[-1]) * grad[J] - grad[I]
                jac[j + 1 :, -1] = ratio[J]
                if restrictions is not None:
                    more, gradient = restrictions(th)
                    vals = np.r_[vals, more - GUARD]
                    jac = np.vstack((jac, np.pad(gradient, ((0, 0), (0, 7)))))
                return vals, jac * scale

            for label in (s, *[q for q in MAIN if q != s]):
                _, start, ruler = self.data[label, k]
                eps = np.array(
                    [r[-1] for r in masers(panel.result(m, start), self.sample)]
                )
                seed = np.r_[
                    start, ruler, np.clip(eps, -4, 4), np.expm1(2 * direct(start))
                ]
                sol = minimize(
                    objective,
                    seed / scale,
                    jac=True,
                    method="SLSQP",
                    bounds=bounds,
                    constraints={
                        "type": "ineq",
                        "fun": lambda y: constraint(y.tobytes())[0],
                        "jac": lambda y: constraint(y.tobytes())[1],
                    },
                    options={"maxiter": 220, "ftol": 1e-10},
                )
                inspect(
                    "from_" + label,
                    np.clip(sol.x * scale, lower, upper)[:-6],
                    sol.status,
                    sol.nit,
                )
                if best[0] < BOUND - TOL:
                    break
        value, x, g, flow, slack, tag = best
        box.confirm(m, x, slack)
        delta = check(panel, g)
        diff = abs(flow - sum(r[-1] ** 2 for r in masers(g, self.sample)))
        means = np.exp(logs(m, g.theta, self.fine)[INDEX])
        gap = max(abs(np.exp(logs(m, g.theta, windows(32))[INDEX]) - means))
        if exact is None:
            gap = max(gap, max(abs(predict(g.theta)[0] - means)))
        if gap > 2e-11 or diff > 1e-6:
            raise ValueError("independent verification")
        factors = np.log(means / mu)
        shift = -(max(factors) + min(factors)) / 2
        if abs(value - max(abs(factors + shift))) > 1.0e-12:
            raise ValueError("scale error")
        tight = "|".join(box.labels[j] for j in np.flatnonzero(slack < 2 * GUARD))
        return (
            x,
            [
                target,
                s,
                k,
                tag,
                int(exact is not None),
                initial,
                value,
                np.exp(shift),
                *mu,
                *means,
                ratio(m, g.theta),
                g.offset,
                g.chi - ref.chi,
                g.score - ref.score,
                flow,
                min(slack),
                tight,
                gap,
                delta,
                diff,
            ],
            scans,
        )


def clusters(a, data):
    g, d, p = gas(a), distances(a), pressure(a)
    mix = Mixture(p)
    ref = observables(MODELS["lcdm"], REF, p.z)[1]
    gas_cost, angular, aperture = [], [], []
    for k, t in data:
        m = MODELS[k] if isinstance(k, str) else k
        model = Model(g, *observables(m, t, g.z))
        gas_cost.append([model.profile(v).cost for v in MODES])
        angular.append(observables(m, t, d.z)[1])
        aperture.append(observables(m, t, p.z)[1])
    costs = np.array(gas_cost).T.tolist()
    labels = list(MODES)
    for tag, s in PRESSURE:
        costs.append(fit_p(p, mix, np.array(aperture), ref, tag, s)[1])
        labels.append(tag + str(int(s * 100)))
    for name, plasma in d.values.items():
        for mode in CONVENTIONS:
            if not mode.startswith("table_"):
                costs.append(fit_d(np.array(angular), plasma, mode)[1])
                labels.append(name + "_" + mode)
    if len(set(labels)) != 17:
        raise ValueError(labels)
    return labels, np.asarray(costs).T


def run(b):
    a = b.args
    front = [
        r
        for r in table(a.out / "resolving_front.csv")
        if r["choice"] == "most" and float(r["log_bound"]) == BOUND
    ]
    if len(front) != 1 or list(Z[INDEX]) != [
        float(front[0][q]) for q in ("low", "mid", "high")
    ]:
        raise ValueError("change of target")
    f = Fit(b)
    keys = sorted({k for _, k in f.data})
    results = []
    scans = []
    for target in MAIN:
        for s in MAIN:
            for i, k in enumerate(keys):
                x, row, attempts = f.attempt(target, s, k)
                scans.extend(attempts)
                results.append((x, row))
                if i % 30 == 0:
                    print("refit", target, s, i, k, flush=True)
    write(
        a.out / "resolving_starts.csv",
        "mock sample model start solver niter training flow margin bound earlier_ok",
        scans,
    )
    report(a, f, results, "resolving", "refit")


def report(a, f, results, prefix, tag):
    labels, totals = clusters(
        a,
        [("lcdm", f.baselines[s].theta) for s in MAIN]
        + [(r[2], x[:-1]) for x, r in results],
    )
    costs = []
    rows = []
    for j, (x, row) in enumerate(results):
        target, s, k = row[:3]
        dt = totals[j + len(MAIN)] - totals[MAIN.index(s)]
        costs.append([target, s, k, *dt])
        ok = max(dt) <= LIMIT
        flags = [
            int(row[5] < BOUND - TOL),
            int(row[6] < BOUND - TOL),
            int(row[6] < 2 * BOUND - TOL),
        ]
        rows.append(
            [
                *row,
                max(dt),
                labels[int(np.argmax(dt))],
                int(ok),
                *flags,
                format(x[-1], ".17g"),
                *[format(t, ".17g") for t in x[:-1]],
                *([""] * (14 - len(x))),
            ]
        )
        if not ok:
            print("open cluster check", target, s, k, max(dt), flush=True)
    write(a.out / (prefix + "_gas.csv"), "mock sample model " + " ".join(labels), costs)
    write(
        a.out / (prefix + "_" + tag + ".csv"),
        "mock sample model start embedded previous_bound bound scale low mid high pred_low pred_mid pred_high R step training dQ flow margin tight quadrature direct_gap flow_gap max_cluster worst cluster_ok previous_fit matches overlaps ruler h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
