"""Tighten one GLS coefficient using a residual bound on a proposed dual solution."""

from fractions import Fraction as F
import math

import numpy as np


def integral(values, exponent):
    return [int(v) for v in np.ldexp(values, exponent)]


def refine(y, x, cov, fit, measures):
    """Use exact binary32 inputs. Proposed weights need no accuracy assumption."""
    ix = fit.indices
    y, x, cov = y[ix], x[ix], cov[np.ix_(ix, ix)]
    for values in (y, x, cov):
        np.testing.assert_array_equal(values.astype(np.float32), values)
    factor = F(measures["spd.m"])
    cost = F(measures["chi2_min"]["hi"])
    estimates = [v for k, v in measures.items() if k.startswith("qhat.")]
    if len(estimates) != x.shape[1] or factor <= 0 or cost < 0:
        raise ValueError("incomplete GLS certificate")
    max_q = max(abs(F(v[side])) for side in ("lo", "hi") for v in estimates)
    # Integer numerators. Every binary32 entry lies on the 2^-149 grid.
    w, h = integral(fit.weight[ix], 96), integral(fit.dual, 96)
    unit = 1 << (149 + 96)
    proposal = F(sum(a * b for a, b in zip(w, integral(y, 149), strict=True)), unit)
    defect = [0] * len(h)
    defect[42] = -unit
    residual = 0
    for i, row in enumerate(cov):
        coeff = integral(x[i], 149)
        for j, v in enumerate(coeff):
            defect[j] += v * w[i]
        value = sum(a * b for a, b in zip(integral(row, 149), w, strict=True))
        value -= sum(a * b for a, b in zip(coeff, h, strict=True))
        # Same binary diagonal scaling as the pinned dense SPD certificate.
        power = -((math.frexp(float(row[i]))[1] - 1) // 2)
        residual += (value << max(0, power)) ** 2
    bias = F(sum(map(abs, defect)), unit) * max_q
    square = F(residual, unit**2) * cost / factor
    radius = F(1, 10**7)
    if bias >= radius or square >= (radius - bias) ** 2:
        raise ValueError("unverified dual precision")
    return proposal - radius, proposal + radius
