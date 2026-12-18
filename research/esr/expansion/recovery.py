"""Can the same fitted family repair a bad radial forecast under both reductions?"""

import numpy as np
from scipy.optimize import brentq, minimize

from dr16 import extractions, Z
from histories import basis, Evaluator
from monotone import Form, atoms
from observations import options, write
from radial import endpoints, evaluate
from search import Study
from transfer import fitted


def interval(blocks, budget):
    limits = np.array([endpoints(y, c, budget) for y, c in blocks])
    bounds = np.array([limits[:, 0].max(), limits[:, 1].min()])
    if not 0 < bounds[0] < bounds[1]:
        raise ValueError("no positive common interval")
    return bounds


def ratio(model, theta):
    r = model.evaluate(Z, theta)[0]
    return r[1] / r[0]


def linear(model, bounds):
    if isinstance(model, Form):
        powers = bounds**model.root
        a = atoms(Z)[:, model.support]
        matrix = a[0] - powers[:, None] * a[1]
        const = 1 - powers
    else:
        a = basis(Z, model.p, model.n)[0]
        full = a[1] - bounds[:, None] * a[0]
        matrix = full[:, model.support]
        const = full.sum(axis=1) - matrix.sum(axis=1)
    return np.array([1, -1]) * const, np.array([[1], [-1]]) * np.column_stack(
        [np.zeros(2), matrix]
    )


def starts(r, strict, original):
    m, t = r.model, r.theta
    lo, hi, start = m.box()
    if isinstance(m, Form) or m.n:
        # For both bases the denominator is positive. The cross-multiplied
        # signs are affine, so an extremising box corner is sufficient.
        b, a = linear(m, original)
        i = int(np.argmin(a @ t + b))
        corner = np.where(a[i] > 0, hi, lo)
        corner[0] = t[0]
        margin = a[i] @ corner + b[i]
        if margin < -1e-8:
            return [], None, margin
        b, a = linear(m, strict)
        u, v = (a[i] @ x + b[i] for x in (t, corner))
        if not (u < 0 < v):
            raise ValueError(("ill conditioned edge", m, u, v))
        point = t + (-u / (v - u)) * (corner - t)
        return [t, point], lambda x: (a @ x + b, a), margin
    if m.name in ("constant", "selfpower"):
        return [], None, ""
    evaluate_at = Evaluator(Z).at(m)

    def rule(x):
        inv, _, jac, _ = evaluate_at(x)
        q = inv[1] / inv[0]
        grad = (jac[1] - q * jac[0]) / inv[0]
        return np.array([1, -1]) * (q - strict), np.stack([grad, -grad])

    if m.name == "fluid":
        start[2] = 3
    if m.name == "indexpower":
        start[1] = 0.6
    if not strict[0] <= ratio(m, start) <= strict[1]:
        raise ValueError(("missing control start", m))
    k = np.argmin(rule(t)[0])
    step = brentq(lambda v: rule(t + v * (start - t))[0][k], 0, 1)
    return [t, t + step * (start - t)], rule, ""


def recover(p, r, strict, original):
    guesses, rule, margin = starts(r, strict, original)
    if not guesses:
        return ("outside_box" if margin != "" else "fixed_shape"), None, margin
    fit = p.predictor(r.model)
    lo, hi, _ = r.model.box()
    scale = 1 / np.maximum(np.linalg.norm(fit(r.theta)[1], axis=0), 0.2)

    def obj(x):
        d, j = fit(x * scale)
        return ((d @ d - r.chi) / 10, (d @ j) * scale / 5)

    limits = list(zip(lo / scale, hi / scale, strict=True))
    constraints = dict(
        type="ineq",
        fun=lambda x: rule(x * scale)[0],
        jac=lambda x: rule(x * scale)[1] * scale,
    )
    best = p.result(r.model, np.clip(guesses[-1], lo, hi))
    status = "feasible"
    for pos in guesses:
        sol = minimize(
            obj,
            pos / scale,
            jac=True,
            bounds=limits,
            constraints=constraints,
            method="SLSQP",
            options={"maxiter": 350, "ftol": 1e-9},
        )
        # Unscaling an active bound can round one ulp outside the stated range.
        q = p.result(r.model, np.clip(sol.x * scale, lo, hi))
        if (
            q.ok
            and q.chi <= best.chi + 1e-8
            and original[0] <= ratio(q.model, q.theta) <= original[1]
        ):
            best = q
            status = "refit" if sol.success else "feasible"
    return status, best, margin


def run(study):
    out = study.args.out
    blocks = [b.radial() for b in extractions(study.lib, study.args.cache)]
    original = interval(blocks, 9)
    strict = interval(blocks, 9 - 1e-5)
    print("ratio intersection", original, flush=True)
    rows = []
    for name in ("des_late", "des_late_step"):
        panel, fits = fitted(study, name)
        for i, (key, r) in enumerate(fits.items()):
            v = ratio(r.model, r.theta)
            if original[0] <= v <= original[1]:
                status, q, margin = "inside", r, ""
            else:
                status, q, margin = recover(panel, r, strict, original)
            row = [name, key, v, status, margin]
            if q is not None:
                lo, hi, _ = q.model.box()
                if not np.all((lo <= q.theta) & (q.theta <= hi)):
                    raise ValueError((key, "out of box"))
                val = ratio(q.model, q.theta)
                tests = [evaluate(y, c, val) ** 2 for y, c in blocks]
                if max(tests) > 9 or not q.ok:
                    raise ValueError((status, key, tests))
                direct = panel.sn.direct(q.model, q.theta)[0] - q.sn
                if abs(direct) > 1e-5:
                    raise ValueError(("full likelihood", key, direct))
                row.extend(
                    [
                        val,
                        *tests,
                        q.chi - r.chi,
                        direct,
                        q.offset,
                        *[format(z, ".17g") for z in q.theta],
                    ]
                )
            rows.append(row + [""] * (24 - len(row)))
            if i % 400 == 399:
                print(name, i + 1, flush=True)
    write(
        out / "eboss_recovery.csv",
        "training model original_ratio status corner_margin new_ratio plus_chi2 bao_chi2 training_cost direct_error step h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Study(options()))
