"""Fit raw candles and clocks with the same 136 linked rate bands using splines."""

from copy import copy
from functools import lru_cache
from types import SimpleNamespace

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from gas_fraction import Model, observables
from gas_refit import LIMIT, MODES, profile_gradient
from joint import MAIN, Bench, ratio
from menu_refit import BUDGET
from predictions import FOREST_CUT
from radial_joint import Constrained
from radial_spline import Local, Training, velocities
from releases import options, write
from resolving_refit import clusters
from windows import traces

# isort: split
from disk_refit import CUT, cost
from external import masers
from fitting import MAG


def limits(f, m, n):
    box = copy(f.box)
    box.count = 0
    base = box.base
    geom = m.operator(base.pool.z, n)
    at = [m.operator(d.z, n) for d in base.des]
    high = m.operator([2.81], n)

    def extension(t):
        r, d, dr, dd = high(t)
        return np.r_[r, d], np.vstack([dr, dd])

    box.high = extension

    def evaluate(x):
        s, J = base.scores(x, geom)
        for i, d in enumerate(base.des):
            _, y, _, g = at[i](x[:-1])
            v = (d.mean - MAG * d.w @ np.log(y / d.coast)) / d.sigma
            s[i - 2] = 1 - (v / BUDGET) ** 2
            J[i - 2, :-1] = 2 * v * MAG / (BUDGET**2 * d.sigma) * (d.w / y) @ g
        h, A = box.extra(x)
        return np.r_[s, h], np.vstack([J, A])

    return evaluate


class Attempt:
    def __init__(self, c, m, s, positive, n=6):
        f = c.f
        self.s, self.m, self.c = s, m, c
        self.ref = f.baselines[s]
        self.train = Training(m, f.panels[s], n)
        self.radial = c.tests["linked"]
        self.r = m.radial(c.X.z)
        self.scores = limits(f, m, n)
        self.gas = m.operator(c.gas.z, n)
        L = np.vstack([m.L, m.V]) if positive else m.L
        self.B = L[1:] if np.all(L[0, 1:] == 0) else L
        self.G = self.B.copy()
        self.G[:, 0] = 0
        self.positive = positive

    def details(self, z):
        t = z[:-1]
        sn, cc, _, beta = self.train(t)
        chi = sn + cc - self.ref.chi
        s = self.scores(z)[0]
        flow = cost(self.m, t, self.c.f.v)
        model = Model(self.c.gas, *observables(self.m, t, self.c.gas.z))
        gaps = {
            q: model.profile(q).cost + LIMIT - self.c.limits[self.s][q] for q in MODES
        }
        vals = self.radial.values(z, self.r, True)[0]
        v = np.r_[1.0, t[1:]]
        return [
            max(vals),
            ratio(self.m, t),
            sn - self.ref.sn,
            cc - self.ref.clocks,
            chi,
            beta[-1] if len(beta) > 1 else 0,
            min(s),
            flow,
            *[gaps[k] for k in MODES],
            min(self.m.L @ v),
            min(self.m.V @ v),
            min(t[1:]),
            z[-1],
            z[0],
        ]

    def fit(self, wide, init=None):
        c, m, ref = self.c, self.m, self.ref
        n = m.n
        scale = np.r_[8.0, np.ones(n), 1.0, np.ones(5) if wide else [], 1.0]
        lo = np.r_[30.0, np.full(n, 1e-5), 1.0, np.full(5, -4.0) if wide else [], 0.0]
        hi = np.r_[
            110.0, np.full(n, 100.0), 60.0, np.full(5, 4.0) if wide else [], 1000.0
        ]
        stop = 6 if wide else 1
        if init is None:
            u = (m.knots[1:-2] + m.knots[2:-1]) / 2
            g = 3 * max(0.01, 0.3 - m.d) * (1 + u) ** 2
            t = np.r_[ref.theta[0], g, 30.0]
        else:
            t = init
        y0 = (
            np.r_[t, np.zeros(5) if wide else [], max(self.radial.values(t, self.r)[0])]
            / scale
        )
        need = []

        @lru_cache(maxsize=1)
        def constraints(key):
            p = np.frombuffer(key, dtype=float) * scale
            x = p[:-stop]
            t = x[:-1]
            w, A = self.radial.values(x, self.r)
            sn, cc, g, _ = self.train(t)
            vals = [
                p[-1] - w,
                self.B[:, 0] + self.G @ t - GUARD,
                [(ref.chi + LIMIT - sn - cc) * 0.1 - GUARD],
            ]
            rows = [
                np.c_[-A, np.zeros((len(w), stop - 1)), np.ones(len(w))],
                np.pad(self.G, ((0, 0), (0, stop + 1))),
                np.r_[-0.1 * g, np.zeros(stop + 1)][None, :],
            ]
            if wide:
                v, J = self.scores(x)
                a, P = velocities(m, p[:-1], c.f.v)
                vals.extend([v - GUARD, a - GUARD, [CUT - p[-6:-1] @ p[-6:-1] - GUARD]])
                rows.extend(
                    [
                        np.pad(J, ((0, 0), (0, stop))),
                        np.pad(P, ((0, 0), (0, 1))),
                        np.r_[np.zeros(len(x)), -2 * p[-6:-1], 0][None, :],
                    ]
                )
                for q in need:
                    val, h = profile_gradient(c.gas, m, self.gas, t, q)
                    vals.append([c.limits[self.s][q] - val - GUARD])
                    rows.append(np.r_[-h, np.zeros(stop + 1)][None, :])
            return np.concatenate(vals), np.vstack(rows) * scale

        track = []
        while True:
            constraints.cache_clear()
            res = minimize(
                lambda y: y[-1],
                y0,
                method="SLSQP",
                jac=lambda y: np.r_[np.zeros(len(y) - 1), 1.0],
                bounds=list(zip(lo / scale, hi / scale, strict=True)),
                constraints={
                    "type": "ineq",
                    "fun": lambda y: constraints(y.tobytes())[0],
                    "jac": lambda y: constraints(y.tobytes())[1],
                },
                options={"maxiter": 350, "ftol": 1e-10},
            )
            p = res.x * scale
            z = p[:-stop]
            w = self.details(z)
            failed = [q for i, q in enumerate(MODES) if w[8 + i] > LIMIT]
            track.append(
                [
                    res.status,
                    res.nit,
                    min(constraints(res.x.tobytes())[0]),
                    "|".join(need),
                    "|".join(failed),
                    *w,
                ]
            )
            add = [q for q in failed if q not in need]
            if not wide or not add:
                return z, track
            need += add
            y0 = res.x


def tasks():
    for cells in (12, 28, 56):
        for d in (0.25, 0.3):
            for s in MAIN:
                yield cells, d, s, "z"
    # Development follow-up of the sole missed combination at size 56.
    for cells, mesh in (
        (56, "log"),
        (112, "z"),
        (112, "log"),
        (224, "z"),
        (224, "log"),
    ):
        yield cells, 0.30, "des_step", mesh


def cross_check(trial, z, wide):
    m, c, s = trial.m, trial.c, trial.s
    panel = c.f.panels[s]
    t = z[:-1]
    sn, cc, _, _ = trial.train(t)
    sn2 = panel.sn.direct(m, t)[0]
    ccf = panel.cc
    e = ccf.W @ (t[0] / m.evaluate(ccf.z, t)[0] - ccf.y)
    flow = sum(
        r[-1] ** 2 for r in masers(SimpleNamespace(model=m, theta=t), c.f.sample)
    )
    slack = trial.scores(z)[0]
    alt = limits(c.f, m, 14)(z)[0]
    y = m.evaluate([2.81], t)
    u = np.r_[y[0], y[1]] * z[-1]
    g = c.f.box.data
    h = u - g.y
    ap = g.pull(u[1] / u[0])
    costs = np.r_[
        (h / np.sqrt(g.c.diagonal())) ** 2 / 9,
        ap**2 / 9,
        h @ np.linalg.solve(g.c, h) / FOREST_CUT,
    ]
    base = c.f.box.base
    if len(alt) != len(base.labels) + 4 or len(base.keys) + 4 + base.n + 6 + 4 != 61:
        raise ValueError(
            ("missing restrictions", len(alt), len(base.labels), len(base.keys), base.n)
        )
    if max(abs(alt[-4:] - (1 - costs))) > 1e-8:
        raise ValueError("forest or geometry count")
    if wide:
        c.f.box.base.confirm(m, z, alt[:-4])
    values = [
        abs(sn - sn2),
        abs(cc - e @ e),
        abs(flow - cost(m, t, c.f.v)),
        max(abs(slack - alt)),
    ]
    if max(values) > 1e-6:
        raise ValueError(("independent evaluation", values))
    return values


def responses(a, m, x, tables):
    t = x[:-1]
    rows = []
    r = {}
    for g in tables:
        central = m.evaluate([g.zeff], t)[0][0]
        values = m.evaluate(g.z, t)[0]
        raw, match, lo, hi, *_ = g.response(values, central)
        obs = central * x[-1]
        r[g.name] = (obs, obs * match)
        rows.append(
            [g.name, g.zeff, obs, obs * match, raw - 1, match - 1, lo - 1, hi - 1]
        )
    for row in rows:
        target = row[0] if row[0] != "LRG2" else "EQ2"
        row.extend(r[target][j] / r["LRG2"][j] for j in range(2))
    return rows


KEY = "id cells dust sample mesh scope "
VALUES = (
    "width R dSN dCC training step margin flow fixed constant flex slope V kinetic A H0"
)


def run(a):
    c = Constrained(Bench(a))
    trace = list(traces(a))
    cases, attempts, params, windows = [], [], [], []
    for cells, d, s, mesh in tasks():
        m = Local(d, cells, mesh)
        trial = Attempt(c, m, s, True)
        init = None
        for wide in (False, True):
            i = len(cases)
            key = [i, cells, d, s, mesh, "joint" if wide else "rates"]
            x, history = trial.fit(wide, init)
            attempts.extend([*key, j, *r] for j, r in enumerate(history))
            v = history[-1][5:]
            verify = cross_check(trial, x, wide)
            if (
                v[4] >= LIMIT
                or min(v[11:14]) <= 0
                or (wide and (v[6] <= 0 or v[7] > CUT))
            ):
                raise ValueError(("constraint failed", key, v))
            params.extend([i, j, format(y, ".17g")] for j, y in enumerate(x))
            windows.extend([*key, *z] for z in responses(a, m, x, trace))
            cases.append((key, m, x, [*v, *verify]))
            init = x
            print(*key, *np.round(v[:7], 7), history[-1][:2], flush=True)
    refs = [("lcdm", c.f.baselines[s].theta) for s in MAIN]
    labels, costs = clusters(a, [*refs, *[(m, x[:-1]) for _, m, x, _ in cases]])
    terms, points = [], []
    for key, m, x, detail in cases:
        i, cells, d, s, mesh, scope = key
        diff = costs[i + len(MAIN)] - costs[MAIN.index(s)]
        if max(abs(diff[:3] - detail[8:11])) > 1.0e-7:
            raise ValueError("cluster check")
        p = int(np.argmax(diff))
        if scope == "joint" and diff[p] > LIMIT:
            raise ValueError(("cluster failure", key, labels[p], diff[p]))
        terms.append([*key, *diff])
        checks = detail[6] > 0 and detail[7] <= CUT and diff[p] <= LIMIT
        # Cost increment, before encoding the new mesh or any search.
        delta = detail[4] + 2 * (m.n - 1)
        points.append([*key, *detail, labels[p], diff[p], int(checks), delta])
    for name, cols, rows in [
        (
            "",
            KEY
            + VALUES
            + " raw_sn raw_clock raw_flow raw_geometry worst max_cluster compatible cost_with_parameters",
            points,
        ),
        (
            "_trials",
            KEY + "trial status iterations slack active failed " + VALUES,
            attempts,
        ),
        ("_coefficients", "id position value", params),
        (
            "_windows",
            KEY + "tracer z central mean raw matched lower upper ratio mean_ratio",
            windows,
        ),
        ("_clusters", KEY + " ".join(labels), terms),
    ]:
        write(a.out / f"radial_local{name}.csv", cols, rows)


if __name__ == "__main__":
    run(options())
