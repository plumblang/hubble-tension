"""Positive weights for a fixed 515-star comparison, verified over the rationals."""

from collections import Counter
from fractions import Fraction as F
import math

import numpy as np
from scipy.optimize import minimize

import coincidence as c
from geometric import CONTROL, PANEL


GROUPS = PANEL + tuple(sorted(CONTROL))
PERCENT = (3, 22, 3, 20, 7, 22, 9, 8, 6, 20, 80)
UNIT = 1 << c.BITS
CAP = F(1, 30)
COUNTS = (28, 18, 22, 54, 251, 21, 33, 16, 33, 9, 30)
require = c.require


def system(panel):
    stars = [
        (i, GROUPS.index(h), p, k, z)
        for i, (h, p, k, z) in sorted(panel.rows.items())
        if h in GROUPS
    ]
    counts = Counter(r[1] for r in stars)
    require(
        tuple(counts[j] for j in range(len(GROUPS))) == COUNTS, "changed host counts"
    )
    require(sum(PERCENT[:9]) == sum(PERCENT[9:]) == 100, "host shares")
    a = np.array(
        [
            [int(g == j) for j in range(11)]
            + [(1 if g < 9 else -1) * x for x in (p, k, z)]
            for _, g, p, k, z in stars
        ],
        dtype=object,
    ).T
    b = np.array([F(n, 100) for n in PERCENT] + [F(0)] * 3, dtype=object)
    lower = np.array([b[g] / (20 * counts[g]) for _, g, *_ in stars], dtype=object)
    return stars, a, b, lower


def proposal(a, b, low, cap=CAP):
    matrix = np.asarray(a, float)
    scale = np.array([UNIT, 100, UNIT])
    matrix[-3:] /= scale[:, None]
    target = np.array(b, float)
    target[-3:] /= scale
    floor = np.asarray(low, float)
    high = float(cap)

    def dual(theta):
        x = matrix.T @ theta
        primal = np.clip(x, floor, high)
        return (primal @ (x - primal / 2) - theta @ target, matrix @ primal - target)

    price = minimize(
        dual,
        np.zeros(len(b)),
        method="BFGS",
        jac=True,
        options={"gtol": 1e-12, "maxiter": 500},
    ).x
    x = matrix.T @ price
    return x <= floor, x >= high


def recover(a, b, low, left, right, cap=CAP):
    require(
        a.shape == (14, 515) and left.shape == right.shape == low.shape == (515,),
        "wrong dimensions",
    )
    require(
        not np.any(left & right) and min(low) > 0 and max(low) < cap,
        "invalid active set",
    )
    free = ~(left | right)
    af = a[:, free]
    residual = b - a[:, left] @ low[left] - cap * a[:, right].sum(axis=1)
    price = c.exact_solve(af @ af.T, residual)
    x = a.T @ price
    values = np.array(
        [min(cap, max(q, w)) for q, w in zip(x, low, strict=True)], dtype=object
    )
    require(all(a @ values == b), "uncertified weights")
    require(
        all((x <= low) == left) and all((x >= cap) == right), "uncertified multipliers"
    )
    return values, price


def design(panel):
    stars, a, b, low = system(panel)
    weights, _ = recover(a, b, low, *proposal(a, b, low))
    require(sum(weights) == 2 and len(weights) == 515, "wrong normalization")
    require(
        F("0.22900276") ** 2 < weights @ weights < F("0.22900277") ** 2,
        "wrong variance",
    )
    den = math.lcm(*(x.denominator for x in weights))
    rows = []
    for (i, g, p, k, z), w in zip(stars, weights, strict=True):
        numerator = int(w * den)
        require(numerator > 0 and F(numerator, den) == w, "wrong weight")
        rows.append([f"r{i}", i, g + 1, 1 if g < 9 else -1, p, k, z, numerator, den])
    return rows, den
