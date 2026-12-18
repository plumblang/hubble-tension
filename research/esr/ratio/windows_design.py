"""Design radial measurements with a free common scale, including finite redshift windows."""

import csv

import numpy as np
from scipy.optimize import least_squares, linprog

from approximation import approximate
from chain_test import replace
from checks import points
from design import BUDGET, CUBIC, QUINTIC, REF
from joint import Bench, check, starts
from releases import MODELS, options, write

# isort: split
from histories import basis
from monotone import MixedPool


def signal(model, support, point):
    calc = MixedPool(support).at(model)

    def call(t):
        r, i, J, D = calc(t)
        if point:
            return r, J
        width = np.diff(support)
        return np.diff(i) / width, np.diff(D, axis=0) / width[:, None]

    return call


def columns(support, point):
    B, I = basis(support, 1, 5)
    return B if point else np.diff(I, axis=0) / np.diff(support)[:, None]


def worst(X):
    # Positive free scale. Each column of X is divided by the truth.
    n, k = X.shape
    r = linprog(
        np.r_[np.zeros(k), 1.0],
        A_ub=np.c_[np.r_[X, -X], -np.ones(2 * n)],
        b_ub=np.r_[np.ones(n), -np.ones(n)],
        bounds=(None, None),
        method="highs",
        options={
            "primal_feasibility_tolerance": 1.0e-10,
            "dual_feasibility_tolerance": 1.0e-10,
        },
    )
    if (
        not r.success
        or min(r.x[:-1] / r.x[0]) < 0.02
        or max(r.x[:-1] / r.x[0]) > 50
        or r.x[0] <= 0
    ):
        raise ValueError("unattainable projection")
    w = -r.ineqlin.marginals.reshape(2, n).sum(axis=0)
    resid = X @ r.x[:-1] - 1
    if (
        min(w) < -1.0e-12
        or abs(w.sum() - 1) > 1.0e-8
        or abs(max(abs(resid)) - r.fun) > 1.0e-8
    ):
        raise ValueError("mismatch")
    return w, r.fun


def projection(X, w):
    V = np.sqrt(w)
    c = np.linalg.lstsq(V[:, None] * X, V, rcond=None)[0]
    bias = X @ c - 1
    if (
        np.linalg.norm((w * bias) @ X) > 1.0e-9
        or min(c / c[0]) < 0.02
        or max(c / c[0]) > 50
        or c[0] <= 0
    ):
        raise ValueError("least-squares normal conditions")
    return c, np.linalg.norm(V * bias)


def change(measure, truth, w):
    def compute(t):
        y, j = measure(t)
        r = y / truth
        J = j / truth[:, None]
        v = w @ r
        d = w @ (r * r)
        a = v / d
        g = ((1 - 2 * a * r) * w) @ J / d
        if a <= 0:
            raise ValueError("invalid scale")
        v = np.sqrt(w)
        return v * (a * r - 1), v[:, None] * (a * J + np.outer(r, g)), a

    return compute


def required(panel, trained, metric):
    # At the critical effective error, old + forecast cost reaches nine
    # above the rival's own old fit. Every tested rival supplies an upper
    # bound on the admissible error. A suboptimal search is optimistic.
    y = trained.model
    pred = panel.predictor(y)
    lo, hi, _ = y.box()

    def step(t, sigma):
        def func(t):
            r, j = pred(t)
            x, g, _ = metric(t)
            return np.r_[r, x / sigma], np.vstack([j, g / sigma])

        trial = least_squares(
            lambda v: func(v)[0],
            t,
            jac=lambda v: func(v)[1],
            bounds=(lo, hi),
            x_scale="jac",
            max_nfev=1000,
            ftol=1.0e-13,
            xtol=2.0e-12,
            gtol=1.0e-10,
        )
        if not trial.success:
            raise ValueError((y, trial.message))
        return np.linalg.norm(trial.fun) ** 2 - trained.chi, panel.result(y, trial.x)

    best = trained
    repeat = True
    for _ in range(50):
        dy, _, a = metric(best.theta)
        d = best.chi - trained.chi
        if not -1.0e-5 < d < BUDGET:
            raise ValueError((y, d))
        sigma = np.linalg.norm(dy) / np.sqrt(BUDGET - d)
        if sigma < 1.0e-10:
            return 0.0, d, 0.0, a, best
        cost, alt = step(best.theta, sigma)
        if cost > BUDGET + 1.0e-5:
            raise ValueError((y, cost))
        if repeat and cost >= BUDGET - 1.0e-7:
            for start in starts(y):
                val, obj = step(start, sigma)
                if val < cost:
                    cost, alt = val, obj
            repeat = False
        if cost >= BUDGET - 1.0e-7:
            check(panel, best)
            return sigma, d, np.linalg.norm(dy), a, best
        best = alt
    raise ValueError("fixed point")


def evaluate(b):
    rows, bins, proj = [], [], []
    with (b.args.out / "alternation.csv").open() as f:
        nodes = list(csv.DictReader(f))
    for label in ("table", "chain"):
        if label == "chain":
            replace(b)
        tag = ("" if label == "table" else "chain_") + "expanded"
        s = "des_step"
        p = b.panel(s, tag)
        selected = points(b.args.out, s, tag)
        fits = {
            key: p.result(MODELS[key], selected[key].theta)
            for key in [REF, QUINTIC, CUBIC]
        }
        ideal = np.array(
            [
                5 * float(r["u"]) / (7 - 5 * float(r["u"]))
                for r in nodes
                if r["fit"] == label + "_des_step_scaled"
            ]
        )
        witness, _, _ = approximate(fits[REF].theta[1], False)
        near = p.result(
            MODELS[QUINTIC], np.r_[fits[REF].theta[0], witness[1:] / witness[0]]
        )
        charge = near.chi - fits[QUINTIC].chi
        if not 0 < charge < BUDGET:
            raise ValueError("continuous witness")
        for name, support in [
            ("ideal", ideal),
            ("uniform", np.linspace(0.1, 2.5, 13)),
            ("finite", np.array([0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 2.1, 2.5])),
        ]:
            point = name == "ideal"
            signals = {k: signal(f.model, support, point) for k, f in fits.items()}
            curves = {k: fn(fits[k].theta)[0] for k, fn in signals.items()}
            X = columns(support, point) / curves[REF][:, None]
            dual, optimal = worst(X)
            for which, w in [("equal", np.ones(len(X)) / len(X)), ("dual", dual)]:
                c, discrepancy = projection(X, w)
                if which == "dual" and abs(discrepancy - optimal) > 1.0e-8:
                    raise ValueError("minimax gap")
                rival = p.result(
                    MODELS[QUINTIC], np.r_[fits[REF].theta[0], c[1:] / c[0]]
                )
                excess = rival.chi - fits[QUINTIC].chi
                lower = discrepancy / np.sqrt(BUDGET)
                universal = np.linalg.norm(np.sqrt(w) * (X @ witness - 1)) / np.sqrt(
                    BUDGET - charge
                )
                via, upper = "continuous", universal
                if excess < BUDGET and discrepancy / np.sqrt(BUDGET - excess) < upper:
                    via, upper = "projection", discrepancy / np.sqrt(BUDGET - excess)
                proj.append(
                    [
                        label,
                        name,
                        which,
                        optimal,
                        discrepancy,
                        lower,
                        upper,
                        via,
                        excess,
                        *c,
                    ]
                )
                for j, mass in enumerate(w):
                    bins.append(
                        [
                            label,
                            name,
                            which,
                            j,
                            support[j],
                            support[j if point else j + 1],
                            mass,
                            *[v[j] for v in curves.values()],
                        ]
                    )
                for truth, rival in [
                    (REF, QUINTIC),
                    (QUINTIC, REF),
                    (REF, CUBIC),
                    (CUBIC, REF),
                ]:
                    f = fits[rival]
                    fn = change(signals[rival], curves[truth], w)
                    fixed = np.linalg.norm(fn(f.theta)[0]) / np.sqrt(BUDGET)
                    limit, cost, res, amp, trial = required(p, f, fn)
                    if (
                        truth == REF
                        and rival == QUINTIC
                        and not lower - 1e-8 <= limit <= upper + 1e-8
                    ):
                        raise ValueError(("outside projection", lower, limit, upper))
                    rows.append(
                        [
                            label,
                            name,
                            which,
                            truth,
                            rival,
                            len(X),
                            np.count_nonzero(w > 1.0e-10),
                            fixed,
                            limit,
                            limit * np.sqrt(len(X)) if which == "equal" else "",
                            cost,
                            res,
                            amp,
                            trial.offset,
                            *[format(t, ".17g") for t in trial.theta],
                            *([""] * (6 - len(trial.theta))),
                        ]
                    )
                    print(label, name, which, truth, rival, limit, flush=True)
    write(
        b.args.out / "window_design.csv",
        "source design weights truth rival n used frozen effective per_bin old_cost rms scale step h a b c d e",
        rows,
    )
    write(
        b.args.out / "window_weights.csv",
        "source design weights index z_start z_end weight lcdm quintic cubic",
        bins,
    )
    write(
        b.args.out / "window_projection.csv",
        "source design weights minimax rms lower upper via projection_cost b0 b1 b2 b3 b4 b5",
        proj,
    )


if __name__ == "__main__":
    evaluate(Bench(options()))
