"""Equation-independent conditional identification from one clock and two BAO bins."""

import numpy as np
from scipy.optimize import linprog, brentq
from scipy.stats import chi2, norm

from observations import K, options, write, get_data

L, A, R = 1.484, 1.965, 2.33
LO, HI = 1.8, 2.2
PROJECTION = np.array([[0, 1, 0, 0], [0, 0, 1, 0], [-1, 0, 0, 1.0]])


def columns(data):
    if not np.array_equal(data.z[-4:], [L, L, R, R]) or list(data.role[-4:]) != [
        "bao.d_m_over_r_d",
        "bao.d_h_over_r_d",
        "bao.d_h_over_r_d",
        "bao.d_m_over_r_d",
    ]:
        raise ValueError("radial / transverse order changed")
    return PROJECTION @ data.y[-4:], PROJECTION @ data.cov[-4:, -4:] @ PROJECTION.T


def solve(mu, cov, radius, h, sign, cells):
    # Unknowns: s=K*rd/c, T_left, T_right, then mean T=K/H per cell.
    # T(A) fixed here. All bounds scale as 1/H(A).
    edge = np.r_[
        L, np.linspace(LO, A, cells + 1)[:-1], np.linspace(A, HI, cells + 1), R
    ]
    m = len(edge) - 1
    n = m + 3
    ident = np.eye(n)
    integral = np.r_[np.zeros(3), np.diff(edge)]
    D = np.vstack([ident[1], ident[2], integral])
    P = np.linalg.solve(np.linalg.cholesky(cov), D - np.outer(mu, ident[0]))
    objective = np.r_[np.zeros(3), np.diff(np.log1p(edge))]
    objective[3] = objective[-1] = 0
    H = K / h
    order = ident[np.r_[1, 3:n, 2]]
    lhs = list(np.diff(order, axis=0)) + [-ident[3 + cells], ident[4 + cells]]
    rhs = [0.0] * (m + 1) + [-H, H]
    equality = {}
    if not radius:
        equality = dict(A_eq=P, b_eq=np.zeros(3))
    else:
        for row in P:
            lhs.extend([row - radius * ident[0], -row - radius * ident[0]])
            rhs.extend([0.0, 0.0])
    for k in range(200):
        opt = linprog(
            objective * sign,
            A_ub=np.array(lhs),
            b_ub=np.array(rhs),
            bounds=(0, None),
            method="highs",
            options={
                "primal_feasibility_tolerance": 1e-9,
                "dual_feasibility_tolerance": 1e-9,
            },
            **equality,
        )
        if not opt.success:
            raise ValueError(opt.message)
        x = opt.x
        if x[0] <= 0:
            raise ValueError("nonpositive scale")
        residual = P @ x / x[0]
        d = np.linalg.norm(residual)
        if d <= radius + 2e-8:
            break
        if radius == 0:
            raise ValueError("equalities")
        lhs.append((residual / d) @ P - radius * ident[0])
        rhs.append(0.0)
    else:
        raise ValueError("support planes did not converge")
    # Every feasible monotone function projects to ordered cell averages.
    # Chebyshev's integral inequality gives the step profile as a lower
    # bound in each cell. For the upper bound use range(t)*range(w)*dz,
    # summing range(t) telescopically and bounding T_left using the box.
    dev = np.sqrt(np.diag(cov)) * radius
    tmax = H * (mu[0] + dev[0]) / (mu[1] - dev[1])
    uncertainty = max(np.diff(edge)[1:-1] * (-np.diff(1 / (1 + edge)))[1:-1]) * tmax
    if (
        max(np.diff(order @ x)) > 1e-7
        or x[3 + cells] < H - 1e-7
        or x[4 + cells] > H + 1e-7
    ):
        raise ValueError("monotonicity")
    return (
        [objective @ x, uncertainty if sign < 0 else 0.0, x[0], *(D @ x / x[0]), d, k],
        edge,
        x,
    )


def analytic(mu, cov, radius):
    left, right = A - L, R - A
    if radius == 0:
        p, q, w = mu
        Q = max(q, (w - left * p) / right)
        P = (w - right * Q) / left
        if not p >= P >= Q >= q:
            raise ValueError("impossible monotone endpoints")
        return P / Q, mu, 0.0, 0.0
    inv = np.linalg.inv(cov)

    # Maximize the average left/right ratio. At the optimum for this data
    # set both inequalities are tight. Verify the nonnegative dual weights.
    def tangent(g):
        n = np.array([g, 1, left * g + right])
        best = n * ((n @ inv @ mu) / (n @ inv @ n))
        v = best - mu
        return np.sqrt(v @ inv @ v) - radius, inv @ v, best

    g = brentq(lambda x: tangent(x)[0], 1.5, 2.2)
    _, d, v = tangent(g)
    cuts = np.array([[0.0, -left * g - right, 1.0], [left + right / g, 0.0, -1.0]])
    weights = np.linalg.lstsq(cuts.T, d, rcond=None)[0]
    if min(weights) <= 0 or np.linalg.norm(cuts.T @ weights - d) > 1e-9:
        raise ValueError("dual cone")
    dual = d @ mu + radius * np.sqrt(d @ cov @ d)
    if abs(dual) > 1e-9 or min(v) <= 0:
        raise ValueError("dual support")
    return g, v, weights[1] / weights[0], dual


def main():
    a = options()
    lib = get_data(a)
    data = lib.block("desi_dr2_bao")
    c = lib.block("cc_moresco15")
    if c.z[-1] != A:
        raise ValueError("clock redshift")
    h, err = c.y[-1], np.sqrt(c.cov[-1, -1])
    avg, cov = columns(data)
    records, profiles, proof = [], [], []
    # Bonferroni: 2.5% each for one clock and the three BAO contrasts.
    z = norm.ppf(0.9875)
    radius = np.sqrt(chi2.ppf(0.975, 3))
    for label, nb, nc in (
        ("central", 0, 0),
        ("bao_only", radius, 0),
        ("clock_only", 0, z),
        ("joint", radius, z),
    ):
        g, vector, ratio, gap = analytic(avg, cov, nb)
        alpha, beta = np.log((1 + A) / (1 + LO)), np.log((1 + HI) / (1 + A))
        low = K / (h + nc * err) * (alpha + beta / g)
        high = K / (h - nc * err) * (alpha * g + beta)
        proof.append([label, g, low, high, *vector, ratio, gap])
        for cells in [8, 64]:
            for sign in [1, -1]:
                clock = h + sign * nc * err
                if clock <= 0:
                    raise ValueError("clock support")
                row, grid, v = solve(avg, cov, nb, clock, sign, cells)
                if abs(row[0] - (low if sign == 1 else high)) > 1e-7:
                    raise ValueError("analytic / linear-program disagreement")
                tag = "min" if sign == 1 else "max"
                records.append([label, cells, tag, nb, nc, clock, *row])
                if cells == 64:
                    for j in range(len(grid) - 1):
                        profiles.append(
                            [
                                label,
                                tag,
                                grid[j],
                                grid[j + 1],
                                v[3 + j],
                                K / v[3 + j],
                                K / v[1],
                                K / v[2],
                                clock,
                            ]
                        )
    write(
        a.out / "analytical.csv",
        "case max_ratio low_Gyr high_Gyr p q w dual_weight_ratio support_residual",
        proof,
    )
    write(
        a.out / "bounds.csv",
        "case cells edge bao_radius clock_radius H_A step_Gyr mesh_allowance s_Gyr DH_L DH_R delta_DM radius iterations",
        records,
    )
    write(
        a.out / "bound_witnesses.csv",
        "case edge z_lower z_upper T_Gyr H_inside H_L H_R H_A",
        profiles,
    )


if __name__ == "__main__":
    main()
