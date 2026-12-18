"""Reopen the expansion and nuisance parameters after comparing two degenerate points."""

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from geometry import score
from high_forest import variants
from joint import MAIN, Bench, check, ratio
from menu_refit import AllLimits
from pair_verify import points
from releases import options, write
from reserve import NONE
from shear_degeneracy import Last, Orbit, beta, differential

SCALE = np.array([10.0, 1.0, 1.0, 10.0])
BOUNDS = [(4, 11), (0.01, 0.95), (-0.25, 0.25), (0.001, 1.0e4)]


# Equivalent sums of disjoint row contributions inside a single covariance.
# All winners are also checked with the actual assembled data block.
COMPOSE = {
    "narrow_mask": {"narrow": 1, "des_mask": 1},
    "narrow_full": {"expanded": 1, "des_mask": -1},
    "official_full": {"official": 1, "expanded": 1, "des_mask": -1, "narrow": -1},
}


def profile(limits, model, panel, geom, name, seeds, target, guarded, drop=()):
    use = np.flatnonzero(~np.isin(limits.labels, drop)) if drop else slice(None)
    costs = COMPOSE.get(name, {name: 1})
    indices = [limits.base.keys.index(t) for t in costs]
    budget = limits.base.budget[indices] * np.array(list(costs.values()))
    pred = panel.predictor(Orbit())

    def R(v):
        return ratio(Orbit, (v * SCALE)[:-1])

    state = None

    def value(x):
        nonlocal state
        if state is None or not np.array_equal(x, state[0]):
            z = x * SCALE
            q, D = limits.scores(z, model)
            r, J = pred(z[:-1])
            obj = r @ r + budget @ (1 - q[indices])
            g = np.r_[2 * r @ J, 0.0] - budget @ D[indices]
            state = (x.copy(), obj, g * SCALE, q, D * SCALE)
        return state

    constraints = [
        {
            "type": "ineq",
            "fun": lambda x: value(x)[3][use] - GUARD,
            "jac": lambda x: value(x)[4][use],
        }
    ]
    if not guarded:
        constraints = []
    if target is not None:
        constraints.append(
            {
                "type": "eq",
                "fun": lambda x: R(x) - target,
                "jac": lambda x: differential(R, x),
            }
        )
    best = None
    log = []
    for seed, start in seeds.items():
        fit = minimize(
            lambda x: (value(x)[1] / 10, value(x)[2] / 10),
            start / SCALE,
            jac=True,
            bounds=BOUNDS,
            constraints=constraints,
            method="SLSQP",
            options={"ftol": 2.0e-10, "maxiter": 140},
        )
        for phase, x in (("point", start / SCALE), ("refit", fit.x)):
            _, loss, _, slack, _ = value(x)
            r = R(x)
            ok = (not guarded or min(slack[use]) > GUARD / 2) and (
                target is None or abs(r - target) < 2.0e-10
            )
            log.append(
                [
                    seed,
                    phase,
                    fit.status if phase == "refit" else "",
                    r,
                    loss,
                    min(slack),
                    int(ok),
                ]
            )
            if ok and (best is None or loss < best[0]):
                best = (loss, seed + "_" + phase, r, x * SCALE, slack)
    if best is None:
        raise ValueError("lost endpoint")
    loss, seed, r, x, slack = best
    if min(slack) > 0:
        limits.confirm(Orbit(), x, slack)
    f = panel.result(Orbit(), x[:-1])
    check(panel, f)
    q = score(geom, *Orbit.evaluate(geom.z, x[:-1]), x[-1])[1]
    if abs(loss - f.chi - q) > 1.0e-6:
        raise ValueError("objective")
    active = "|".join(
        label for label, w in zip(limits.labels, slack, strict=True) if w < 1.0e-4
    )
    return [loss, r, *x, f.sn, f.clocks, q, f.offset, seed, active], log


def run(a, drop_only=False):
    b = Bench(a)
    limits = Last(AllLimits(b), next(iter(variants(a))))
    limits.use(Orbit())
    model = limits.pool.at(Orbit())
    cases = {s: np.r_[x, A] for _, s, _, x, A in points(a.out)}
    targets = {
        "free": None,
        **{s: ratio(Orbit, cases["both_" + s][:-1]) for s in ("low", "high")},
    }
    rows, attempts = [], []
    for s in MAIN:
        p = b.panel(s, NONE)
        for field in (
            "official",
            "narrow",
            "narrow_split",
            "narrow_mask",
            "narrow_full",
            "official_full",
            "expanded",
            "chain",
            "dr1_fs_bao",
            "sdss",
        ):
            if drop_only and field not in (
                "official",
                "expanded",
                "dr1_fs_bao",
                "sdss",
            ):
                continue
            if drop_only:
                choices = [
                    ("omit_combined", True, ("combined",)),
                    ("omit_shapes", True, ("combined", "smooth")),
                ]
            else:
                choices = [("all", True, ()), ("none", False, ())]
            for status, guarded, drop in choices:
                results = {}
                for mode, val in targets.items():
                    seeds = cases.copy()
                    for w in (0.055, 0.15, 0.47, 0.75):
                        c = beta(w, 0.636 if val is None else val)
                        seeds[f"fraction_{w}"] = np.array([68.4, w, c, 29.55])
                    group = (
                        b.blocks[field]
                        if field in COMPOSE
                        else limits.base.g.obs[field]
                    )
                    result, log = profile(
                        limits, model, p, group, field, seeds, val, guarded, drop
                    )
                    results[mode] = result
                    attempts.extend([[s, field, status, mode, *r] for r in log])
                baseline = results["free"][0]
                for mode, r in results.items():
                    if r[0] < baseline - 1.0e-5:
                        raise ValueError("unrestricted fit worse")
                    rows.append([s, field, status, mode, r[0] - baseline, *r])
                print(
                    s,
                    field,
                    status,
                    [round(float(t[0] - baseline), 5) for t in results.values()],
                    flush=True,
                )
    write(
        a.out / ("projective_drop.csv" if drop_only else "projective_refit.csv"),
        "sample data guards target excess chi R h omega b scale sn clocks geometry step start limiting",
        rows,
    )
    write(
        a.out
        / ("projective_drop_trials.csv" if drop_only else "projective_trials.csv"),
        "sample data guards target start stage status R chi min_slack feasible",
        attempts,
    )


if __name__ == "__main__":
    run(options())
