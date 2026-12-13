"""One-intercept GLS over exact rational inputs, with an interval for the step."""

from copy import copy
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import lcm

import numpy as np

M_B = F("-19.408")


def brightening(x):
    """Bracket 11.25 log10(1+x) using the correctly rounded decimal logarithm."""
    if not 0 <= F(x) <= F("0.15"):
        raise ValueError("outside the assumed response range")
    if F(x) == 0:
        return F(0), F(0)
    with localcontext() as ctx:
        ctx.prec = 60
        base = 1 + Decimal(x)
        if F(base) != 1 + F(x):
            raise ValueError("rounded logarithm argument")
        y = base.log10()
        return F("11.25") * F(y.next_minus()), F("11.25") * F(y.next_plus())


def integers(values):
    q = np.asarray(values, dtype=object)
    scale = lcm(*(x.denominator for x in q.flat))
    return np.array([int(x * scale) for x in q.flat], dtype=object).reshape(
        q.shape
    ), scale


def adjugate(matrix):
    """Border leading blocks. Check every positive pivot and the final inverse."""
    if matrix.ndim != 2 or not len(matrix) or not np.array_equal(matrix, matrix.T):
        raise ValueError("expected a nonempty symmetric matrix")
    adj = np.zeros_like(matrix)
    det = 1
    for i in range(len(adj)):
        block = adj[:i, :i]
        col = matrix[:i, i]
        z = block @ col
        pivot = matrix[i, i] * det - (col @ z if i else 0)
        if pivot <= 0:
            raise ValueError("covariance is not positive definite")
        block[:] = (pivot * block + np.outer(z, z)) // det
        adj[:i, i] = adj[i, :i] = -z
        adj[i, i] = det
        det = pivot
    if not np.array_equal(matrix @ adj, det * np.eye(len(adj), dtype=object)):
        raise ValueError("invalid inverse")
    return adj, det


@dataclass(frozen=True)
class Scores:
    mean: tuple
    profile: tuple
    fixed: tuple


@dataclass(frozen=True)
class Response:
    mean: F
    weight: F
    variance: F
    null: F
    linear: F
    curvature: F

    def change(self, step):
        # Q(a) - Q(0) = a² d' P d - 2a d' P y for a nonnegative step.
        lo, hi = step
        if not 0 <= lo <= hi or self.curvature < 0:
            raise ValueError("invalid step or metric")
        left, right = sorted((-2 * lo * self.linear, -2 * hi * self.linear))
        return left + lo**2 * self.curvature, right + hi**2 * self.curvature

    def scores(self, step):
        lo, hi = step
        mean = tuple(
            sorted((self.mean - self.weight * lo, self.mean - self.weight * hi))
        )
        profile = tuple(self.null + r for r in self.change(step))
        penalty = sorted((m - M_B) ** 2 / self.variance for m in mean)
        if mean[0] <= M_B <= mean[1]:
            penalty[0] = F(0)
        fixed = tuple(q + extra for q, extra in zip(profile, penalty, strict=True))
        return Scores(mean, profile, fixed)


class Metric:
    """V = A/scale with integer A. P removes the one design column u."""

    def __init__(self, cov, design=None):
        self.matrix, self.scale = integers(cov)
        adj, det = adjugate(self.matrix)
        u = np.asarray([1] * len(adj) if design is None else design, dtype=object)
        self.numerator = adj @ u
        self.total = u @ self.numerator
        if self.total <= 0:
            raise ValueError("empty design")
        self.variance = F(det, self.scale * self.total)
        # Each numerator is a sum of two-row minors of adj(A).
        # Divide by det(A) exactly, keeping one denominator for all entries of P.
        raw = adj * self.total - np.outer(self.numerator, self.numerator)
        self.projected = raw // det
        if not np.array_equal(self.projected * det, raw) or np.any(self.projected @ u):
            raise ValueError("invalid intercept projection")

    def permuted(self, indices):
        if sorted(indices) != list(range(len(self.numerator))):
            raise ValueError("expected a permutation of all rows")
        result = copy(self)
        result.matrix = self.matrix[np.ix_(indices, indices)]
        result.projected = self.projected[np.ix_(indices, indices)]
        result.numerator = self.numerator[indices]
        return result

    def response(self, y, mask):
        v, scale = integers(y)
        d = np.asarray(mask, dtype=object)
        p = self.projected @ d
        return Response(
            F(self.numerator @ v, self.total * scale),
            F(self.numerator @ d, self.total),
            self.variance,
            F(self.scale * (v @ (self.projected @ v)), self.total * scale**2),
            F(self.scale * (v @ p), self.total * scale),
            F(self.scale * (d @ p), self.total),
        )
