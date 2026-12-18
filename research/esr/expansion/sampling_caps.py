"""Slope-restricted interpolation with an independent continuous upper bound."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq, linprog
from scipy.sparse import diags, vstack

from observations import options, write
from sampling import L, P, U, MID, V, R, H, MODES, selected


def cell(x, y, power):
    # Integrals of (x/t)^power with respect to dt and d ln(t).
    h = np.log(y / x)
    if power == 0:
        return y - x, h
    return x * np.expm1((1 - power) * h) / (1 - power), -np.expm1(-power * h) / power


@lru_cache
def mesh(cap, count):
    if cap < 2 or count < 1:
        raise ValueError("invalid mesh")
    x = np.unique(np.r_[np.linspace(L, H, count + 1), P, U, MID, V, R])
    n = len(x) - 1
    ratio = (x[:-1] / x[1:]) ** cap
    one = np.ones(n)
    # y_{i+1} <= y_i, y_{i+1} >= y_i (x_i/x_{i+1})^cap.
    inequalities = vstack(
        [
            diags([-one, one], [0, 1], shape=(n, n + 1)),
            diags([ratio, -one], [0, 1], shape=(n, n + 1)),
        ]
    ).tocsr()

    def weights(index, a, b):
        mask = (x[:-1] >= a) & (x[1:] <= b)
        full = cell(x[:-1], x[1:], 0)[index]
        steep = cell(x[:-1], x[1:], cap)[index]
        coeff = (steep - ratio * full) / (1 - ratio)
        return np.r_[mask * coeff, 0] + np.r_[0, mask * (full - coeff)]

    rows = dict(
        left=(x == L).astype(float),
        right=(x == H).astype(float),
        radial=weights(0, L, H),
        point=(x == MID).astype(float),
        window=weights(1, U, V),
        target=weights(1, P, R),
    )
    return x, inequalities, rows


def backward(x, y, terminal, alpha, beta, cap, path):
    """Propagate the adjoint backwards. Split at zeros of the forcing first."""
    if alpha and x < -beta / alpha < y:
        mid = -beta / alpha
        t = backward(mid, y, terminal, alpha, beta, cap, path)
        return backward(x, mid, t, alpha, beta, cap, path)

    def value(a, b, t, power):
        m, n = cell(a, b, power)
        return t * (a / b) ** power + alpha * m + beta * n

    power = (
        cap if terminal < 0 or (terminal == 0 and alpha + 2 * beta / (x + y) < 0) else 0
    )
    start = value(x, y, terminal, power)
    if start * terminal < 0:
        at = brentq(lambda a: value(a, y, terminal, power), x, y, xtol=5e-15)
        if at < y:
            path.append((at, y, power, alpha, beta, 0.0, terminal))
        y, terminal, power = at, 0.0, cap - power
        start = value(x, y, terminal, power)
    if x < y:
        path.append((x, y, power, alpha, beta, start, terminal))
    return start


def bound(section, cap, mode, sign, price, target="target"):
    # Maximize sign * duration. Subtract all equality prices except the
    # left endpoint. Replace that price by the continuous value function.
    last = -price[1]
    path = []
    lo, hi = (P, R) if target == "target" else (U, V)
    for x, y in [(R, H), (V, R), (MID, V), (U, MID), (P, U), (L, P)]:
        beta = sign if lo <= x and y <= hi else 0.0
        if mode == "window" and U <= x and y <= V:
            beta -= price[3]
        if y == MID and mode == "point":
            last -= price[3]
        last = backward(x, y, last, -price[2], beta, cap, path)
    for x, y, e, a, b, left, right in path:
        if min(a + b / x, a + b / y) < -1e-12 and max(a + b / x, a + b / y) > 1e-12:
            raise ValueError("forcing sign")
        if (e == 0 and min(left, right) < -1e-12) or (
            e == cap and max(left, right) > 1e-12
        ):
            raise ValueError("wrong adjoint sign")
    result = section.left * last + section.right * price[1] + section.radial * price[2]
    if mode != "omit":
        result += price[3] * (section.mid if mode == "point" else section.window)
    return result, list(reversed(path))


@dataclass
class Solution:
    inner: float
    outer: float
    price: np.ndarray
    path: list
    grid: np.ndarray
    values: np.ndarray


def search(section, cap, mode, sign, count=128, target="target"):
    x, ineq, rows = mesh(cap, count)
    labels = ["left", "right", "radial"]
    if mode != "omit":
        labels.append(mode)
    m = np.array([rows[k] for k in labels])
    obs = [getattr(section, "mid" if k == "point" else k) for k in labels]
    cost = sign * rows[target]
    lp = linprog(
        -cost,
        A_eq=m,
        b_eq=obs,
        A_ub=ineq,
        b_ub=np.zeros(ineq.shape[0]),
        bounds=(None, None),
        method="highs-ds",
        options={
            "primal_feasibility_tolerance": 1e-10,
            "dual_feasibility_tolerance": 1e-10,
        },
    )
    if not lp.success:
        if lp.status != 2:
            raise RuntimeError(lp.message)
        return None
    if max(abs(m @ lp.x - obs)) > 1e-10 or max(ineq @ lp.x) > 1e-10 or min(lp.x) <= 0:
        raise ValueError("inaccurate primal")
    price = -lp.eqlin.marginals
    upper, path = bound(section, cap, mode, sign, price, target)
    if upper + lp.fun < -1e-11:
        raise ValueError("continuous dual below witness")
    factor = section.scale * sign
    return Solution(-lp.fun * factor, upper * factor, price, path, x, lp.x)


def obstruction(section, cap, mode):
    # Certify incompatibility independently of the grid.
    a, b = section.left, section.right
    at = H * (b / a) ** (1 / cap)
    if at < L:
        return "endpoints", a - b * (H / L) ** cap
    max_area = a * (at - L) + a * cell(at, H, cap)[0]
    if section.radial > max_area:
        return "distance", section.radial - max_area
    if mode == "point" and section.mid > b * (H / MID) ** cap:
        return "point", section.mid - b * (H / MID) ** cap
    if mode == "window":
        for sign in (-1, 1):
            sol = search(section, cap, "omit", sign, target="window")
            if sol is None:
                break
            excess = sign * (section.window - sol.outer / section.scale)
            if excess > 1e-10:
                return "window_high" if sign > 0 else "window_low", excess
    raise ValueError("unverified LP failure")


def generate(out):
    rows = []
    for panel, label, section in selected(out):
        for cap in (2, 3):
            for mode in MODES:
                for sign in (-1, 1):
                    fit = search(section, cap, mode, sign)
                    header = [panel, label, cap, mode, sign]
                    if fit is None:
                        why, excess = obstruction(section, cap, mode)
                        rows.append(header + [why, excess] + [""] * 9)
                        continue
                    gap = sign * (fit.outer - fit.inner)
                    if gap > 0.025:
                        raise ValueError("wide numerical gap", header, gap)
                    fine = search(section, cap, mode, sign, count=256)
                    if (
                        fine is None
                        or sign * (fine.inner - fit.inner) < -1e-6
                        or sign * (fit.outer - fine.inner) < -1e-6
                        or sign * (fine.outer - fit.inner) < -1e-6
                    ):
                        raise ValueError("disjoint refinements", header)
                    rows.append(
                        header
                        + [
                            "compatible",
                            "",
                            fit.inner,
                            fit.outer,
                            *fit.price[1:],
                            *([""] if mode == "omit" else []),
                            gap,
                            fine.inner,
                            fine.outer,
                            sign * (fine.outer - fine.inner),
                        ]
                    )
    write(
        out / "sampling_caps.csv",
        "panel model cap operator sign status excess inner_Myr outer_Myr price_H price_radial price_clock gap_Myr fine_inner fine_outer fine_gap",
        rows,
    )
    print("slope-constrained sampling edges", len(rows))


if __name__ == "__main__":
    generate(options().out)
