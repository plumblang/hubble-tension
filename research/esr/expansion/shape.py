"""Constrained positive refits and attainable elapsed-time ranges."""

import numpy as np
from scipy.optimize import minimize
from scipy.integrate import quad

from histories import Model, PIVOTS, coordinate, menu, basis, T, W
from observations import K, options, write
from search import Study, PANELS
from validation import results


def derivative_matrix(p, n):
    # D = (1+p) q - (1/T - p*u) dq/du. Bernstein coefficients of D
    # at the same degree. Nonnegative coefficients suffice for dH/dz >= 0.
    _, length = coordinate(0, p)
    ident = np.eye(n + 1)
    diff = np.diff(ident, axis=0)
    matrix = (1 + p) * ident
    for j in range(n + 1):
        if j < n:
            matrix[j] -= (n - j) * diff[j] / length
        if j:
            matrix[j] -= j * (1 / length - p) * diff[j - 1]
    return matrix


def shape_fit(panel, initial, monotone):
    model = initial.model
    if len(model.support) != model.n:
        raise ValueError("requires dense basis")
    lo, hi, start = model.box()
    scale = start.copy()
    matrix = derivative_matrix(model.p, model.n)
    const = np.r_[1.0, np.zeros(model.n)]
    deriv = matrix * scale
    deriv[:, 0] = 0
    rules = []
    if monotone:
        rules = [
            {
                "type": "ineq",
                "fun": lambda u: matrix @ const + deriv @ u - 1e-6,
                "jac": lambda u: deriv,
            }
        ]
    bounds = list(zip(lo / scale, hi / scale, strict=True))
    both = panel.predictor(model)

    def obj(u):
        y, J = both(u * scale)
        return (y @ y - initial.chi) / 100, (y @ J) * scale / 50

    def run(fun, x, cons):
        return minimize(
            fun,
            x,
            jac=True,
            method="SLSQP",
            bounds=bounds,
            constraints=cons,
            options={"maxiter": 1200, "ftol": 1e-10},
        )

    if monotone:
        solutions = [run(obj, t / scale, rules) for t in [initial.theta, start]]
        valid = [s for s in solutions if s.success]
        if not valid:
            raise ValueError((model, solutions[0].message))
        sol = min(valid, key=lambda s: s.fun)
        best = panel.result(model, scale * sol.x)
        if best.chi < initial.chi - 1e-4:
            raise ValueError("improved on unbounded fit")
    else:
        best = initial
    z = 1.8 + 0.4 * T
    coeff = (K * 0.4 * W / (1 + z)) @ basis(z, model.p, model.n)[0]

    def time(u):
        q = const + u * scale
        q[0] = 1.0
        dt = q @ coeff / (u[0] * scale[0])
        return dt, np.r_[-dt / u[0], coeff[1:] * scale[1:] / (u[0] * scale[0])]

    def edge(sign, budget):
        ceiling = (best.chi + budget - initial.chi) / 100
        domain = rules + [
            {
                "type": "ineq",
                "fun": lambda u: ceiling - obj(u)[0],
                "jac": lambda u: -obj(u)[1],
            }
        ]

        def goal(u):
            f, g = time(u)
            return f * sign, g * sign

        fit = run(goal, best.theta / scale, domain)
        if not fit.success:
            # Re-solve the identical problem from the last iterate.
            fit = run(goal, fit.x, domain)
        if not fit.success:
            raise ValueError((model, fit.message, sign, budget))
        v = panel.result(model, scale * fit.x)
        if v.chi > best.chi + budget + 1e-5:
            raise ValueError("budget exceeded")
        return v

    rows = []
    for budget, sign in [(0, 0), (1, 1), (1, -1), (9, 1), (9, -1)]:
        v = best if sign == 0 else edge(sign, budget)
        exact, mag = panel.sn.direct(model, v.theta)
        if abs(exact - v.sn) > 1e-5:
            raise ValueError((v.model.label, "direct SN", exact - v.sn))
        dt = quad(
            lambda z: K
            / v.theta[0]
            * float(model.evaluate([z], v.theta)[0][0])
            / (1 + z),
            1.8,
            2.2,
        )[0]
        if abs(dt - model.elapsed(v.theta)) > 1e-9:
            raise ValueError("age integral")
        floor = np.min(matrix @ model.coefficients(v.theta))
        if monotone and (floor < 0 or not v.physical[0]):
            raise ValueError("monotonicity failed")
        rows.append(
            [
                model.label,
                int(monotone),
                budget,
                {0: "best", 1: "min", -1: "max"}[sign],
                v.chi,
                dt,
                v.theta[0] / model.evaluate([2.0], v.theta)[0][0],
                floor,
                int(v.physical[0]),
                exact - v.sn,
                *v.theta,
                *[""] * (13 - len(v.theta)),
            ]
        )
    return rows


def main():
    args = options()
    study = Study(args)
    rows = []
    for name in ["des", "des_step", "des_late", "des_late_step", "pp", "pp_ceph"]:
        panel = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(args.out, name, panel)}
        for m in [
            menu()["b2_02_12"],
            menu()["b4_05_12345"],
            *[Model("bernstein", p, 12, tuple(range(1, 13))) for p in PIVOTS],
        ]:
            for condition in [True, False]:
                cases = shape_fit(panel, fits[m.label], condition)
                rows.extend([[name, *r] for r in cases])
            print(name, m.label, flush=True)
    write(
        args.out / "ranges.csv",
        "panel model constrained budget edge chi2 dt_Gyr H2 coefficient_floor increasing unbinned_error h "
        + " ".join(f"q{i}" for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    main()
