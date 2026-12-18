"""Post hoc sensitivity of long modes to the fitted quintic and initial state."""

import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

from archive import runs
from convex import certificates, design, exact
from growth import Background, cases, START
from observations import C, options, write
from search import Study, PANELS


def reversal(bg, k, count):
    N = np.linspace(START, 0, count)
    coeff = bg.coefficients(N)
    scale = np.exp(N)
    q = bg.r.model.coefficients(bg.r.theta)
    v = design(scale) @ q
    p, r, d = certificates(bg.om, scale, *v)
    if not np.allclose(p / v[0], coeff[:, 3] ** 2, atol=1e-10) or not np.allclose(
        r / d, coeff[:, 5], atol=1e-6, rtol=1e-8
    ):
        raise ValueError("mass/kinetic identity")
    grid = CubicSpline(N, coeff)

    def equation(n, y):
        F, m, s, u, force, mass, _, _ = grid(n)
        D, D1, U, U1 = y.reshape(2, 4).T
        source = (
            u * D1 - (3 - s) * U1 - (mass + (k * C / 100) ** 2 * np.exp(-2 * n) / F) * U
        )
        matter = -(2 - s) * D1 + 1.5 * m * D + 2 * u * U1 - force * U
        return np.stack([D1, matter, U1, source], axis=1).ravel()

    init = [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0]
    sol = solve_ivp(
        equation,
        (START, 0),
        init,
        rtol=1e-10,
        atol=1e-13,
        method="DOP853",
        dense_output=True,
    )
    if not sol.success:
        raise ValueError(sol.message)
    y = sol.sol(N)
    rows = []
    for initial in (0.5, 1.0, 1.5):
        D, D1, U, U1 = y[:4] + initial * y[4:]
        roots = np.flatnonzero(D1[1:] * D1[:-1] < 0)

        def derivative(n):
            y = sol.sol(n)
            return y[1] + initial * y[5]

        if len(roots):
            i = roots[0]
            z = np.expm1(-brentq(derivative, N[i], N[i + 1]))
        else:
            z = -1.0
        rows.append(
            [
                initial,
                min(coeff[:, 3] ** 2),
                min(coeff[:, 5]),
                max(coeff[:, 5]),
                min(D),
                min(D1),
                D[-1],
                D1[-1],
                D1[-1] / D[-1],
                max(abs(U)),
                len(roots),
                z,
            ]
        )
    return np.asarray(rows)


def main():
    args = options()
    study = Study(args)
    panel = study.panel(PANELS["des"])
    with (args.out / "convex.csv").open() as src:
        ends = {
            float(r["omega"]): np.array(
                [float(r[k]) for k in "h q1 q2 q3 q4 q5".split()]
            )
            for r in csv.DictReader(src)
            if r["panel"] == "des"
        }
    rows = []
    for seed in cases(runs(study))[1:]:
        end = ends[seed.om]
        exact(end, seed.om)
        for alpha in (0.0, 0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0):
            theta = (1 - alpha) * seed.r.theta + alpha * end
            fit = panel.result(seed.r.model, theta)
            bg = Background(seed.tag, fit, seed.om)
            modes = [0.001]
            if alpha in (0.0, 0.01, 0.1, 0.2, 1.0):
                modes.extend([0.0005, 0.0015, 0.002, 0.003, 0.005, 0.007, 0.01, 0.02])
            for k in modes:
                mid = reversal(bg, k, 8193)
                fine = reversal(bg, k, 16385)
                diff = abs(mid[:, 5:10] - fine[:, 5:10]) / (1 + abs(fine[:, 5:10]))
                if np.max(diff) > 5e-6 or np.max(abs(mid[:, -1] - fine[:, -1])) > 1e-6:
                    raise ValueError((bg.tag, alpha, k, "convergence", diff))
                for row, dev in zip(fine, diff, strict=True):
                    rows.append(
                        [
                            bg.tag,
                            alpha,
                            fit.chi - seed.r.chi,
                            fit.model.elapsed(theta),
                            k,
                            *row[:-1],
                            row[-1] if row[-1] >= 0 else "",
                            max(dev),
                        ]
                    )
            print(bg.tag, alpha, fit.chi - seed.r.chi, flush=True)
    write(
        args.out / "reversal.csv",
        "seed fraction cost dt_Gyr k_h_Mpc initial_f min_velocity2 min_m2_H2 max_m2_H2 min_D min_Dprime final_D final_Dprime final_f peak_delta_phi reversals first_reversal_z convergence",
        rows,
    )


if __name__ == "__main__":
    main()
