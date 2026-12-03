# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
# TODO(plumb-native): retire this python-flint escape back into native Plumb interval claims once adaptive interval precision (>80 bits) and bisection depth (>12) land (see plumb-notes/TODO.md K1, E4).
"""Enclose the acoustic-angle linearization relative to Plumb's flat T1 reference."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product

from flint import acb, arb, arb_series, ctx

ctx.prec = 112
A = arb
C = A(299792458)
MPC = 10**6 * 648000 * A(149597870700) / A.pi()
H100 = 100000 / MPC
GAMMA = (
    8
    * A.pi() ** 5
    * (A("1.380649e-23") * A("2.7255")) ** 4
    / (15 * A("6.62607015e-34") ** 3 * C**5)
    * 8
    * A.pi()
    * A("6.67430e-11")
    / (3 * H100**2)
)
ONE = GAMMA * 7 / 8 * (A(4) / 11) ** (A(4) / 3)
RAD = GAMMA + A("3.046") * ONE
LIGHT = RAD - ONE
MASS = A("0.000644")
MASS_TODAY = (ONE**2 + MASS**2).sqrt()


def number(q):
    return A(q.numerator) / q.denominator


def epoch(b, m):
    return (
        A("391.672") * m ** A("-0.3530009") * b ** A("0.93681")
        + A("937.422") * m ** A("0.0192951") * b ** A("-0.04285")
        + m ** A("-0.731631")
        + A("1.14")
    )


def sound(a, b, m, radiation=RAD):
    k = 3 * b / (4 * GAMMA)
    ratio = ((m * (1 + k * a)).sqrt() + (k * (radiation + m * a)).sqrt()) / (
        m.sqrt() + (k * radiation).sqrt()
    )
    return 2 * ratio.log() / (3 * k * m).sqrt()


def integrand(x, h, m, analytic):
    a = x * x
    massive = (ONE**2 + (MASS * a) ** 2).sqrt(analytic=analytic)
    vacuum = h * h - m - LIGHT - MASS_TODAY
    return 2 * x / (LIGHT + massive + m * a + vacuum * a**4).sqrt(analytic=analytic)


def angle(h, b, m):
    a = 1 / (1 + epoch(b, m))
    dm = acb.integral(
        lambda x, analytic: integrand(x, h, m, analytic),
        a.sqrt(),
        1,
        rel_tol=A("1e-17"),
        abs_tol=A("1e-17"),
    ).real
    return sound(a, b, m) / dm


@lru_cache(None)
def corner_residual(h, b, m):
    h, b, m = map(number, (h, b, m))
    result = linear(h, b, m) - angle(h, b, m)
    if not result.is_finite():
        raise ArithmeticError("uncertified corner")
    return result


def linear(hh, b, m):
    return (
        A("0.01041037")
        + A("0.00299418") * (hh - A("0.672512"))
        - A("0.03771543") * (b - A("0.02223208"))
        + A("0.01060092") * (m - A("0.14207901"))
    )


def curvature(box):
    bounds = [number(lo).union(number(hi)) for lo, hi in box]
    result = []
    for direction in range(3):
        h, b, m = [
            arb_series([value, int(i == direction)], prec=3) for i, value in enumerate(bounds)
        ]
        a_star = 1 / (1 + epoch(b, m))
        x0 = a_star.sqrt()
        vacuum = h * h - m - LIGHT - MASS_TODAY
        k = 3 * b / (4 * GAMMA)
        rs = dm = 0
        for j in range(64):
            u = (A(j) / 64).union(A(j + 1) / 64)
            a = a_star * u
            rs += a_star / (3 * (1 + k * a) * (RAD + m * a)).sqrt()
            x = x0 + (1 - x0) * u
            a = x * x
            nu = (ONE**2 + (MASS * a) ** 2).sqrt()
            dm += 2 * (1 - x0) * x / (LIGHT + nu + m * a + vacuum * a**4).sqrt()
        # The common Riemann cell width cancels in the ratio. The second
        # Taylor coefficient encloses half the directional second derivative.
        coeff = (rs / dm)[2]
        if not coeff.is_finite():
            raise ArithmeticError("uncertified curvature")
        result.append(coeff.abs_upper())
    return result


def bisect(box, i):
    lo, hi = box[i]
    mid = (lo + hi) / 2
    return [box[:i] + (pair,) + box[i + 1 :] for pair in ((lo, mid), (mid, hi))]


def prove(box, limit, derivatives=None, depth=0):
    if depth < 4:
        axis = (2, 0, 1, 2)[depth]
    else:
        if derivatives is None:
            derivatives = curvature(box)
        errors = [bound * number((hi - lo) / 2) ** 2 for (lo, hi), bound in zip(box, derivatives)]
        corners = max(corner_residual(*point).abs_upper() for point in product(*box))
        if corners + sum(errors) < limit:
            return 1
        if depth >= 40:
            raise ArithmeticError(f"unable to certify {box}")
        axis = max(range(3), key=lambda i: float(errors[i]))
    return sum(prove(child, limit, derivatives, depth + 1) for child in bisect(box, axis))


def check_cmb_boundary():
    # With b and m fixed at the archived means, the joint quadratic uses
    # the Schur complement of their 2x2 covariance.
    a, c1, c2, bb, bm, mm = map(
        A,
        [
            "6.6209942e-12",
            "1.24442058e-10",
            "-1.19287532e-09",
            "2.13441666e-08",
            "-9.40008323e-08",
            "1.48841714e-06",
        ],
    )
    variance = a - (mm * c1**2 - 2 * bm * c1 * c2 + bb * c2**2) / (bb * mm - bm**2)
    b, m, mean = map(A, [".02223208", ".14207901", ".01041027"])
    for value, linear_pass in [(".67013", True), (".67484", False)]:
        h = A(value)
        chi_linear = (linear(h, b, m) - mean) ** 2 / variance
        chi_t1 = (angle(h, b, m) - mean) ** 2 / variance
        passes, fails = (chi_linear, chi_t1) if linear_pass else (chi_t1, chi_linear)
        if not (passes < 9 and fails > 9):
            raise ArithmeticError(f"budget crossing failed at h={h}")
        print("h =", value, "CMB chi² (linear, T1):", chi_linear, chi_t1)


if __name__ == "__main__":
    check_cmb_boundary()
    box = ((F(".6"), F(".8")), (F(".0214"), F(".0234")), (F(".13"), F(".15")))
    corner = corner_residual(box[0][1], box[1][1], box[2][0])
    if not corner > A("0.000021447"):
        raise ArithmeticError(f"corner lower bound failed: {corner}")
    print("signed corner residual (h=.8, b=.0234, bc=.13):", corner)
    print("continuous box cover:", prove(box, A("0.0000215")), "cells; |error| < 0.0000215")
