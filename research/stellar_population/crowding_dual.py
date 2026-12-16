"""Enclose the linear weight vectors used by the background test."""

from dataclasses import dataclass
from fractions import Fraction as F

import numpy as np
from scipy.linalg import cho_factor, cho_solve, qr

from crowding_rows import require
from influence import FLOOR, integral, residuals, scales
from m31 import pp_weights

SCALE = 224
UNIT = 1 << SCALE
GRID = 10**19
NORM = 2_000_000_000
LEFT = 2048
RADIUS = F(1, 10**13)


def left_inverse(x):
    # A small square submatrix suffices. Verify the approximate inverse
    # in integers. The Neumann series then bounds a true left inverse.
    idx = qr(x.T, pivoting=True, mode="economic")[2][: x.shape[1]]
    block = x[idx]
    inv = np.frompyfunc(round, 1, 1)(np.ldexp(np.linalg.inv(block), 60))
    diff = inv @ integral(block, 64) - (1 << 124) * np.eye(len(idx), dtype=object)
    require(
        max(abs(diff).sum(1)) < 1 << 123 and max(abs(inv).sum(1)) <= (LEFT // 2) << 60,
        "no left inverse bound",
    )


def rounded(x):
    return np.frompyfunc(round, 1, 1)(np.ldexp(x, SCALE))


@dataclass(frozen=True)
class Dual:
    weights: np.ndarray
    variance: F
    radius: F

    def grid(self):
        return (self.weights * GRID + UNIT // 2) // UNIT


def solve(x, v, factor, target, uncertainty=F(0), rhs=None):
    """Solve Vz=Xh+rhs, X'z=target with L1 uncertainty on the target."""
    left_inverse(x)
    a = cho_solve(factor, x)
    g = cho_factor(x.T @ a, lower=True)
    t = np.array(target, dtype=object).reshape(-1, 1)
    rhs = np.zeros((len(v), 1)) if rhs is None else rhs[:, None]
    exact = integral(rhs, 64) * UNIT
    r = cho_solve(factor, rhs)
    h0 = cho_solve(g, t.astype(float) - x.T @ r)
    z, h = rounded(r + a @ h0), rounded(h0)
    for j in range(5):
        f, e, unit = residuals(x, v, z, h, t, precision=SCALE)
        defect = e - exact
        if j == 4:
            break
        u = cho_solve(factor, np.ldexp(defect.astype(float), 1 - unit.bit_length()))
        dh = cho_solve(g, f.astype(float) + x.T @ u)
        h += rounded(dh)
        z += rounded(a @ dh - u)
    # Correct the constraints first. The remaining error is an
    # orthogonal projection in the V metric of the stationarity defect.
    correction = 10 * LEFT * (sum(map(abs, f[:, 0])) + uncertainty)
    stationarity = F(NORM * sum(map(abs, defect[:, 0])), unit)
    variance = F(int(z[:, 0] @ (integral(x, 64) @ h + e)[:, 0]), unit * UNIT)
    require(0 < variance < 1, "dual variance")
    return Dual(z[:, 0], variance, correction + stationarity)


def calibration(d, pp):
    # Conditional on Plumb certifying the equilibrated covariance floor.
    factors = scales(d.x, d.v)
    require(max(factors) ** 2 <= FLOOR * NORM**2, "insufficient covariance floor")
    cov = cho_factor(d.v, lower=True)
    weights = pp_weights(pp, d.hosts[:37])["positional"]
    w = [weights[h] for h in d.hosts[:37]] + [F(0)] * 8
    t = solve(d.x, d.v, cov, w)
    check_dual(t, len(d.v))
    return t, cov


def check_dual(dual, count):
    require(dual.radius < F(1, 10**18), "loose dual bound")
    # All sign and shape bounds use the same aggregate L1 budget.
    require(count * (dual.radius * NORM + F(1, 2 * GRID)) < RADIUS, "weight radius")


def certify(d, pp, track):
    t, cov = calibration(d, pp)
    u = d.u
    a = [F(int(n), 1024 * UNIT) for n in integral(u, 10).T @ t.weights]
    penalty = NORM * t.radius * int(np.ceil(abs(u).sum()))
    args = np.column_stack((d.x, u)), d.v, cov, [F(0)] * 45 + a, penalty
    z = solve(*args)
    # Tilt the statistic towards the residual of one difficult case. Its
    # response to every local background term stays identical to z's.
    robust = solve(*args, rhs=-2956 * track / (1 << 20))
    for dual in (z, robust):
        check_dual(dual, len(u))
    return t, z, robust, a
