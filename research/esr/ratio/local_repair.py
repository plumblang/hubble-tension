"""Refit the shape, velocity residuals and ruler for every disk conflict."""

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from cluster_fit import table
from high_fit import Extension
from high_forest import variants
from joint import Bench, MixedPool, check, ratio
from local_disks import hosts
from local_light import subjects
from menu_refit import AllLimits
from releases import MODELS, options, write
from reserve import NONE

# isort: split
from disk_refit import CUT, cost
from external import masers
from observations import C


def additional(m, x, v):
    lo, hi, vel, sigma = v.T
    sd = np.hypot(250, sigma)
    t, res = x[:-6], x[-5:]
    z = (vel + sd * res) / C
    r, y, _, dy = MixedPool(z).at(m)(t)
    scale = C / (t[0] * (1 + z))
    da = scale * y
    jac = np.zeros((5, len(x)))
    jac[:, :-6] = scale[:, None] * dy
    jac[:, 0] -= da / t[0]
    jac[:, -5:] = np.diag(sd / C * scale * (r - y / (1 + z)))
    return np.r_[da - lo, hi - da, CUT - res @ res], np.vstack(
        [jac, -jac, np.r_[np.zeros(len(t) + 1), -2 * res]]
    )


def attempt(panel, box, sample, m, t, A, scale_h):
    v = np.array([p for _, p in sample])
    box.use(m)
    fn = box.pool.at(m)
    fit = panel.predictor(m)
    scale = np.r_[8, np.maximum(0.1, t[1:] * 0.25), 1, np.ones(5)]
    lo, hi, _ = m.box()
    low = np.r_[lo, 1.0e-5, -4 * np.ones(5)]
    high = np.r_[hi, 1.0e5, 4 * np.ones(5)]
    bounds = list(zip(low / scale, high / scale, strict=True))

    def objective(y):
        w, J = fit((y * scale)[:-6])
        return w @ w / 10, np.r_[w @ J, np.zeros(6)] * scale / 5

    def constraint(y):
        x = y * scale
        l, J = box.scores(x[:-5], fn)
        a, L = additional(m, x, v)
        return np.r_[l, a] - GUARD, np.vstack([np.pad(J, ((0, 0), (0, 5))), L]) * scale

    best = None
    for tag, u in [("scale", np.r_[scale_h, t[1:]]), ("joint", t)]:
        q = panel.result(m, u)
        eps = np.array([r[-1] for r in masers(q, sample)])
        seed = np.r_[u, A, np.clip(eps, -4, 4)] / scale
        sol = minimize(
            objective,
            seed,
            jac=True,
            bounds=bounds,
            method="SLSQP",
            constraints={
                "type": "ineq",
                "fun": lambda y: constraint(y)[0],
                "jac": lambda y: constraint(y)[1],
            },
            options={"maxiter": 220, "ftol": 1.0e-10},
        )
        for flag, y in [(tag, seed), (tag + "_refit", sol.x)]:
            x = np.clip(y * scale, low, high)
            g = box.scores(x[:-5], fn)[0]
            if min(g) < 0.5 * GUARD:
                continue
            flow = cost(m, x[:-6], v)
            if flow > CUT:
                continue
            f = panel.result(m, x[:-6])
            if best is not None and f.chi >= best[0].chi:
                continue
            box.confirm(m, x[:-5], g)
            check(panel, f)
            if abs(flow - sum(r[-1] ** 2 for r in masers(f, sample))) > 1.0e-6:
                raise ValueError("disk inversion")
            best = (f, x[-6], flow, flag, g)
    if best is None:
        raise ValueError("lost scale witness")
    return best


def run(b):
    a = b.args
    sample = hosts(a)
    box = Extension(AllLimits(b), next(variants(a)))
    prior = {
        (r["sample"], r["model"]): r
        for r in table(a.out / "local_disks.csv")
        if r["fit"] == "scale"
    }
    rows = []
    for law, s, k, t, A in subjects(a):
        if (s, k) not in prior or law != "continued":
            continue
        m = MODELS[k]
        p = b.panel(s, NONE)
        q = p.result(m, t)
        raw = prior[s, k]
        f, ruler, flow, flag, g = attempt(p, box, sample, m, t, A, float(raw["h"]))
        tight = "|".join(box.labels[j] for j in np.flatnonzero(g < 2 * GUARD))
        print(s, k, flag, round(f.chi - q.chi, 4), flush=True)
        rows.append(
            [
                s,
                k,
                flag,
                raw["cost"],
                f.chi - q.chi,
                flow,
                ratio(m, f.theta),
                f.offset,
                min(g),
                tight,
                format(ruler, ".17g"),
                *[format(u, ".17g") for u in f.theta],
                *([""] * (13 - len(t))),
            ]
        )
    if len(rows) != len(prior):
        raise ValueError("missing profile")
    write(
        a.out / "local_repair.csv",
        "sample model start scale_cost cost flow R shift margin tight amplitude h "
        + " ".join("p" + str(i) for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
