"""Conditional flat GR reconstruction and a sufficient non-phantom refit."""

from fractions import Fraction
from functools import lru_cache
from math import comb

import numpy as np
from scipy.optimize import minimize, minimize_scalar, brentq

from histories import PIVOTS, coordinate, ZMAX, inv
from observations import options, write
from monotone import Form, atoms
from render import powers, horner, literal, coordinate as native_coordinate
from search import Study, PANELS
from shape import derivative_matrix
from validation import results, PROBES


def bernstein(t, n):
    t = np.atleast_1d(t)[:, None]
    j = np.arange(n + 1)
    return np.array([comb(n, k) for k in j]) * t**j * (1 - t) ** (n - j)


def rates(model, theta, z):
    # First column is F/x^3. Second is F'/(3 x^2), with F=(H/H0)^2.
    x = 1 + np.atleast_1d(z)
    if isinstance(model, Form):
        y = 1 + atoms(x - 1 + 1j * 1e-20)[:, model.support] @ theta[1:]
        f = y.real ** (2 / model.root) / x**3
        slope = x * y.imag / (1e-20 * model.root * y.real)
    elif model.n:
        q = model.coefficients(theta)
        u, length = coordinate(x - 1, model.p)
        b = bernstein(u, model.n)
        value = b @ q
        slope = (b @ (derivative_matrix(model.p, model.n) @ q)) / value
        f = x ** (2 * model.p - 1) / value**2
    else:
        v = inv(model.name, x + 1j * 1e-20, theta)
        f = v.real**-2 / x**3
        slope = -x * v.imag / 1e-20 / v.real
    return np.column_stack([f, (2 / 3) * slope * f])


def minimum(model, theta, z, vals):
    prod = []
    for k, v in enumerate(vals.T):
        index = int(v.argmin())
        best = (v[index], z[index])
        if 0 < index < len(v) - 1 and np.ptp(v) > 1e-10:
            opt = minimize_scalar(
                lambda t: rates(model, theta, t)[0, k],
                bounds=(z[index - 1], z[index + 1]),
                method="bounded",
                options={"xatol": 1e-11},
            )
            best = min(best, (opt.fun, opt.x))
        prod.extend(best)
    return prod


def first(model, theta, z, v, k, om):
    neg = np.flatnonzero(v < om - 1e-9)
    if not len(neg):
        return ""
    j = neg[0]
    if j == 0:
        return 0.0
    if v[j - 1] < om:
        return z[j - 1]
    return brentq(lambda t: rates(model, theta, t)[0, k] - om, z[j - 1], z[j])


def screen(result, grid):
    m, t = result.model, result.theta
    v = rates(m, t, grid)
    caps = minimum(m, t, grid, v)
    om = 0.30
    return [
        m.label,
        *caps,
        first(m, t, grid, v[:, 0], 0, om),
        first(m, t, grid, v[:, 1], 1, om),
        first(m, t, grid, v[:, 1], 1, 0),
        int(caps[2] >= om - 1e-9),
    ]


@lru_cache(None)
def partition(n, pieces):
    # Restrict Bernstein q to a subinterval [a,b]. Control point j is
    # q's blossom at n-j copies of a and j copies of b.
    mats = []
    for k in range(pieces):
        a, b = k / pieces, (k + 1) / pieces
        mats.append(
            np.array(
                [
                    np.convolve(bernstein(a, n - j)[0], bernstein(b, j)[0])
                    for j in range(n + 1)
                ]
            )
        )
    return np.array(mats)


def scalar_rule(m, om, pieces):
    # g = x^(1-2p) is convex in u for these six maps. On each subinterval
    # bound it by its chord, and q^3 by the Bernstein average of q_j^3.
    # D >= (3/2) om g q^3 then follows from coefficientwise inequalities.
    if m.p not in PIVOTS or not 0 < om < 1 or pieces < 1:
        raise ValueError("unsupported certificate")
    n = m.n
    M = partition(n, pieces)
    u = np.linspace(0, 1, pieces + 1)
    _, length = coordinate(0, m.p)
    g = (1 - m.p * length * u) ** (2 - 1 / m.p) if m.p else np.exp(length * u)

    def product(a, b):
        return (
            a[:, None, None]
            * np.eye(n + 2, n + 1)[None, :, :]
            * (1 - np.arange(n + 2) / (n + 1))[None, :, None]
            + b[:, None, None]
            * np.eye(n + 2, n + 1, -1)[None, :, :]
            * (np.arange(n + 2) / (n + 1))[None, :, None]
        )

    one = np.ones(pieces)
    L = product(one, one) @ M @ derivative_matrix(m.p, m.n)
    B = product(g[:-1], g[1:]) * 1.5 * om

    def evaluate(q):
        y = M @ q
        lhs = L @ q
        rhs = (B @ (y**3)[:, :, None])[:, :, 0]
        val = lhs - rhs
        jac = L - (B * (3 * y**2)[:, None, :]) @ M
        return val.ravel(), jac.reshape(-1, n + 1)

    return evaluate


def canonical(panel, initial, om=0.3, pieces=16):
    m = initial.model
    if len(m.support) != m.n:
        raise ValueError(m)
    constraint = scalar_rule(m, om, pieces)
    low, high, scale = m.box()
    f = panel.predictor(m)

    def fmin(y):
        v, j = f(y * scale)
        return (v @ v - initial.chi) / 20, (v @ j) * scale / 10

    def cert(y):
        q = y * scale
        q[0] = 1
        val, J = constraint(q)
        J[:, 0] = 0
        return val - 1e-6, J * scale

    rules = {"type": "ineq", "fun": lambda y: cert(y)[0], "jac": lambda y: cert(y)[1]}
    sols = []
    for st in [initial.theta / scale, np.ones(len(scale))]:
        opt = minimize(
            fmin,
            st,
            method="SLSQP",
            bounds=list(zip(low / scale, high / scale, strict=True)),
            constraints=rules,
            jac=True,
            options={"maxiter": 800, "ftol": 2e-10},
        )
        if opt.success and min(cert(opt.x)[0]) > -1e-8:
            sols.append(opt)
    if not sols:
        raise ValueError((m, om, opt.message, min(cert(opt.x)[0])))
    t = min(sols, key=lambda a: a.fun).x * scale
    fit = panel.result(m, t)
    floor = min(constraint(m.coefficients(t))[0])
    if (
        abs(panel.sn.direct(m, t)[0] - fit.sn) > 1e-5
        or floor < 0
        or fit.chi < initial.chi - 1e-4
    ):
        raise ValueError((m, om, "fit check"))
    return fit, floor


def profiles(name, label, r, om):
    z = np.linspace(0, ZMAX, 101)
    x = 1 + z
    vals = rates(r.model, r.theta, z)
    f = vals[:, 0] * x**3
    rho = f - om * x**3
    pressure = (vals[:, 1] - vals[:, 0]) * x**3
    kinetic = rho + pressure
    H = r.theta[0] * np.sqrt(f)
    for i in range(len(z)):
        yield [
            name,
            label,
            r.model.label,
            om,
            z[i],
            H[i],
            rho[i],
            pressure[i],
            kinetic[i],
            (rho[i] - pressure[i]) / 2,
        ]


def positive_proof(q):
    # For p=1, x^(-1) = 1-5u/7. Evaluate the same polynomial in local
    # coordinates to avoid interval cancellation around stationary points.
    f = Fraction
    dq = [j * c for j, c in enumerate(q) if j]
    p = np.polynomial.polynomial
    d = p.polysub([4 * c for c in q], p.polymul([f(14, 5), -2], dq))
    check = p.polysub(d, p.polymul([f(9, 10), -f(9, 14)], p.polypow(q, 3)))
    text = f"""
def dq_restricted(u) = {horner(dq)}
claim slope_restricted: forall u in [0,1], deriv(u,q_restricted(u)) == dq_restricted(u)
  expect conditional_result
  by exact_symbolic
def test_restricted(u) = 4 * q_restricted(u) - 2 * (7 / 5 - u) * dq_restricted(u) - 0.9 * (1 - 5 * u / 7) * q_restricted(u)^3
claim positive_q: forall u in [0,1], q_restricted(u) > 0
  expect conditional_result
  by interval_enclosure
"""
    for j in range(4):
        a = f(2 * j + 1, 8)
        b = [
            sum(c * comb(k, i) * a ** (k - i) for k, c in enumerate(check) if i <= k)
            for i in range(len(check))
        ]
        text += f"""
def cell_{j}(u) = {horner(b)}
claim shift_{j}: forall t in [-0.125,0.125], cell_{j}(t) == test_restricted(t+{literal(a)})
  expect conditional_result
  by exact_symbolic
claim kinetic_positive_{j}: forall t in [-0.125,0.125], cell_{j}(t) > 0
  expect conditional_result
  by interval_enclosure
"""
    return text


def native_checks(selected):
    lines = [
        """-- Flat GR plus separately conserved dust. Units of today's critical density.
-- These implications have no force unless those physical premises hold.
def component(f, x, om) = f - om * x^3
def pressure(f, slope, x) = x * slope / 3 - f
claim kinetic_identity: forall f in [0,100], forall slope in [-500,500], forall x in [1,3.5], forall om in [0,1],
    component(f,x,om) + pressure(f,slope,x) == x * (slope - 3 * om * x^2) / 3
  expect conditional_result
  by exact_symbolic
claim reference_vacuum: forall x in [1,3.5], forall om in [0,1],
    deriv(x, component(om * x^3 + 1 - om, x, om)) == 0
  expect conditional_result
  by exact_symbolic
"""
    ]
    for label, r in selected.items():
        m, t = r.model, r.theta
        q = powers(m.coefficients(t))
        primitive = horner([v / (k + 1) for k, v in enumerate(q)])
        lines.append(f"""
def q_{label}(u) = {horner(q)}
def area_{label}(u) = u * {primitive}
claim primitive_{label}: forall u in [0,1], deriv(u,area_{label}(u)) == q_{label}(u)
  expect conditional_result
  by exact_symbolic
""")
        if label == "restricted":
            if m.p != 1 or m.n != 5:
                raise ValueError("wrong conditional completion")
            lines.append(positive_proof(q))
        # At fixed x the exact derivative sign is determined by D.
        grid = np.linspace(0, ZMAX, 251)
        v = rates(m, t, grid)[:, 1]
        i = int(np.argmin(v))
        if v[i] < 0.3:
            x = literal(round(1 + grid[i], 2))
            p = m.p
            d = horner([j * c for j, c in enumerate(q) if j])
            lines.append(f"""
def dq_{label}(u) = {d}
def d_{label}(u) = ({literal(p + 1)}) * q_{label}(u) - (1 / {native_coordinate(p, "3.5")} - ({literal(p)}) * u) * dq_{label}(u)
def u_{label} = {native_coordinate(p, x)} / {native_coordinate(p, "3.5")}
claim slope_{label}: forall u in [0,1], deriv(u,q_{label}(u)) == dq_{label}(u)
  expect conditional_result
  by exact_symbolic
claim kinetic_failure_{label}: 2 * d_{label}(u_{label}) < {0 if v[i] < 0 else "0.9"} * ({x})^({int(1 - 2 * p)}) * q_{label}(u_{label})^3
  expect conditional_result
  by interval_enclosure
""")
    return "".join(lines)


def main():
    a = options()
    study = Study(a)
    grid = np.linspace(0, ZMAX, 2501)
    records, fields, repaired = [], [], []
    for name in ("des", "des_step", "pp"):
        panel = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(a.out, name, panel)}
        for key, r in fits.items():
            if name == "des" or key in PROBES:
                records.append([name, *screen(r, grid)])
            if key in PROBES:
                fields.extend(profiles(name, "fitted", r, 0.30))
        selected = {key: fits[key] for key in PROBES if fits[key].model.n}
        for key in ("b4_05_12345", "b4_12_123456789abc", "b5_12_123456789abc"):
            initial = fits[key]
            for om in (0.25, 0.30, 0.35):
                for pieces in (8, 32):
                    r, floor = canonical(panel, initial, om, pieces)
                    caps = minimum(
                        r.model, r.theta, grid, rates(r.model, r.theta, grid)
                    )
                    if caps[2] < om:
                        raise ValueError("kinetic sign")
                    repaired.append(
                        [
                            name,
                            key,
                            om,
                            pieces,
                            r.chi,
                            r.chi - initial.chi,
                            r.chi - fits["lcdm"].chi,
                            r.theta[0],
                            r.model.elapsed(r.theta),
                            floor,
                            *caps,
                            *r.theta[1:],
                            *[""] * (12 - r.model.n),
                        ]
                    )
                    if pieces == 32:
                        fields.extend(profiles(name, "restricted", r, om))
                        if om == 0.3 and key == "b4_05_12345":
                            selected["restricted"] = r
            print(name, key, flush=True)
        if name == "des":
            (a.out / "physics.plumb").write_text(native_checks(selected))
    write(
        a.out / "physics.csv",
        "panel model rho_cap z_rho_cap kinetic_cap z_kinetic_cap first_negative_density first_negative_kinetic first_falling_H allowed_030",
        records,
    )
    write(
        a.out / "components.csv",
        "panel choice model omega z H density pressure enthalpy potential",
        fields,
    )
    write(
        a.out / "restricted.csv",
        "panel model omega partitions chi2 cost above_lcdm h dt_Gyr sufficient_floor rho_cap z_rho_cap kinetic_cap z_kinetic_cap "
        + " ".join(f"q{i}" for i in range(1, 13)),
        repaired,
    )


if __name__ == "__main__":
    main()
