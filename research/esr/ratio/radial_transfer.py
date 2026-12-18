"""Single-mode stress tests at measured redshifts. No survey-window transfer."""

import numpy as np
from scipy.integrate import solve_ivp

from cluster_fit import table
from control_growth import ZAT
from growth_intersection import IDS, Z, design, modes, solve
from radial_growth import histories
from releases import Library, options, write
from tracers import wiggle_cov

# isort: split
from growth import START
from observations import C

CONES = {"mixed": (0.5, 1.5), "regular": (0.0, 1.0), "half": (0.5, 1.0)}
K = [0.001, 0.003, 0.01, 0.03, 0.1]
GRID = np.unique(np.r_[ZAT, Z])
FIT = np.searchsorted(GRID, Z)
PREVIOUS = np.searchsorted(GRID, ZAT)


def response(bg, k, tol=2e-10, *, grid=GRID, max_step=np.inf):
    # Set q=delta_phi/y and p=y^2 q', where y=phi', prime=d/d ln a.
    # Differentiating the background field equation removes V_phi_phi.
    # Both field inputs vanish. The columns start with (D,D')=(1,0),(0,1).
    def rhs(N, x):
        dust = bg.om * np.exp(-3 * N)
        F, d1, d2, _ = bg.derivatives(N, dust)
        s = -0.5 * d1 / F
        ds = 2 * s**2 - 0.5 * d2 / F
        y2 = (-d1 - 3 * dust) / F
        gy = 3 * (d1 + d2 / 6 + 1.5 * dust) / F
        if y2 <= 0:
            raise ValueError("scalar velocity vanishes")
        freq = (C * k / 100) ** 2 * np.exp(-2 * N) / F
        d, v, q, p = x.reshape(4, 2)
        dm = 1.5 * dust * d / F - (2 - s) * v
        dp = y2 * v - (3 - s) * p - ((ds + freq) * y2 - 2 * s * gy) * q
        f = dm + 2 * p - (2 * (3 - s) * y2 + 3 * gy) * q if k else dm
        return np.array([v, f, p / y2, dp if k else 0 * p]).ravel()

    sol = solve_ivp(
        rhs,
        (START, 0.0),
        np.eye(4, 2).ravel(),
        t_eval=-np.log1p(grid[::-1]),
        max_step=max_step,
        rtol=tol,
        atol=tol * 1e-4,
        method="DOP853",
    )
    if not sol.success:
        raise ValueError(sol.message)
    return sol.y[:2, -1], sol.y[2:4, ::-1].T


def project(now, y, initial):
    pair = np.array([1.0, initial])
    if now @ pair <= 0:
        raise ValueError("sign change")
    return y @ pair / (now @ pair)


def detailed(key, stage, bg, obs, w, curved):
    now, _, blocks = design(bg, obs, w, response=curved)
    matrices, fits, budgets = [], [], []
    for name, M in blocks.items():
        for i, row in enumerate(M):
            matrices.append([stage, *key, name, i, *[format(v, ".17g") for v in row]])
    for label, cone in CONES.items():
        fit = solve(blocks, cone=cone)
        t = fit.initial
        if fit.maximum < 1:
            result = "inside"
        elif fit.lower > 1:
            result = "conflict"
        else:
            raise ValueError(("open", key, label))
        active = "|".join(
            k
            for k, u in zip(blocks, fit.chi / fit.budget, strict=True)
            if u >= fit.maximum - 1e-6
        )
        fits.append(
            [
                stage,
                *key,
                label,
                result,
                fit.maximum,
                fit.lower,
                active,
                t[1] / t[0],
                now @ t,
                *[format(v, ".17g") for v in [*t, *fit.tilt]],
            ]
        )
        for name, q, c, v in zip(blocks, fit.chi, fit.budget, fit.weights, strict=True):
            budgets.append(
                [stage, *key, label, name, q, format(c, ".17g"), format(v, ".17g")]
            )
    return matrices, fits, budgets


def run(a):
    lib = Library(a.std)
    obs = {k: lib.block(n) for k, n in IDS.items()}
    w = wiggle_cov(a)
    old = {
        (r["sample"], r["model"], r["law"], float(r["initial"]), float(r["k"])): r
        for r in table(a.out / "radial_response.csv")
    }
    matrices, fits, budgets, rows, measurements = [], [], [], [], []
    for s, m, law, bg in histories(a):
        print(s, m, law, flush=True)
        key = [s, m, law]
        now, y = modes(bg)
        if m != "lcdm":
            smooth = response(bg, 0.0)
            if (
                max(abs(now - smooth[0])) > 1.0e-8
                or np.max(abs(y - smooth[1][FIT])) > 1.0e-8
            ):
                raise ValueError("smooth evolution")
        for k in [0.0] if m == "lcdm" else [0.0, *K]:
            if k:
                u, v = response(bg, k)
                h, j = response(bg, k, 5e-8)
                err = max(abs(np.r_[u - h, (v - j).ravel()]))
                coarse = err
                if err > 1e-6:
                    h, j = u, v
                    u, v = response(bg, k, 2e-12)
                    err = max(abs(np.r_[u - h, (v - j).ravel()]))
                if err > 1e-5:
                    raise ValueError(("convergence", key, k, coarse, err))
                for r in [0.5, 1.0, 1.5]:
                    p = project(u, v, r)
                    q = project(*smooth, r)
                    delta = p / q - 1
                    i = np.argmax(abs(delta))
                    rem = FIT[1:]
                    l = rem[np.argmax(abs(delta[rem]))]
                    gap = ""
                    if k in (0.01, 0.1):
                        prev = old.pop((*key, r, k))
                        gap = max(
                            abs(float(prev[k0]) - f0)
                            for k0, f0 in [
                                ("max_gap", max(abs(delta[PREVIOUS]))),
                                ("gap0", delta[0]),
                                ("gap07", delta[FIT[2]]),
                            ]
                        )
                        if gap > 1e-5:
                            raise ValueError(("V'' cross-check", gap))
                    rows.append(
                        [
                            *key,
                            k,
                            r,
                            coarse,
                            err,
                            gap,
                            GRID[i],
                            delta[i],
                            GRID[l],
                            delta[l],
                            (u @ [1, r]) / (now @ [1, r]) - 1,
                        ]
                    )
                    for idx in FIT:
                        measurements.append(
                            [*key, k, r, GRID[idx], q[idx], p[idx], delta[idx]]
                        )
                if k < 0.01:
                    continue
                curve = u, v[FIT]
            else:
                curve = now, y
            A, B, D = detailed(key, "mode" + str(round(1000 * k)), bg, obs, w, curve)
            matrices.extend(A)
            fits.extend(B)
            budgets.extend(D)
    if old:
        raise ValueError("unused parity inputs")
    for suffix, header, data in [
        ("design", "data row D F constant", matrices),
        (
            "common",
            "choice result upper lower tight initial amplitude displacement velocity tilt1 tilt2",
            fits,
        ),
        ("budgets", "choice data chi cut weight", budgets),
    ]:
        write(
            a.out / f"radial_transfer_{suffix}.csv",
            "stage sample model law " + header,
            data,
        )
    write(
        a.out / "radial_transfer.csv",
        "sample model law k initial coarse error cross_check z_max change z_test change_test growth0",
        rows,
    )
    write(
        a.out / "radial_transfer_points.csv",
        "sample model law k initial z smooth coupled change",
        measurements,
    )


if __name__ == "__main__":
    run(options())
