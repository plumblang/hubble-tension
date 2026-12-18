"""Conditional GR scalar test for the shared boundary of two post-selected equations."""

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize

from contest import FACE, REF
from joint import Bench, check, load_results, ratio
from releases import options, write

# isort: split
from growth import (
    BOSS,
    COORDS,
    LRG,
    QSO,
    START,
    Background,
    quasar,
    solutions,
    stability,
    test,
)
from physics import rates


def polynomials(a, b, x):
    # E=P/x², x E_x=2Q/x².
    P = a * x**4 + (1 - a + b) * x**2 - 2 * b * x + b
    Q = a * x**4 + b * (x - 1)
    return P, Q


def critical(t):
    x = Polynomial([0.0, 1.0])
    _, a, b = t
    P, Q = polynomials(a, b, x)

    def bound(num):
        roots = (x * num.deriv() - 7 * num).roots()
        z = [
            1.0,
            3.5,
            *[v.real for v in roots if abs(v.imag) < 1e-8 and 1.0 < v.real < 3.5],
        ]
        return min((num(v) / v**7, v - 1.0) for v in z)

    return (*bound(P * P), *bound((4 / 3) * P * Q))


def restrict(panel, r, omega=0.30, margin=0.001):
    # A strict positive buffer is needed to integrate the rolling-field perturbations.
    m = r.model
    fit = panel.predictor(m)

    def value(t):
        y, J = fit(t)
        return (y @ y - r.chi) / 2, y @ J

    def condition(t):
        return (critical(t)[2] - omega - margin) * 100

    lo, hi, _ = m.box()
    sols = []
    for init in (r.theta, np.array([68.0, 0.25, 0.4]), np.array([70.0, 0.3, 0.6])):
        opt = minimize(
            value,
            init,
            jac=True,
            method="SLSQP",
            bounds=list(zip(lo, hi, strict=True)),
            constraints=[{"type": "ineq", "fun": condition}],
            options={"ftol": 1e-10, "maxiter": 800},
        )
        if not opt.success or condition(opt.x) < -1e-6:
            raise ValueError(opt.message)
        sols.append(panel.result(m, opt.x))
    best = min(sols, key=lambda w: w.chi)
    check(panel, best)
    return best


class Scalar(Background):
    def coefficients(self, N):
        N = np.asarray(N)
        _, a, b = self.r.theta
        if self.r.model.label != FACE:
            raise ValueError("field restricted to the two-term form")
        # Differentiate E(N)^2 as a finite sum of exponentials.
        p = np.array([-2.0, 0.0, 1.0, 2.0])
        c = np.array([a, 1 - a + b, -2 * b, b])
        exponent = np.add.outer(p, p).ravel()
        values = np.exp(N[..., None] * exponent) * np.outer(c, c).ravel()
        F, d, e, g = np.moveaxis(values @ (exponent[:, None] ** np.arange(4)), -1, 0)
        M = self.om * np.exp(-3 * N)
        K = -d / 3 - M
        if np.min(K) <= 0:
            raise ValueError("noncanonical branch")
        velocity = np.sqrt(3 * K / F)
        logacc = 0.5 * ((-e / 3 + 3 * M) / K - d / F)
        V = F + d / 6 - M / 2
        V1 = d + e / 6 + 1.5 * M
        V2 = e + g / 6 - 4.5 * M
        force = 3 * V1 / (velocity * F)
        mass = 3 * (V2 - V1 * logacc) / (velocity**2 * F)
        if np.max(abs((logacc + 3 + d / (2 * F)) * velocity + force)) > 1e-8:
            raise ValueError("scalar equation")
        return np.stack([F, M / F, -0.5 * d / F, velocity, force, mass, V, K], axis=-1)


def fields(b):
    p = b.panel("des_step", "expanded")
    fits = load_results(b.args.out, "des_step", "expanded", p)
    lcdm = fits[REF]
    r = fits[FACE]
    cases = [
        Background("lcdm", lcdm, lcdm.theta[1]),
        Scalar("dust025", r, 0.25),
        Scalar("dust030_refit", restrict(p, r), 0.3),
    ]
    return cases


def report(b, cases):
    out = b.args.out
    base = cases[1].r
    fixed = Scalar("dust030_failed", base, 0.30)
    results = []
    for bg in [*cases, fixed]:
        r = bg.r
        z = np.linspace(0.0, 2.5, 20001)
        rho, enth = rates(r.model, r.theta, z).T
        M = (1 + z) ** 3
        delta = (rho - bg.om) * M
        kin = (enth - bg.om) * M
        if bg.tag == "lcdm":
            if max(abs(kin)) > 1e-10:
                raise ValueError("vacuum")
            cap = [rho.min(), z[rho.argmin()], bg.om, 0.0]
        else:
            cap = critical(r.theta)
            if max(abs(rho.min() - cap[0]), abs(enth.min() - cap[2])) > 1e-7:
                raise ValueError("stationary-point check")
        results.append(
            [
                bg.tag,
                bg.om,
                r.chi,
                r.chi - base.chi,
                ratio(r.model, r.theta),
                r.offset,
                *cap,
                min(delta),
                min(kin),
                z[kin.argmin()],
                min(kin / delta - 1),
                max(kin / delta - 1),
                *[format(t, ".17g") for t in r.theta],
                *([""] * (3 - len(r.theta))),
            ]
        )
    write(
        out / "matter.csv",
        "completion dust chi2 delta_face R step density_cap at_density kinetic_cap at_kinetic min_density min_kinetic z_min_kinetic w_min w_max h a b",
        results,
    )


def evolve(b, cases):
    blocks = {k: b.study.lib.block(k) for k in (BOSS, LRG, QSO)}
    fields, obs, linear, checks, responses = [], [], [], [], []
    for bg in cases:
        N = np.linspace(START, 0.0, 8193)
        v = bg.coefficients(N)
        U = cumulative_trapezoid(v[:, 3], N, initial=0.0)
        for i in range(0, len(N), 16):
            fields.append([bg.tag, np.expm1(-N[i]), U[i], *v[i]])
        table = {}
        for k, ini, D, f, u in solutions(bg):
            table[k, ini] = f
            for z, g, h, q in zip(COORDS, D, f, u, strict=True):
                linear.append([bg.tag, k, ini, z, g, h, q])
            if k == 0:
                result = test(bg, f, blocks)
                obs.append([bg.tag, ini, *result, *quasar(bg, f, blocks, result)])
        for k, ini, _, f, _ in solutions(bg, 8193, 2e-10):
            if ini != 1.0:
                continue
            gap = max(abs(f / table[k, ini] - 1))
            if gap > 1e-5:
                raise ValueError(("mesh", gap))
            checks.append(
                [
                    bg.tag,
                    k,
                    min(v[:, 5]),
                    max(v[:, 5]),
                    max(abs(f / table[0.0, ini] - 1)),
                    gap,
                ]
            )
        if bg.tag != "lcdm":
            for k in (0.001, 0.01, 0.05):
                high = stability(bg, k, 16385, 1e-10)
                low = stability(bg, k)
                diff = np.max(abs(np.array(low[4::2]) / np.array(high[4::2]) - 1))
                if diff > 1e-5:
                    raise ValueError(("long response", diff))
                responses.append([*high, diff])
        print(bg.tag, *obs[-2], flush=True)
    write(
        b.args.out / "trajectory.csv",
        "completion z U F fraction s velocity force mass2 V K",
        fields,
    )
    write(b.args.out / "modes.csv", "completion k initial z D derivative dU", linear)
    write(
        b.args.out / "growth.csv",
        "completion initial amplitude sigma boss boss_residual qso qso_residual lrg lrg_residual f_sigma8 shift observed conditional_sd normalization_sd pull",
        obs,
    )
    write(
        b.args.out / "mode_check.csv",
        "completion k min_mass2 max_mass2 deviation integration_change",
        checks,
    )
    write(
        b.args.out / "response.csv",
        "completion k negative_duration max_field end_field max_matter end_matter mesh_gap",
        responses,
    )


def run(b):
    cases = fields(b)
    report(b, cases)
    evolve(b, cases)


if __name__ == "__main__":
    run(Bench(options()))
