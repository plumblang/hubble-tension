"""An all-tests ceiling from four attainable alternatives against one null."""

from bisect import bisect_left
from fractions import Fraction as F
from itertools import pairwise
from math import ceil, floor

from nonlinear_bounds import C_HI, cdf, density, exp, root
from nonlinear_rule import standardized
from repeats import SIZE, projection

# Proof weights in hundred-thousandths. No distribution on physical models.
MIX = {"0000000001": 64226, "1010101011": 31372, "0001000001": 2737, "1000000001": 1665}
LAMBDA = F("16.06")
TV = F(1, 10**7)
BOX = ((7, 16), (8, 10), (8, 10))
SCALE = 10**19


def geometry(design, patterns):
    """Project shifts at the lower endpoints in the V inner product on scores."""
    cov = design.cov
    shifts = []
    for mask in MIX:
        lo, hi = patterns[mask]
        _, info, direction = projection(mask, design.k, design.q, design.v)
        if cov(direction, direction) != info or (hi - lo) ** 2 * info >= F("1e-8") ** 2:
            raise ValueError("unverified amplitude allowance")
        shifts.append(tuple(lo * x for x in direction))

    axes = []

    def residual(v):
        for a in axes:
            scale = cov(v, a) / cov(a, a)
            v = tuple(x - scale * y for x, y in zip(v, a, strict=True))
        if any(cov(v, a) for a in axes):
            raise ArithmeticError("nonorthogonal coordinates")
        return v

    for v, sign in zip(shifts[1:], (1, -1, 1), strict=True):
        a = residual(tuple(sign * (x - y) for x, y in zip(v, shifts[0], strict=True)))
        if cov(a, a) <= 0:
            raise ValueError("degenerate difference")
        axes.append(a)
    common = residual(shifts[0])
    if any(residual(v) != common for v in shifts):
        raise ArithmeticError("shifts do not share the fourth component")

    def rounded(interval):
        z = round(sum(interval) / 2, 7)
        if max(abs(x - z) for x in interval) >= F("1e-7"):
            raise ArithmeticError("coordinate rounding allowance exceeded")
        return z

    coords = [
        tuple(rounded(standardized(cov(v, a), cov(a, a))) for a in axes) for v in shifts
    ]
    h = rounded(root(cov(common, common)))
    if h <= 0 or C_HI * (2 * F("1e-7") + F("1e-8")) >= TV:
        raise ArithmeticError("unverified total variation allowance")
    return coords, h


def secants(limit, n):
    """Upper masses of the linear interpolation weights under the standard normal."""
    points = [F(j, n) for j in range(-limit * n, limit * n + 1)]
    weights = [F(0)] * len(points)
    for i, (x0, x1) in enumerate(pairwise(points)):
        mass = cdf(x1)[0] - cdf(x0)[1], cdf(x1)[1] - cdf(x0)[0]
        moment = density(x0)[0] - density(x1)[1], density(x0)[1] - density(x1)[0]
        left = (max(x1 * m for m in mass) - moment[0]) * n
        right = (moment[1] - min(x0 * m for m in mass)) * n
        if min(left, right) <= 0:
            raise ArithmeticError("nonpositive secant weight")
        weights[i] += left
        weights[i + 1] += right
    return [(x, ceil(SCALE * w)) for x, w in zip(points, weights, strict=True)]


def excess_table(h):
    """Upper secant endpoints for B(g) = E[(g exp(hY-h²/2) - lambda)+]."""
    grid, values = [0], [0]
    for j in range(-640, 641):
        # At g* = lambda exp(x) the crossing is explicit. Round g* DOWN,
        # since B is increasing, and its function bound UP.
        x = F(j, 64)
        lo, hi = exp(x)
        t = h / 2 - x / h
        vertex = floor(SCALE * LAMBDA * lo)
        value = ceil(SCALE * LAMBDA * (hi * cdf(h - t)[1] - cdf(-t)[0]))
        if vertex <= grid[-1] or value < 0:
            raise ArithmeticError("invalid excess grid")
        grid.append(vertex)
        values.append(value)
    return grid, values


def excess_upper(g, grid, values):
    i = bisect_left(grid, g)
    if i == 0 or i == len(grid):
        return g  # 0 <= B(g) <= g, including beyond the interpolation grid
    a, b = grid[i - 1], grid[i]
    return (values[i - 1] * (b - g) + values[i] * (g - a) + b - a - 1) // (b - a)


def tensor(axes, grid, values):
    # All factors and masses are nonnegative and rounded up at scale S.
    # Three factors per term give S³. Convert back to S before interpolation.
    den = SCALE**2
    total = 0
    for wx, (a, b, c, d) in axes[0]:
        subtotal = 0
        for wy, (e, f, i, j) in axes[1]:
            ae, bf, ci, dj = a * e, b * f, c * i, d * j
            line = 0
            for wz, (u, v, o, t) in axes[2]:
                g = (ae * u + bf * v + ci * o + dj * t + den - 1) // den
                line += wz * excess_upper(g, grid, values)
            subtotal += wy * line
        total += wx * subtotal
    return F(total, SCALE**4)


def upper(design, patterns):
    if min(MIX.values()) <= 0 or sum(MIX.values()) != 100000:
        raise ValueError("invalid mixture")
    coords, h = geometry(design, patterns)
    axes = []
    tail = F(0)
    for j, (limit, n) in enumerate(BOX):
        tail += 2 * cdf(max(abs(a[j]) for a in coords) - limit)[1]
        axis = []
        for x, mass in secants(limit, n):
            factors = []
            for a, w in zip(coords, MIX.values(), strict=True):
                ratio = exp(a[j] * x - a[j] ** 2 / 2)[1]
                if j == 0:
                    ratio *= F(w, 100000)
                factors.append(ceil(SCALE * ratio))
            axis.append((mass, factors))
        axes.append(axis)
    term = tensor(axes, *excess_table(h))
    if LAMBDA * SIZE + term + tail + TV >= F(".154829"):
        raise ArithmeticError("mixture ceiling failed")
    return coords, h, term, tail
