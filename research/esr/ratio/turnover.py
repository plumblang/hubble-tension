"""Screen the entire menu. Refit the summed-score exceptions under continuous slope bounds."""

import csv
from itertools import product

import numpy as np
from scipy.optimize import minimize

from contest import TOL
from geometry import score
from joint import MAIN, MODELS, Bench, check, load_results, ratio
from releases import options, write
from reserve import DROP, omitted

# isort: split
from physics import rates
from shape import derivative_matrix


def restrict(m, pan, orig, upper):
    lo, hi, scale = m.box()
    get = pan.predictor(m)
    # Subdivide each Bernstein polynomial into 32 equal cells. In each
    # cell require all coefficients of D and, optionally, 2B-D nonnegative.
    n = m.n
    from physics import partition

    cell = np.vstack(partition(n, 32))
    d = cell @ derivative_matrix(m.p, n)
    A = np.vstack([d, 2 * cell - d]) if upper else d
    q = m.coefficients(np.zeros(len(lo)))
    C = A @ q
    B = np.column_stack([np.zeros(len(A)), A[:, m.support]]) * scale
    # Delete constant inequalities only when they already have slack.
    live = np.any(B != 0, axis=1)
    if (C[~live] < 1e-7).any():
        raise ValueError("shape impossible")
    C = C[live]
    B = B[live]

    def goal(v):
        y, j = get(v * scale)
        return (y @ y - orig.chi) / 10, (y @ j) * scale / 5

    def cons(v):
        return B @ v + C - 1e-7

    box = list(zip(lo / scale, hi / scale, strict=True))
    starts = [scale, orig.theta, np.r_[70.0, np.ones(len(scale) - 1)]]
    sols = []
    for seed in starts:
        t = seed / scale
        for tol in (1e-10, 1e-9, 1e-8):
            sol = minimize(
                goal,
                t,
                jac=True,
                method="SLSQP",
                bounds=box,
                constraints=[{"type": "ineq", "fun": cons, "jac": lambda v: B}],
                options={"maxiter": 800, "ftol": tol},
            )
            t = sol.x
            if sol.success and cons(t).min() > -9.0e-8:
                break
        if sol.success and cons(t).min() > -9.0e-8:
            sols.append(pan.result(m, t * scale))
    if not sols:
        raise ValueError((m.label, sol.message, cons(t).min()))
    r = min(sols, key=lambda v: v.chi)
    if r.chi < orig.chi - 1e-5:
        raise ValueError("improved unrestricted")
    check(pan, r)
    return r, min(A @ m.coefficients(r.theta)), len(sols)


def scan(r, z):
    rho, kin = rates(r.model, r.theta, z).T
    s = 1.5 * kin / rho
    if not np.isfinite(s).all() or min(rho) <= 0:
        raise ValueError("power branch")

    def first(flag):
        return z[np.argmax(flag)] if flag.any() else ""

    return [
        min(s),
        z[s.argmin()],
        max(s),
        z[s.argmax()],
        min(rho),
        min(kin),
        first(s < -TOL),
        first(s > 2 + TOL),
        first(kin < 0.30 - TOL),
    ]


def run(b):
    out = b.args.out
    with (out / "reserved_wins.csv").open() as f:
        keys = [r["model"] for r in csv.DictReader(f) if r["joint_both"] == "1"]
    if set(keys) != {"b2_10_79", "b2_12_8b", "b5_10_123456789a"}:
        raise ValueError("review exceptions")
    rows, repairs = [], []
    z = np.linspace(0.0, 2.5, 1001)
    for sample, tag in product(MAIN, (DROP, "expanded")):
        p = b.panel(sample, tag)
        fits = load_results(out, sample, tag, p)
        ref = fits["lcdm"]

        def losses(r):
            return np.array(
                [
                    score(g, *r.model.evaluate(g.z, r.theta), r.amp[0])[1]
                    for g in omitted(b)
                ]
            )

        base = losses(ref)
        for key, r in fits.items():
            info = scan(r, z)
            rows.append(
                [
                    sample,
                    tag,
                    key,
                    r.chi - ref.chi,
                    r.score - ref.score,
                    ratio(r.model, r.theta),
                    *info,
                ]
            )
            if key not in keys:
                continue
            print(sample, tag, key, "raw", r.chi - ref.chi, info[0], flush=True)
            for mode in ("unrestricted", "rising", "bounded"):
                u, slack, n = (
                    (r, "", "")
                    if mode == "unrestricted"
                    else restrict(MODELS[key], p, r, mode == "bounded")
                )
                cost = losses(u)
                detail = scan(u, np.linspace(0.0, 2.5, 10001))
                repairs.append(
                    [
                        sample,
                        tag,
                        key,
                        mode,
                        u.chi - ref.chi,
                        u.chi - r.chi,
                        ratio(u.model, u.theta),
                        *cost,
                        cost.sum() - base.sum(),
                        u.offset,
                        u.amp[0],
                        slack,
                        n,
                        *detail,
                        *[format(t, ".17g") for t in u.theta],
                        *([""] * (11 - len(u.theta))),
                    ]
                )
    fields = "min_s at_min max_s at_max min_density_cap min_kinetic_cap first_drop first_fast first_negative_030"
    write(
        out / "slopes.csv", "sample training model delta_chi2 delta_Q R " + fields, rows
    )
    write(
        out / "restricted.csv",
        "sample training model rule delta_chi2 cost R pair forest mask joint_delta step amplitude slack starts "
        + fields
        + " h "
        + " ".join(f"p{i}" for i in range(1, 11)),
        repairs,
    )


if __name__ == "__main__":
    run(Bench(options()))
