"""Outward rational bounds for the fixed Gaussian design."""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

SCALE = 10**55
TAIL = F(1, 10**14)


def root(x):
    """Bracket sqrt(x) between consecutive multiples of 1/SCALE."""
    if x < 0:
        raise ValueError("negative square root")
    n = isqrt(x.numerator * SCALE**2 // x.denominator)
    return F(n, SCALE), F(n + 1, SCALE)


def normalization():
    # Machin's identity with consecutive alternating-series enclosures.
    def atan(x):
        lo = sum((-1) ** i * x ** (2 * i + 1) / (2 * i + 1) for i in range(40))
        return lo, lo + x**81 / 81

    a, b = atan(F(1, 5))
    c, d = atan(F(1, 239))
    lo, hi = 16 * a - 4 * d, 16 * b - 4 * c
    small = root(1 / (2 * hi))[0]
    large = root(1 / (2 * lo))[1]
    if not 2 * hi * small**2 < 1 < 2 * lo * large**2 or large >= F("0.4"):
        raise ArithmeticError("invalid Gaussian normalization")
    return small, large


C_LO, C_HI = normalization()


def series(q, first, integrated):
    """Enclose first * sum (-q)^k/(k! d_k), d_k = 1 or 2k+1."""
    if not 0 <= q <= 50 or first < 0:
        raise ValueError("argument outside Taylor range")
    n, m = q.numerator, q.denominator
    a = first.numerator * SCALE
    lower, upper = a // first.denominator, -(-a // first.denominator)
    lo = hi = 0
    for k in range(420):
        d = 2 * k + 1 if integrated else 1
        if k % 2:
            lo -= (upper + d - 1) // d
            hi -= lower // d
        else:
            lo += lower // d
            hi += (upper + d - 1) // d
        den = m * (k + 1)
        lower = lower * n // den
        upper = (upper * n + den - 1) // den
        # The odd Taylor polynomial is a lower bound. One more term
        # gives an even upper polynomial, irrespective of the stop rule.
        if k % 2 and upper < 10:
            d = 2 * k + 3 if integrated else 1
            hi += (upper + d - 1) // d
            if not 0 <= lo <= hi:
                raise ArithmeticError("invalid Taylor enclosure")
            return F(lo, SCALE), F(hi, SCALE)
    raise ArithmeticError("Taylor limit exceeded")


def exp(x):
    lo, hi = series(abs(x), F(1), False)
    return (lo, hi) if x <= 0 else (1 / hi, 1 / lo)


@lru_cache(maxsize=4096)
def density(x):
    lo, hi = exp(-(F(x) ** 2) / 2)
    return C_LO * lo, C_HI * hi


@lru_cache(maxsize=4096)
def cdf(x):
    if x < 0:
        lo, hi = cdf(-x)
        return 1 - hi, 1 - lo
    if x > 8:
        return 1 - TAIL, F(1)
    lo, hi = series(F(x) ** 2 / 2, F(x), True)
    return F(1, 2) + C_LO * lo, F(1, 2) + C_HI * hi


if max(cdf(-8)[1], density(8)[1]) >= TAIL:
    raise ArithmeticError("unverified Gaussian tail cutoff")
