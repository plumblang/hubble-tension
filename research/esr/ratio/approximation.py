"""Can a re-fitted inverse-rate quintic imitate the control everywhere?"""

from math import ceil, comb, floor

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import linprog

from chain_test import replace
from checks import points
from design import QUINTIC, REF
from joint import MAIN, Bench, check, ratio
from releases import MODELS, options, write


def polynomials(omega, coeff):
    u = Polynomial([0.0, 1.0])
    v = 1 - 5 * u / 7
    a = (1 - omega) * v**4 + omega * v
    p = sum(q * comb(5, j) * u**j * (1 - u) ** (5 - j) for j, q in enumerate(coeff))
    return p, a


def matrix(u, omega):
    v = 1 - 5 * u / 7
    w = np.sqrt((1 - omega) * v**4 + omega * v)
    return np.array([w * comb(5, j) * u**j * (1 - u) ** (5 - j) for j in range(6)]).T


def extrema(omega, coeff, fixed):
    p, a = polynomials(omega, coeff)
    crit = 2 * p.deriv() * a + p * a.deriv()
    roots = [u.real for u in crit.roots() if abs(u.imag) < 1e-9 and 0 < u.real < 1]
    if len(roots) != 5:
        raise ValueError(("stationary count", roots))
    return np.array(([0.0] if not fixed else []) + sorted(roots) + [1.0])


def approximate(omega, fixed):
    # Weighted relative error, on u in [0,1]. The LP seeds the
    # equioscillation equations. Exact sign checks use rounded rationals.
    n = int(fixed)

    def linear(u):
        a = matrix(u, omega)
        return a[:, n:], 1 - a[:, :n].sum(axis=1)

    a, b = linear(np.linspace(0, 1, 5001))
    C = np.r_[a, -a]
    result = linprog(
        np.r_[np.zeros(6 - n), 1.0],
        A_ub=np.c_[C, -np.ones(len(C))],
        b_ub=np.r_[b, -b],
        method="highs",
    )
    if not result.success:
        raise ValueError(result.message)
    q = np.r_[np.ones(n), result.x[:-1]]
    for _ in range(10):
        u = extrema(omega, q, fixed)
        a, b = linear(u)
        new = np.r_[
            np.ones(n), np.linalg.solve(np.c_[a, (-1.0) ** np.arange(len(u))], b)[:-1]
        ]
        change = max(abs(new - q))
        q = new
        if change < 1e-12:
            break
    if change >= 1e-12 or min(q / q[0]) < 0.02 or max(q / q[0]) > 50:
        raise ValueError((q, change))
    q = np.round(q, 12)
    u = np.round(extrema(omega, q, fixed), 11)
    e = matrix(u, omega) @ q - 1
    if np.any(e[1:] * e[:-1] >= 0) or np.ptp(abs(e)) > 1.0e-10:
        raise ValueError((q, u, e))
    return q, u, e


def run(b):
    rows, knots = [], []
    for source in ["table", "chain"]:
        if source == "chain":
            replace(b)
        case = ("" if source == "table" else "chain_") + "expanded"
        for s in MAIN:
            p = b.panel(s, case)
            f = points(b.args.out, s, case)
            h, omega = f[REF].theta
            ctrl = p.result(MODELS[REF], f[REF].theta)
            best = p.result(MODELS[QUINTIC], f[QUINTIC].theta)
            for fixed in (True, False):
                label = "_".join((source, s, "fixed" if fixed else "scaled"))
                q, u, e = approximate(omega, fixed)
                lo = floor((min(abs(e)) - 1e-9) * 1e9) / 1e9
                hi = ceil((max(abs(e)) + 1e-9) * 1e9) / 1e9
                theta = np.r_[h, q[1:] / q[0]]
                r = p.result(MODELS[QUINTIC], theta)
                gap = check(p, r)
                x = np.linspace(0.0, 2.5, 1601)
                offset = (
                    q[0]
                    * r.model.evaluate(x, theta)[0]
                    / ctrl.model.evaluate(x, ctrl.theta)[0]
                    - 1
                )
                if max(abs(offset)) > hi or lo <= 0:
                    raise ValueError(label)
                extra = r.chi - best.chi
                logwidth = -np.log1p(-hi)
                area = logwidth / np.sqrt(9 - extra) if extra < 9 else np.nan
                rows.append(
                    [
                        label,
                        format(h, ".17g"),
                        format(omega, ".17g"),
                        *[format(t, ".12f") for t in q],
                        format(lo, ".9f"),
                        format(hi, ".9f"),
                        r.chi,
                        ctrl.chi,
                        best.chi,
                        extra,
                        r.sn,
                        r.clocks,
                        r.bao,
                        r.offset,
                        r.amp[0],
                        ratio(r.model, theta),
                        gap,
                        logwidth,
                        area if extra < 9 else "",
                        area * np.sqrt(10) if extra < 9 else "",
                        logwidth / np.sqrt(9.0),
                    ]
                )
                for j, (point, resid) in enumerate(zip(u, e, strict=True)):
                    knots.append(
                        [
                            label,
                            j,
                            format(point, ".11f"),
                            5 * point / (7 - 5 * point),
                            resid,
                        ]
                    )
                print(label, lo, hi, round(extra, 7), area, flush=True)
    write(
        b.args.out / "approximation.csv",
        "fit h omega b0 b1 b2 b3 b4 b5 lower upper chi2 control quintic cost sn cc geometry step amplitude R gap max_log one_over_sqrtn ten_bins scaled_match",
        rows,
    )
    write(b.args.out / "alternation.csv", "fit j u z relative_error", knots)


if __name__ == "__main__":
    run(Bench(options()))
