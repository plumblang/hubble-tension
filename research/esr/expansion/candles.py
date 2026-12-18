"""Distances of the two Pantheon+ events nearest the clock endpoints."""

import io
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2

from observations import (
    C,
    K,
    HERE,
    options,
    write,
    get_data,
    pinned,
    load_cov,
    load_table,
    SOURCES,
)
from bounds import LO, HI

ORDER_SHA = "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8"
IDS = ["stone", "colfax"]


def selection(cache):
    table = load_table(cache / SOURCES[0][1])
    cov, _ = load_cov(cache / SOURCES[1][1])
    raw = pinned(HERE.parents[1] / "pantheon_axes" / "candidate-order.csv", ORDER_SHA)
    a, b = np.loadtxt(io.BytesIO(raw), delimiter=",", skiprows=1, dtype=int).T
    if not np.array_equal(a, np.arange(len(table))) or not np.array_equal(
        np.sort(b), a
    ):
        raise ValueError("permutation")
    cal = np.array([int(r["IS_CALIBRATOR"]) for r in table], bool)
    z = np.array([float(r["zHD"]) for r in table])
    idx = [int(np.argmin(abs(z - k))) for k in (LO, HI)]
    if [table[i]["CID"] for i in idx] != IDS or cal.sum() != 77 or cal[idx].any():
        raise ValueError("pair selection")
    rows = np.r_[np.flatnonzero(cal), idx]
    h = np.array([float(table[i]["zHEL"]) for i in idx])
    y = np.array(
        [
            float(table[i]["m_b_corr"]) - int(cal[i]) * float(table[i]["CEPH_DIST"])
            for i in rows
        ]
    )
    y[-2:] -= 25 + 5 * np.log10(1 + h)
    for name, p in (("positional", a), ("candidate", b)):
        yield name, z[idx], y, cov[np.ix_(p[rows], p[rows])]


def solve(y, cov):
    # 77 conditional zero-point measurements and two separate distance moduli.
    X = np.zeros((len(y), 3))
    X[:, 0] = 1
    X[-2:, 1:] = np.eye(2)
    w = np.linalg.solve(cov, X)
    V = np.linalg.inv(X.T @ w)
    b = V @ w.T @ y
    return b, V


def extrema(logD, cov, radius, vector):
    # Project a two-dimensional Gaussian log-distance ellipse. A nonzero
    # linear combination of exp coordinates has no interior stationary point.
    A = np.linalg.cholesky(cov) * radius

    def profile(t):
        x = np.array([np.cos(t), np.sin(t)])
        return vector @ np.exp(logD[:, None] + A @ x.reshape(2, -1))

    x = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
    y = profile(x)
    bounds = []
    for sign in (1, -1):
        j = int(np.argmin(y * sign))
        lo, hi = x[j] - x[1], x[j] + x[1]
        result = minimize_scalar(
            lambda t: sign * profile(t)[0],
            bounds=(lo, hi),
            method="bounded",
            options={"xatol": 1e-13},
        )
        if not result.success or result.fun > sign * y[j] + 1e-8:
            raise ValueError("distance extremum")
        bounds.append(sign * result.fun)
    return bounds


def main():
    a = options()
    get_data(a)
    results, windows = [], []
    for name, z, y, cov in selection(a.cache):
        fit, V = solve(y, cov)
        d = np.array([-1.0, 1.0])
        k = np.log(10) / 5
        logD = k * fit[1:]
        D = np.exp(logD)
        S = V[1:, 1:]
        change = D * d * k
        a1, b1 = z
        logspan = np.log((1 + HI) / (1 + LO))
        if not LO < a1 < HI < b1 or b1 - a1 < (1 + HI) * logspan:
            raise ValueError("target weights")
        results.append(
            [
                name,
                a1,
                b1,
                fit[0],
                np.sqrt(V[0, 0]),
                *fit[1:],
                S[0, 0],
                S[0, 1],
                S[1, 1],
                d @ fit[1:],
                np.sqrt(d @ S @ d),
                *D,
                d @ D,
                np.sqrt(change @ S @ change),
                d @ y[-2:],
                np.sqrt(d @ cov[-2:, -2:] @ d),
            ]
        )
        # Use positivity for the actual interval. Also require monotonic H
        # to transport to the proposed redshifts. Values condition on both z.
        adj = np.log((1 + a1) / (1 + LO)) / a1
        for level in (0, 0.68, 0.95):
            r = np.sqrt(chi2.ppf(level, 2))
            low, high = extrema(logD, k * k * S, r, d)
            target = extrema(logD, k * k * S, r, d / (1 + a1) + [adj, 0])[1]
            if high < 0:
                raise ValueError("empty expanding branch")
            windows.append(
                [
                    name,
                    level,
                    r,
                    low,
                    high,
                    K / C * max(0.0, low) / (1 + b1),
                    K / C * high / (1 + a1),
                    K / C * max(0.0, low) * logspan / (b1 - a1),
                    K / C * target,
                ]
            )
    write(
        a.out / "candles.csv",
        "mapping z_a z_b M sigma_M mag_a mag_b var_a cov_ab var_b change sigma_change DM_a DM_b delta_DM sigma_delta_linear raw_change sigma_raw",
        results,
    )
    write(
        a.out / "candle_intervals.csv",
        "mapping level radius delta_DM_lower delta_DM_upper pair_lower_Gyr pair_upper_Gyr target_lower_Gyr target_upper_Gyr",
        windows,
    )
    for row in windows:
        print(*row)


if __name__ == "__main__":
    main()
