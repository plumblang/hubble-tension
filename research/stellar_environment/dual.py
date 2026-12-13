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


def verify_brightening(x, cov, fit, variance_floor):
    """Prove that the least separated alternative brightens every affected star."""
    keep = set(map(int, fit.indices))
    omitted = sorted(set(range(len(x))) - keep)
    if not omitted or max(omitted) >= 2150:
        raise ValueError("the altered rows must be host stars")
    # One retained host star, one M31 star, one SN per host and the seven
    # single-coordinate constraints span the 46 columns. Verify every use.
    ref, m31 = 419, 2593
    sn = [3130 + int(np.flatnonzero(x[3130:3207, j])[0]) for j in range(37)]
    pure = {37: 3213, 38: 3208, 39: 3214, 41: 3212, 43: 3209, 44: 3210, 45: 3211}
    sparse = [{int(j): F(float(row[j])) for j in np.flatnonzero(row)} for row in x]

    def apply(weights):
        result = [F(0)] * 46
        for i, wi in weights.items():
            for j, a in sparse[i].items():
                result[j] += wi * a
        return result

    def represent(target):
        dt = sum(target[:37]) - target[42]
        mix = {ref: dt, m31: target[40]}
        for j, row in enumerate(sn):
            mix[row] = target[j] - dt * sparse[ref].get(j, 0)
        for j, row in pure.items():
            mix[row] = (
                target[j]
                - dt * sparse[ref].get(j, 0)
                - target[40] * sparse[m31].get(j, 0)
            )
        used = {i: w for i, w in mix.items() if w}
        if not set(used) <= keep or apply(used) != target:
            raise ValueError("unverified control row combination")
        return used

    # Repair the proposed weights so X^T u = e exactly. By GLS optimality
    # (u-w_k)^T V (u-w_k) = u^T V u - Var(M_k).
    u = {i: F(float(fit.weight[i])) for i in keep}
    defect = [int(j == 42) - v for j, v in enumerate(apply(u))]
    for i, value in represent(defect).items():
        u[i] += value
    if apply(u) != [int(j == 42) for j in range(46)]:
        raise ValueError("biased variance comparison")
    den = max(v.denominator for v in u.values())
    numerators = [int(u[i] * den) for i in fit.indices]
    if not all(n == u[i] * den for i, n in zip(fit.indices, numerators, strict=True)):
        raise ValueError("non-dyadic weight")
    projected = [
        F(
            sum(
                a * b
                for a, b in zip(
                    integral(row[fit.indices], 149), numerators, strict=True
                )
            ),
            den << 149,
        )
        for row in cov
    ]
    error = sum(v * projected[i] for i, v in u.items()) - variance_floor
    if error < 0:
        raise ValueError("inconsistent variance floor")
    for i in omitted:
        mix = represent(apply({i: F(1)}))
        # beta = e_i minus the matching retained combination. Its product
        # with V w_k equals (V w_k - X h_k)_i because beta^T X = 0.
        beta = {i: F(1), **{j: -v for j, v in mix.items()}}
        centre = sum(v * projected[j] for j, v in beta.items())
        norm2 = sum(
            v * w * F(float(cov[j, k]))
            for j, v in beta.items()
            for k, w in beta.items()
        )
        if norm2 <= 0 or centre <= 0 or centre**2 <= norm2 * error:
            raise ValueError(f"unverified positive response on star {i}")
    return len(omitted)
