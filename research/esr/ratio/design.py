"""Retrospective design. Each rival can refit inside its original parameter box."""

from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.optimize import least_squares, minimize

from joint import MAIN, Bench, check, load_results, starts
from releases import TARGET, options, write

# isort: split
from forecasts import Forecast

BUDGET = 9.0
REF = "lcdm"
CUBIC = "p1_148"
QUINTIC = "b4_05_12345"
GAP = 1e-8


@dataclass
class Critical:
    sigma: float
    prediction: float
    other: object


class Rival:
    def __init__(self, panel, r):
        self.p = panel
        self.r = r
        self.eval = panel.predictor(r.model)
        self.lo, self.hi, _ = r.model.box()
        self.scale = 1 / np.maximum(0.01, np.linalg.norm(self.eval(r.theta)[1], axis=0))

    def match(self, measure, x, t):
        scale = self.scale
        norm = max(np.linalg.norm(measure(t)[1] * scale), 0.00001)

        def loss(u):
            residual, j = self.eval(u * scale)
            return 0.5 * (residual @ residual - self.r.chi), scale * (residual @ j)

        rule = {
            "type": "eq",
            "fun": lambda u: (measure(u * scale)[0] - x) / norm,
            "jac": lambda u: measure(u * scale)[1] * scale / norm,
        }
        result = minimize(
            loss,
            t / scale,
            method="SLSQP",
            jac=True,
            bounds=list(zip(self.lo / scale, self.hi / scale, strict=True)),
            constraints=[rule],
            options={"maxiter": 350, "ftol": 1e-10},
        )
        w = self.p.result(self.r.model, np.clip(result.x * scale, self.lo, self.hi))
        y = measure(w.theta)[0]
        if w.ok and abs(y - x) < 2e-9 * max(abs(x), 1) and w.chi - self.r.chi <= BUDGET:
            return Critical(0.0, y, w)
        return None

    def penalized(self, measure, x, t, sigma):
        def evaluate(v):
            y, j = measure(v)
            a, J = self.eval(v)
            return np.r_[a, (y - x) / sigma], np.vstack([J, j / sigma])

        sol = least_squares(
            lambda v: evaluate(v)[0],
            t,
            jac=lambda v: evaluate(v)[1],
            bounds=(self.lo, self.hi),
            x_scale="jac",
            max_nfev=500,
            ftol=1e-13,
            xtol=1e-12,
            gtol=1e-10,
        )
        if not sol.success:
            raise ValueError(("forecast", sol.message))
        w = self.p.result(self.r.model, sol.x)
        y = measure(sol.x)[0]
        return w, w.chi - self.r.chi + ((y - x) / sigma) ** 2

    def threshold(self, measure, x, repeat=False):
        # Descend in sigma. Any witness with old cost D<budget gives an upper
        # bound |prediction-x|/sqrt(budget-D) on the critical future error.
        w = self.r
        for i in range(42):
            y = measure(w.theta)[0]
            excess = w.chi - self.r.chi
            if excess >= BUDGET + 1e-6 or excess < -0.00001:
                raise ValueError(("invalid design witness", excess))
            gap = abs(y - x)
            if i in [1, 5, 12] or gap < GAP * max(abs(x), 1.0):
                match = self.match(measure, x, w.theta)
                if match:
                    return match
            sigma = gap / np.sqrt(max(1e-15, BUDGET - excess))
            if sigma <= 0:
                raise ValueError("missing exact witness")
            better, total = self.penalized(measure, x, w.theta, sigma)
            if total > BUDGET + 1e-6:
                raise ValueError(("not descending", total))
            if total > BUDGET - 1e-7 and repeat:
                for seed in starts(self.r.model):
                    other, test = self.penalized(measure, x, seed, sigma)
                    if test < total:
                        better, total = other, test
                repeat = False
            if total > BUDGET - 1e-7:
                return Critical(sigma, y, w)
            w = better
        raise ValueError(("no convergence", x, y, sigma))


def tests():
    # A bounded, explicit grid. No claim of optimality off this list.
    z = (0.05, 0.1, 0.25, 0.4, 0.55, 0.7, 0.9, 1.1, 1.3, 1.5, 1.8, 2.0, 2.33, 2.5)
    for a, b in combinations(z, 2):
        if b - a > 0.149:
            yield Forecast("H_ratio", a, b)
    for x in [0.1, 0.7, 1.5, 2.0, 2.33]:
        yield Forecast("drift_cm_s_decade", x)
        yield Forecast("H", x)
    for a, b in [(0.55, 0.7), (1.4, 1.6), (1.8, 2.2)]:
        yield Forecast("age_Gyr", a, b)
    for a, b in [(0.05, 0.4), (0.7, 1.5)]:
        yield Forecast("DL_ratio", a, b)


def run(b):
    rows = []
    grid = {}
    detail = []
    targets = [(REF, CUBIC), (CUBIC, REF), (REF, QUINTIC), (QUINTIC, REF)]
    for sample in MAIN:
        p = b.panel(sample, "expanded")
        fits = load_results(b.args.out, sample, "expanded", p)
        rivals = {k: Rival(p, fits[k]) for k in [REF, CUBIC, QUINTIC]}
        for obs in tests():
            main = obs.kind == "H_ratio" and (obs.z, obs.end) == TARGET
            for truth, key in targets:
                model = fits[truth]
                x = obs.operator(model.model)(model.theta)[0]
                r = fits[key]
                fn = obs.operator(r.model)
                y = fn(r.theta)[0]
                c = rivals[key].threshold(fn, x, repeat=main)
                w = c.other
                check(p, w)
                d = w.chi - r.chi
                prefix = [sample, truth, key, obs.kind, obs.z, obs.end]
                rows.append(
                    [
                        *prefix,
                        x,
                        y,
                        abs(x - y) / 3,
                        c.sigma,
                        c.sigma / abs(x),
                        c.prediction,
                        d,
                        w.offset,
                        *[format(v, ".17g") for v in w.theta],
                        *([""] * (6 - len(w.theta))),
                    ]
                )
                if obs.kind == "H_ratio":
                    grid.setdefault((obs.z, obs.end), []).append(c.sigma / abs(x))
                if main:
                    print(
                        sample,
                        truth,
                        key,
                        "critical",
                        c.sigma,
                        "training",
                        d,
                        flush=True,
                    )
                    for s in [
                        0.0228,
                        0.01,
                        0.006,
                        0.005,
                        0.004,
                        0.003,
                        0.002,
                        0.001,
                        0.0005,
                        0.0001,
                    ]:
                        other, total = min(
                            [
                                rivals[key].penalized(fn, x, t, s)
                                for t in [r.theta, w.theta, *starts(r.model)]
                            ],
                            key=lambda v: v[1],
                        )
                        check(p, other)
                        detail.append(
                            [
                                *prefix[:3],
                                x,
                                y,
                                s,
                                fn(other.theta)[0],
                                other.chi - r.chi,
                                total,
                                other.offset,
                                total + r.chi - model.chi,
                            ]
                        )
    scan = []
    for (a, h), scores in grid.items():
        u = np.array(scores).reshape(len(MAIN), len(targets))
        scan.append(
            [
                a,
                h,
                u[:, ::2].min(),
                u[:, 1::2].min(),
                u[:, :2].min(),
                u[:, 2:].min(),
                u.min(),
            ]
        )
    write(
        b.args.out / "precision.csv",
        "sample truth tested kind z end actual rival frozen_sigma refit_sigma fractional revised training_excess step h p1 p2 p3 p4 p5",
        rows,
    )
    write(
        b.args.out / "precision_grid.csv",
        "z end from_lcdm to_lcdm cubic_both quintic_both both",
        scan,
    )
    write(
        b.args.out / "future.csv",
        "sample truth tested actual rival sigma revised training_excess joint_excess step total_gap",
        detail,
    )


if __name__ == "__main__":
    run(Bench(options()))
