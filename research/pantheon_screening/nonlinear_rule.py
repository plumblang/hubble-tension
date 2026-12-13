"""A fixed four-score decision and a lower power certificate on every ray."""

import csv
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import pairwise, product
from math import ceil, floor

import colour
from nonlinear_bounds import TAIL, cdf, density, root
from repeats import millimags

HOSTS = (
    "M101",
    "N1365",
    "N2442",
    "N3972",
    "N4038",
    "N4424",
    "N4536",
    "N4639",
    "N5643",
    "N7250",
)
# Rows R, Y, B, C before orthogonalization against R.
ROWS = (
    (-32628, 77965, -14718, -25859, -9169, 11552, 1701, 174, -39945, 30927),
    (-31389, -27013, 22923, -15934, 16122, -13356, -21170, -19797, 37055, 52559),
    (-32391, 9486, 33799, 34903, 7469, -24797, 9131, -55276, -5584, 23260),
    (81240, 13141, 19992, -5960, -459, -7815, -95938, -20573, 1674, 14698),
)
CUTS = F("3.679"), F("3.708")
# Heights in billionths at R = -5, -4.75, ..., 5.
HEIGHTS = (
    -234064576,
    -24355271,
    185321282,
    394943143,
    604473699,
    813851863,
    1022975796,
    1231675938,
    1439670559,
    1646493168,
    1851375809,
    2053066300,
    2249555050,
    2437700021,
    2612793340,
    2768249561,
    2895816498,
    2986837917,
    3034685239,
    3037332159,
    2998258756,
    2924931988,
    2826097176,
    2709621773,
    2581565341,
    2446164700,
    2306208763,
    2163466192,
    2019033362,
    1873580577,
    1727514235,
    1581079502,
    1434423828,
    1287635736,
    1140768314,
    993853376,
    846909984,
    699949553,
    552978920,
    406002178,
    259021778,
)
KNOTS = tuple((F(j - 20, 4), F(h, 10**9)) for j, h in enumerate(HEIGHTS))


def boundary(knots):
    lines = []
    for (x, y), (u, v) in pairwise(knots):
        if u <= x:
            raise ValueError("knots must be ordered")
        a = (v - y) / (u - x)
        if not a or (lines and a >= lines[-1][0]):
            raise ValueError("boundary needs strictly decreasing nonzero slopes")
        lines.append((a, y - a * x))
    if not lines or not lines[0][0] > 0 > lines[-1][0]:
        raise ValueError("boundary must have an interior peak")
    return tuple(lines)


LINES = boundary(KNOTS)


def sections():
    # The two extreme feasible R coordinates are affine between vertex heights.
    levels = sorted({y for x, y in KNOTS} | {-9})
    if levels[0] != -9:
        raise ValueError("unexpected polygon range")
    pieces = []
    for start, end in pairwise(levels):

        def middle(line):
            return line[0] * (start + end) / 2 + line[1]

        left = max(((1 / a, -b / a) for a, b in LINES if a > 0), key=middle)
        right = min(((1 / a, -b / a) for a, b in LINES if a < 0), key=middle)
        for y in (start, end):
            left_x, right_x = (a * y + b for a, b in (left, right))
            if left_x > right_x or any(
                y > a * x + b for a, b in LINES for x in (left_x, right_x)
            ):
                raise ArithmeticError("invalid inverse section")
        pieces.append((start, end, left, right))
    return pieces


def above_line(y, r, intercept):
    """Given signed squares y = Y|Y|, r = (-aR)|aR|, test Y-aR > intercept."""

    # The sum has the sign of the sum of signed squares. For equal
    # signs, compare squared magnitudes, then sign-square the cross term.
    def sign(x):
        return (x > 0) - (x < 0)

    s = sign(y + r)
    if s != sign(intercept):
        return s > sign(intercept)
    diff = intercept**2 - abs(y) - abs(r)
    return s * (4 * y * r - diff * abs(diff)) > 0


@dataclass(frozen=True)
class Design:
    k: tuple  # millimagnitudes
    q: tuple
    v: tuple  # squared millimagnitudes

    def cov(self, a, b):
        return sum(x * y * F(v, 10**6) for x, y, v in zip(a, b, self.v, strict=True))

    def scores(self, rows=ROWS):
        r, *others = rows
        rr = self.cov(r, r)
        if len(others) != 3 or rr <= 0 or min(self.v) <= 0:
            raise ValueError("invalid score design")
        projected = [r]
        for c in others:
            scale = self.cov(c, r) / rr
            projected.append(tuple(x - scale * y for x, y in zip(c, r, strict=True)))
        for c in projected:
            if sum(c) or colour.dot(c, self.k) or colour.dot(c, self.q):
                raise ValueError("uncancelled calibration term")
            if self.cov(c, c) <= 0:
                raise ValueError("degenerate score")
        if any(self.cov(r, c) for c in projected[1:]):
            raise ArithmeticError("R still correlated with another score")
        return tuple(projected)

    def reject(self, z):
        """Strict rejection on ten C−m values in HOSTS order, exact for rational inputs."""
        neg = tuple(-F(x) for x in z)

        def signed_square(c):
            value = colour.dot(c, neg)
            return value * abs(value) / self.cov(c, c)

        r, y, b, c = map(signed_square, self.scores())
        return (
            b > CUTS[0] ** 2
            or c > CUTS[1] ** 2
            or any(above_line(y, -a * abs(a) * r, t) for a, t in LINES)
        )


def read_design():
    folder = colour.HERE.parent / "stellar_reductions"
    pairs = csv.DictReader(colour.source(folder / "pairs.csv", colour.PAIRS))
    tips = list(csv.DictReader(colour.source(folder / "tip_fields.csv", colour.TIPS)))
    k, q, v = [], [], []
    for host, pair, tip in zip(HOSTS, pairs, tips[:10], strict=True):
        if (
            host != pair["host"]
            or host != tip["field"]
            or tip["LW"] not in ("F356W", "F444W")
        ):
            raise ValueError("changed host or filter assignment")
        a, b = millimags(pair["a"]), millimags(pair["b"])
        if min(a, b) <= 0:
            raise ValueError("nonpositive error scale")
        v.append(a * a + b * b)
        k.append(millimags(tip["colour"]))
        q.append(int(tip["LW"] == "F444W"))
    return Design(tuple(k), tuple(q), tuple(v))


def down(x):
    return F(floor(x * 10**11), 10**11)


def up(x):
    return -down(-x)


def standardized(numerator, variance):
    if variance <= 0:
        raise ValueError("nonpositive variance")
    limits = [numerator / s for s in root(variance)]
    return min(limits), max(limits)


def conditional(design, y, aux, limit, mu_y, mu_aux):
    """Outward upper intercept and slope interval for the last CDF, Phi(t - u*y)."""
    rho = standardized(design.cov(y, aux), design.cov(y, y) * design.cov(aux, aux))
    sd = root(1 - rho[1] ** 2)[0], root(1 - rho[0] ** 2)[1]
    if not 0 < rho[0] <= rho[1] < sd[0] <= sd[1]:
        raise ValueError("conditional slope bound fails")
    t = max((limit - m + r * n) / s for m, n, r, s in product(mu_aux, mu_y, rho, sd))
    return up(t), down(rho[0] / sd[1]), up(rho[1] / sd[0])


def integrate(pieces, mu_r, mu_y, extra=None):
    """Lower bound on null primary acceptance or upper on a two-cut acceptance."""
    upper = extra is not None
    rl, rh = down(mu_r[0]), up(mu_r[1])
    yl, yh = down(mu_y[0]), up(mu_y[1])
    if yl < -1 or (not upper and (rl or rh or yl or yh)):
        raise ValueError("unchecked tail or noncentral null")
    cap = F(1, 10) if upper else F(1, 20)
    total = error = F(0)
    for start, end, left, right in pieces:
        lip = 2 + max(abs(left[0]), abs(right[0]))
        n = 2 * ceil((end - start) * lip / (2 * cap))
        step = (end - start) / n
        # Apply Simpson to the true smooth product on this piece,
        # enclosing its samples separately. See NONLINEAR.md.
        error += (end - start) * F(5, 2) * (step * lip) ** 4 / 180
        acc = F(0)
        for j in range(n + 1):
            y = start + j * step
            left_x, right_x = (a * y + b for a, b in (left, right))
            if upper:
                t, u0, u1 = extra
                mass = up(cdf(up(right_x - rl))[1]) - down(cdf(down(left_x - rh))[0])
                mass *= up(cdf(up(t - min(u0 * y, u1 * y)))[1])
                dist = down(max(F(0), yl - y, y - yh))
                pdf = TAIL if dist > 8 else up(density(dist)[1])
            else:
                mass = max(0, down(cdf(down(right_x))[0]) - up(cdf(up(left_x))[1]))
                dist = up(abs(y))
                pdf = 0 if dist > 8 else down(density(dist)[0])
            acc += (1 if j in (0, n) else 4 if j % 2 else 2) * mass * pdf
        total += acc * step / 3
    return total, error + (TAIL if upper else 0)


def lower(design, patterns):
    r, y, *aux = rows = design.scores()
    pieces = sections()
    primary, error = integrate(pieces, (0, 0), (0, 0))
    tails = [cdf(-t)[1] for t in CUTS]
    null = (1 - primary, error, *tails)
    powers = {}
    for mask, (lo, _) in patterns.items():
        mean = tuple(lo * int(b) for b in mask)
        mr, my, *ma = [
            standardized(colour.dot(c, mean), design.cov(c, c)) for c in rows
        ]
        # Use the more promising auxiliary inequality for the proof only.
        j = max(range(2), key=lambda i: ma[i][0] - CUTS[i])
        extra = conditional(design, y, aux[j], CUTS[j], my, ma[j])
        value, error = integrate(pieces, mr, my, extra)
        powers[mask] = (j, 1 - value, error)
    worst = min(p - e for _, p, e in powers.values())
    if sum(null) >= F(".005") or worst <= F(".152467"):
        raise ArithmeticError("size or worst-case power bound failed")
    return null, powers
