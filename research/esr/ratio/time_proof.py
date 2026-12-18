"""Check the finite-time coefficients, clock scale and Gaussian contrasts in Plumb."""

from fractions import Fraction as F
from math import ceil, floor

from joint import Bench
from ratio_proof import claim
from releases import options
from time_projection import AGES, FOCUS, match, sd, select, weights
from transition_proof import tree

# isort: split
from observations import K
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Retrospective rate and clock projections. Let U=c/(rd H), x=1+z.
-- Assume 0 <= d ln H / d ln x <= 2, one common ruler, and the transfer
-- of all effective redshifts and covariance as in METHODS.md. Nearest
-- neighbour cells in ln x have geometric-mean boundaries. The formulas
-- below integrate the lower and upper bounds in each cell. The projection
-- uses two-sided 1.96 for the time ratio. Use one-sided 2.242 for each
-- component of the absolute clock constraint. The Gaussian law, quantiles,
-- calculus, covariance extraction and cross-survey transfer are premises.
-- K converts a reciprocal rate in Mpc s/km to Gyr.
"""


def rational(x):
    return F(lit(x))


def coefficients(g):
    X = [1 + rational(z) for z in g.z]
    T = [lit(x) for x in X]
    text = ""
    result = {}
    for key, (l, h) in AGES.items():
        A, B = 1 + rational(l), 1 + rational(h)
        w = weights(g.z, (l, h))
        side = [[F(0)] * len(X) for _ in range(2)]
        for j, x in enumerate(X):
            a = A**2 if j == 0 else max(A**2, x * X[j - 1])
            b = B**2 if j == len(X) - 1 else min(B**2, x * X[j + 1])
            if a >= b:
                if w[:, j].sum() != 0:
                    raise ValueError("empty cell")
                continue
            c = min(max(x * x, a), b)
            for k, (lhs, z) in enumerate(
                [
                    (f"ln({lit(c / a)})/2 + {T[j]}^2*(1/{lit(c)}-1/{lit(b)})/2", 0),
                    (f"ln({lit(b / c)})/2 + {T[j]}^2*(1/{lit(a)}-1/{lit(c)})/2", 1),
                ]
            ):
                e = F((ceil if z else floor)(1.0e9 * w[k, j]), 10**9)
                side[k][j] = e
                op = "<" if z else ">"
                text += claim(
                    f"cell_{key}_{k}_{j}", f"{lhs} {op} {lit(e)} and {lit(e)}>0"
                )
        result[key] = side
    return text, result


def moment(g, v, worst):
    ops = [(i, r) for i, r in enumerate(v) if r]
    value = tree([f"{lit(r)}*({lit(g.y[i])})" for i, r in ops])
    if worst:
        error = tree([f"{lit(abs(r))}*sqrt({lit(g.cov[i, i])})" for i, r in ops])
    else:
        var = tree(
            [
                f"{lit(r * u)}*({lit(g.cov[i, j])})"
                for i, r in ops
                for j, u in ops
                if g.cov[i, j]
            ]
        )
        error = f"sqrt({var})"
    return value, error


def prove_ratio(tag, g, a, b, r, direction, worst, cut):
    v = [direction * (x - y * r) for x, y in zip(a, b, strict=True)]
    x, d = moment(g, v, worst)
    return claim(tag, f"{x} > {cut}*{d}")


def source(b):
    cc = b.study.cc
    g = dict(select(b))[FOCUS]
    text, w = coefficients(g)
    text = HEADER + text
    op, _, factor, uses = match(cc, g, "near")
    raw = [rational(r[-1]) for r in uses]
    weights_exact = [r / sum(raw) for r in raw]
    q = [F(0)] * len(g.z)
    v = [[F(0)] * len(cc.z) for _ in range(2)]
    M = []
    for (i, j, _), weight in zip(uses, weights_exact, strict=True):
        i, j = int(i), int(j)
        X, Y = 1 + rational(cc.z[i]), 1 + rational(g.z[j])
        q[j] += weight * Y
        v[0][i] = weight * max(1, (Y / X) ** 2) / Y
        v[1][i] = weight * min(1, (Y / X) ** 2) / Y
        M.append(Y)
    eta = sum(q) * sum(a / y for a, y in zip(weights_exact, M, strict=True))
    if abs(float(eta) - factor) > 1.0e-13:
        raise ValueError("clock pairing")
    # If r is in [1/M,M], then (M-r)(r-1/M) >= 0 implies
    # r + 1/r <= M + 1/M. Summing with nonnegative weights bounds
    # (sum w_i Y_i)(sum w_i/Y_i) by the same product for the x bins.
    text += claim(
        "clock_factor",
        f"1 <= {lit(eta)} and {lit(eta)} < 1.0206 and {lit(sum(weights_exact))} == 1",
        "exact_rational",
    )
    K0 = rational(K)
    for tag, worst, qcut, tcut in [
        ("reported", False, ("0.192", "0.235"), ("0.503", "0.867")),
        ("any", True, ("0.1818", "0.2478"), ("0.418", "1.123")),
    ]:
        for k, sign in enumerate([1, -1]):
            key = f"{tag}_{k}"
            text += prove_ratio(
                "ratio_" + key,
                g,
                w["high"][k],
                w["low"][1 - k],
                F(qcut[k]),
                sign,
                worst,
                "1.96",
            )
            x, d = moment(cc, v[k], worst)
            a = op[k] @ cc.y + sign * 2.242 * sd(cc, op[k], worst)
            edge = F((ceil if sign > 0 else floor)(a * 1.0e5), 100000)
            text += claim(
                "scale_" + key,
                f"{lit(edge)} > 0 and ({sign})*({lit(edge)}-{x}) > 2.242*{d}",
            )
            level = F(tcut[k]) * edge / K0 / (eta if k else 1)
            text += prove_ratio(
                "high_" + key, g, w["high"][k], q, level, sign, worst, "2.242"
            )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "ages.plumb", source(Bench(args)), "time_checks.csv")
