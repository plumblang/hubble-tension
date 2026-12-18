"""Shared geometry and growth after a fair refit of the dust-limit closure."""

from functools import lru_cache
from types import SimpleNamespace

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

from accommodate import GUARD
from growth_intersection import CUTS, IDS, PV, Z, vector
from high_forest import variants
from joint import MAIN, Bench, check, ratio
from matter_limit import GRID, mass, terms, trajectory
from matter_modes import LOCAL, prediction, regular_mode
from menu_refit import AllLimits
from pair_verify import points
from releases import Library, options, write
from reserve import NONE
from shear_degeneracy import Last, Orbit, beta, differential
from tracers import wiggle_cov

SCALE = np.array([8.0, 0.10, 0.05, 1.0, 0.1, 1.0])
BOX = np.array(
    [[40.0, 0.275, -0.25, 0.01, 0.001, 0.0], [110.0, 0.95, 0.0, 100.0, 100.0, 1e4]]
)
DOF = [9, 3, 3, 6, 1, 1]


def guard(v):
    w, b = v[1:3]
    L = terms(w, b, 0)[3]
    return 2 * w * (1 + L + L**2 + L**3) - 4 / 3


def residuals(obs, wiggle, x, law):
    _h, w, b, A, s = x
    t = x[:3]
    d = mass(w, b)
    path = trajectory(w, b, d)
    v = path[np.searchsorted(GRID, Z), 2]
    err = max(abs(regular_mode(w, b) - v))
    if err > 1e-8:
        raise ValueError("collocation")
    G = s * path[:, 2]

    def at(z):
        i = np.searchsorted(GRID, z)
        if not np.array_equal(GRID[i], z):
            raise ValueError("unknown redshift")
        return G[i]

    obj = SimpleNamespace(model=Orbit(), theta=t, amp=[A])
    blocks = []
    for g in obs.values():
        y = vector(obj, g)
        j = g.role == "growth.f_sigma8"
        y[j] = at(g.z[j])
        e = g.W @ (y - g.y)
        blocks.append(e)
    z, y, c = wiggle
    r, D = Orbit.evaluate(z, t)
    u = np.r_[D / r, at(z)] - y[3:]
    blocks.append(np.linalg.solve(np.linalg.cholesky(c[3:, 3:]), u))
    for z, y, width in (PV["desi"], LOCAL[law]):
        blocks.append(np.array([(at(z) - y) / width]))
    return blocks, err, d, path[-1, 0]


def direct(obs, wiggle, x, law):
    blocks, err, d, initial = residuals(obs, wiggle, x, law)
    return np.array([z @ z for z in blocks]), err, d, initial


class Search:
    def __init__(self, a):
        self.bench = Bench(a)
        lib = Library(a.std)
        self.obs = {k: lib.block(v) for k, v in IDS.items()}
        self.wiggle = wiggle_cov(a)
        self.limits = Last(AllLimits(self.bench), next(iter(variants(a))))
        self.limits.use(Orbit())
        self.model = self.limits.pool.at(Orbit())
        self.pair = {
            k[5:]: np.r_[t, A]
            for _, k, _, t, A in points(a.out)
            if k.startswith("both_")
        }
        self.records, self.summary, self.blocks = [], [], []

    def fit(self, law, branch, metric, starts):
        # 61 earlier checks, a sufficient condition for a globally canonical
        # residual, and the six overlapping growth costs at one common amplitude.
        target = ratio(Orbit, self.pair[branch][:3]) if branch in self.pair else None
        cuts = (
            chi2.isf(0.0027 / 6, DOF)
            if law == "wide"
            else np.array(list(CUTS.values()))
        )
        training = metric in MAIN
        minimax = metric == "minimax"
        key = [law, branch, metric]
        if training:
            panel = self.bench.panel(metric, NONE)
            pred = panel.predictor(Orbit())

        def R(raw):
            return ratio(Orbit, (SCALE * raw)[:3])

        def objective(y):
            if minimax:
                return y[-1], np.eye(6)[-1]
            if training:
                r, J = pred((SCALE * y)[:3])
                return r @ r / 10, np.r_[r @ J, np.zeros(3)] * SCALE / 5
            c = 100 if metric == "small" else -100
            return c * R(y), c * differential(R, y)

        @lru_cache(maxsize=1)
        def limits(raw):
            p = np.frombuffer(raw) * SCALE
            base, J = self.limits.scores(p[:4], self.model)
            g = guard(p)
            u = differential(guard, p)
            val, B = prediction(self.obs, self.wiggle, p[:5], law)
            C = np.column_stack([-B / cuts[:, None], np.ones(6)])
            return (
                np.r_[base, g, p[-1] - val / cuts],
                np.vstack([np.pad(J, ((0, 0), (0, 2))), u, C]) * SCALE,
                val / cuts,
            )

        constraints = [
            {
                "type": "ineq",
                "fun": lambda z: limits(z.tobytes())[0] - GUARD,
                "jac": lambda z: limits(z.tobytes())[1],
            }
        ]
        if target is not None:
            constraints.append(
                {
                    "type": "eq",
                    "fun": lambda z: R(z) - target,
                    "jac": lambda z: differential(R, z),
                }
            )
        bounds = BOX.copy()
        if branch == "lcdm":
            bounds[:, 2] = 0.0
        if not minimax:
            bounds[:, -1] = 1.0
        best = None
        for label, start in starts.items():
            raw = np.clip(np.r_[start, 1.0], *bounds) / SCALE
            if minimax:
                raw[-1] = max(limits(raw.tobytes())[2]) + 0.01
            result = minimize(
                objective,
                raw,
                jac=True,
                method="SLSQP",
                constraints=constraints,
                bounds=list(zip(*list(bounds / SCALE), strict=True)),
                options={"ftol": 1.0e-9, "maxiter": 95},
            )
            for phase, y in [("start", raw), ("refit", result.x)]:
                val = objective(y)[0]
                x = (y * SCALE)[:5]
                u, _, cost = limits(y.tobytes())
                peak = max(cost)
                ok = (
                    min(u[:-6]) > GUARD / 2
                    and (minimax or peak < 1 - GUARD / 2)
                    and (target is None or abs(R(y) - target) < 2e-9)
                )
                self.records.append(
                    [
                        *key,
                        label,
                        phase,
                        result.status if phase == "refit" else "",
                        int(ok),
                        val,
                        R(y),
                        *x,
                        min(u[:-7]),
                        u[-7],
                        peak,
                    ]
                )
                value = peak if minimax else val
                if ok and (best is None or value < best[0]):
                    best = (
                        value,
                        label + "_" + phase,
                        x.copy(),
                        u[:-6].copy(),
                        cost.copy(),
                    )
        if best is None:
            raise ValueError((*key, "no feasible point"))
        val, label, x, slack, cost = best
        self.limits.confirm(Orbit(), x[:4], slack[:-1])
        raw, err, d, initial = direct(self.obs, self.wiggle, x, law)
        if np.max(abs(raw / cuts - cost)) > 1e-7 or (
            not minimax and max(raw / cuts) >= 1
        ):
            raise ValueError("cost mismatch")
        growth = list(CUTS)[:-1] + [law if law in ("linear", "quadratic") else "said"]
        binding = "|".join(
            k for k, t in zip(self.limits.labels, slack[:-1], strict=True) if t < 1.0e-4
        )
        near = "|".join(
            k for k, t in zip(growth, cost, strict=True) if t > max(cost) - 1.0e-5
        )
        losses = []
        for s in MAIN:
            p = self.bench.panel(s, NONE)
            fit = p.result(Orbit(), x[:3])
            check(p, fit)
            if s == metric and abs(val * 10 - fit.chi) > 1.0e-6:
                raise ValueError("training mismatch")
            losses.extend([fit.chi, fit.offset])
        Q = ratio(Orbit, x[:3])
        self.summary.append(
            [
                *key,
                label,
                Q,
                *(format(y, ".17g") for y in x),
                d,
                initial,
                err,
                max(cost),
                int(max(cost) < 1),
                near,
                binding,
                *losses,
            ]
        )
        for k, t in zip(self.limits.labels + ["scalar"], slack, strict=True):
            self.blocks.append([*key, k, t])
        for k, t in zip(growth, cost, strict=True):
            self.blocks.append([*key, k, 1 - t])
        print(*key, format(Q, ".8f"), format(max(cost), ".6f"), near, flush=True)
        return x, max(cost)

    def series(self, law, branch):
        starts = {}
        if branch in self.pair:
            t = self.pair[branch]
            starts["source"] = np.r_[t, 0.85]
            target = ratio(Orbit, t[:3])
            for i, w in enumerate([0.30, 0.32, 0.36, 0.45, 0.65]):
                b = beta(w, target)
                if b <= 0:
                    starts[f"seed{i}"] = np.r_[68.5, w, b, 29.5, 0.84]
        elif branch == "lcdm":
            starts = {
                f"w{i}": np.r_[68.5, w, 0.0, 29.5, 0.79]
                for i, w in enumerate([0.28, 0.302, 0.33, 0.4])
            }
        else:
            starts = {k: np.r_[v, 0.85] for k, v in self.pair.items()}
            for i, (w, b, A) in enumerate(
                [
                    (0.29, 0.0, 29.5),
                    (0.32, -0.018, 29.4),
                    (0.4, -0.05, 30.2),
                    (0.65, -0.13, 31.0),
                ]
            ):
                starts[f"seed{i}"] = np.r_[68.5, w, b, A, 0.82]
        x, s = self.fit(law, branch, "minimax", starts)
        if s >= 1:
            return
        seeds = {"interior": x, **starts}
        for objective in MAIN:
            self.fit(law, branch, objective, seeds)
        if branch == "free":
            for objective in ("small", "large"):
                self.fit(law, branch, objective, seeds)

    def output(self, a):
        key = "law branch metric "
        write(
            a.out / "matter_refit.csv",
            key
            + "start R h omega b scale sigma8 dust initial residual maximum inside growth bound common step0 offset step",
            self.summary,
        )
        write(
            a.out / "matter_attempts.csv",
            key
            + "start stage status eligible objective R h omega b scale sigma8 slack sign maximum",
            self.records,
        )
        write(a.out / "matter_gates.csv", key + "block slack", self.blocks)


def run(a):
    study = Search(a)
    for law in LOCAL:
        for branch in ("free", "low", "high", "lcdm"):
            study.series(law, branch)
    study.output(a)


if __name__ == "__main__":
    run(options())
