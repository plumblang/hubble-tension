"""Post-fit stress test. Does the quintic admit a convex canonical potential?"""

from fractions import Fraction as F
from math import comb
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import minimize, minimize_scalar

from histories import ZMAX
from observations import options, write
from physics import bernstein, canonical
from render import literal, powers
from search import Study, PANELS
from validation import results


def certificates(om, a, q, q1, q2, q3):
    # q_i are ln(a) derivatives. A/q, B/q^2, C/q^3 are F_N/F,
    # F_NN/F, F_NNN/F. No division or clipping on infeasible iterates.
    A = -4 * q - 2 * q1
    A1 = -4 * q1 - 2 * q2
    A2 = -4 * q2 - 2 * q3
    B = A * A + A1 * q - A * q1
    B1 = 2 * A * A1 + A2 * q - A * q2
    C = A * B + B1 * q - 2 * B * q1
    m = om * a * q**2
    P = -A - 3 * m * q
    P1 = -A1 - 3 * m * (q + 3 * q1)
    R = 6 * A * q + B + 9 * m * q**2
    S = 6 * B * q + C - 27 * m * q**3
    numerator = 2 * P * S - R * (P1 * q - P * q1)
    denominator = 4 * q**2 * P**2
    return P, numerator, denominator


def design(a):
    u = 1.4 * (1 - a)
    v = u[:, None] - 1.4

    def derivative(n):
        return (
            np.prod(range(6 - n, 6))
            * bernstein(u, 5 - n)
            @ np.diff(np.eye(6), n, axis=0)
            * v**n
        )

    d1, d2, d3 = [derivative(n) for n in (1, 2, 3)]
    return np.stack([derivative(0), d1, d1 + d2, d1 + 3 * d2 + d3])


def floor(poly, lo=F(2, 7), hi=F(1), depth=0):
    # Exact lower bound from Bernstein coefficients. Subdivide if needed.
    c = compose(poly.coef, Polynomial([lo, hi - lo])).coef
    n = len(c) - 1
    b = [
        sum(c[j] * F(comb(k, j), comb(n, j)) for j in range(k + 1))
        for k in range(n + 1)
    ]
    if min(b) > 0:
        return float(min(b)), depth
    if depth > 24 or min(b[0], b[-1]) <= 0:
        raise ValueError(
            (
                "positivity not certified",
                depth,
                float(lo),
                float(hi),
                float(b[0]),
                float(b[-1]),
            )
        )
    mid = (lo + hi) / 2
    left = floor(poly, lo, mid, depth + 1)
    r = floor(poly, mid, hi, depth + 1)
    return min(left[0], r[0]), max(left[1], r[1])


def compose(coeffs, x):
    # Polynomial.__call__ and .deriv rescale by a float even for object arrays.
    p = Polynomial([F(0)])
    for c in reversed(coeffs):
        if not isinstance(c, F):
            raise ValueError("lost exact arithmetic")
        p = p * x + c
    return p


def ln_a_derivative(poly):
    return Polynomial([j * c for j, c in enumerate(poly.coef)])


def exact(theta, om):
    a = Polynomial([F(0), F(1)])
    q = compose(powers(np.r_[1.0, theta[1:]]), F(7, 5) * (1 - a))
    q1 = ln_a_derivative(q)
    q2 = ln_a_derivative(q1)
    q3 = ln_a_derivative(q2)
    P, R, _ = certificates(F(literal(om)), a, q, q1, q2, q3)
    return [*floor(P), *floor(R)]


def positive(panel, initial, om, knots=(), guesses=()):
    model = initial.model
    if model.label != "b4_05_12345":
        raise ValueError("quintic only")
    low, high, scale = model.box()
    forward = panel.predictor(model)
    a = np.unique(np.r_[np.linspace(1 / (1 + ZMAX), 1, 513), list(knots)])
    D = design(a)

    def cost(t):
        residual, jac = forward(t * scale)
        return (residual @ residual - initial.chi) / 20, (residual @ jac) * scale / 10

    def values(t):
        q = t * scale[:, None]
        q[0] = 1
        p, r, den = certificates(om, a[:, None], *(D @ q))
        return np.concatenate([p - 1e-4, (r - 1e-5 * (1 + den)) / 100])

    def grad(t):
        return values(t[:, None] + 1j * 1e-18 * np.eye(len(t))).imag / 1e-18

    rules = {"type": "ineq", "fun": lambda y: values(y[:, None]).ravel(), "jac": grad}

    def optimize(start):
        return minimize(
            cost,
            start,
            method="SLSQP",
            bounds=list(zip(low / scale, high / scale, strict=True)),
            constraints=rules,
            jac=True,
            options={"maxiter": 900, "ftol": 2e-11},
        )

    sols = []
    for start in (
        *[x / scale for x in guesses],
        initial.theta / scale,
        np.ones(len(scale)),
        np.r_[1.0, 1 / scale[1:]],
    ):
        opt = optimize(start)
        if opt.success and min(rules["fun"](opt.x)) > -1e-8:
            sols.append(opt)
    if not sols:
        raise ValueError(("no solution", om, opt.message))
    best = min(sols, key=lambda x: x.fun)
    result = panel.result(model, best.x * scale)
    if abs(panel.sn.direct(model, result.theta)[0] - result.sn) > 1e-5:
        raise ValueError("distance fit")
    grid = np.linspace(1 / (1 + ZMAX), 1, 16385)
    vals = design(grid) @ model.coefficients(result.theta)
    p, r, d = certificates(om, grid, *vals)
    mass = r / d

    def at(x):
        _, y, t = certificates(
            om, x, *(design(np.array([x]))[:, 0, :] @ model.coefficients(result.theta))
        )
        return y / t

    minima = np.flatnonzero(
        np.r_[False, mass[1:-1] <= np.minimum(mass[2:], mass[:-2]), False]
    )
    evals = [
        minimize_scalar(
            at,
            method="bounded",
            bounds=(grid[i - 1], grid[i + 1]),
            options={"xatol": 1e-13},
        )
        for i in minima
    ]
    new = [e.x for e in evals if e.fun < 0]
    for test in (p, r):
        minima = np.flatnonzero(
            np.r_[False, test[1:-1] <= np.minimum(test[2:], test[:-2]), False]
        )

        def check(x):
            val = certificates(
                om,
                x,
                *(design(np.array([x]))[:, 0, :] @ model.coefficients(result.theta)),
            )
            return val[0 if test is p else 1]

        for i in minima:
            extreme = minimize_scalar(
                check,
                method="bounded",
                bounds=(grid[i - 1], grid[i + 1]),
                options={"xatol": 1e-13},
            )
            if extreme.fun <= 0:
                new.append(extreme.x)
    if new:
        if len(knots) > 150:
            raise ValueError("could not establish positivity")
        return positive(
            panel, initial, om, (*knots, *new), (result.theta, *guesses[:1])
        )
    return result, [
        len(a) - 1,
        len(sols),
        min(p / vals[0]),
        min([min(mass), *[e.fun for e in evals]]),
        max(mass),
        *exact(result.theta, om),
    ]


def main():
    a = options()
    study = Study(a)
    output = []
    starts = {}
    for name in ("des", "des_step"):
        panel = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(a.out, name, panel)}
        ini = fits["b4_05_12345"]
        for om in (0.25, 0.3):
            weak, _ = canonical(panel, ini, om, 32)
            fit, support = positive(
                panel, ini, om, guesses=(*starts.values(), weak.theta)
            )
            starts[om] = fit.theta
            row = [
                name,
                om,
                fit.chi,
                fit.chi - ini.chi,
                fit.chi - weak.chi,
                fit.chi - fits["lcdm"].chi,
                fit.model.elapsed(fit.theta),
                fit.offset,
                *[format(x, ".17g") for x in fit.theta],
                *support,
            ]
            print(name, om, fit.chi, support[-4:], flush=True)
            output.append(row)
    write(
        a.out / "convex.csv",
        "panel omega chi2 cost cost_above_canonical above_lcdm dt_Gyr step h q1 q2 q3 q4 q5 intervals solutions min_velocity2 min_m2_H2 max_m2_H2 exact_P depth_P exact_mass_numerator depth_mass",
        output,
    )


if __name__ == "__main__":
    main()
