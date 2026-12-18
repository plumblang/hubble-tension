"""Certify an alternating continuous approximation, separately from the fit and its cost."""

import csv
from fractions import Fraction as F
from itertools import pairwise
from math import comb

from numpy.polynomial import Polynomial

from ratio_proof import claim
from releases import options

# isort: split
from render import literal
from resolution import extra, positive, proof


def signs(label, coeff, omega, lo, hi, grid):
    u = Polynomial([F(0), F(1)])
    v = Polynomial([F(1), F(-5, 7)])
    P = sum(q * comb(5, j) * u**j * (1 - u) ** (5 - j) for j, q in enumerate(coeff))
    A = (1 - omega) * v**4 + omega * v
    F2 = P**2 * A
    tag = "ref_" + label
    txt = f"""
-- Refit candidate q_j = b_j / b_0, one independent common amplitude b_0.
def v_{tag}(u) = 1-5*u/7
def a_{tag}(u) = (1-{literal(omega)})*v_{tag}(u)^4 + {literal(omega)}*v_{tag}(u)
"""
    terms = [
        f"{literal(q * comb(5, j))}*u^{j}*(1-u)^{5 - j}" for j, q in enumerate(coeff)
    ]
    txt += f"def p_{tag}(u) = " + " +\n    ".join(terms) + "\n"
    txt += f"def f_{tag}(u) = p_{tag}(u)^2 * a_{tag}(u)\n"
    conditions = [
        f"{literal(coeff[0])} > 0",
        f"{literal(lo)} > 0",
        f"{literal(hi)} < 1",
    ]
    conditions += [
        f"0.02 <= {literal(x / coeff[0])} and {literal(x / coeff[0])} <= 50"
        for x in coeff[1:]
    ]
    txt += claim("allowed_" + tag, " and ".join(conditions), "exact_rational")
    if (
        len(grid) != 7
        or grid[0][0] != 0
        or grid[-1][0] != 1
        or any(not a < c or x * y >= 0 for (a, x), (c, y) in pairwise(grid))
    ):
        raise ValueError("alternant")
    tests = []
    for t, e in grid:
        s = ">" if e > 0 else "<"
        threshold = 1 + lo if e > 0 else 1 - lo
        tests.append(f"f_{tag}({literal(t)}) {s} {literal(threshold**2)}")
    txt += claim("alternation_" + tag, " and\n    ".join(tests), "exact_rational")
    nodes = [t for t, _ in grid]
    for side, bound, factor in [("high", (1 + hi) ** 2, -1), ("low", (1 - hi) ** 2, 1)]:
        for j, (a, b) in enumerate(pairwise(nodes)):
            k = f"{side}_{tag}_{j}"
            w = Polynomial([a, b - a])
            # Polynomial.__call__ maps the domain with a floating multiplier.
            composed = sum(v * w**i for i, v in enumerate(F2.coef))
            poly = (composed - bound) * (10**6 * factor)
            if not all(isinstance(v, F) for v in poly.coef):
                raise ValueError("inexact rational composition")
            txt += f"def {k}(u) = ({factor * 10**6})*(f_{tag}({literal(a)}+{literal(b - a)}*u)-{literal(bound)})\n"
            for n in (1, 2, 4, 8):
                try:
                    txt += positive(k, list(poly.coef), n)
                    break
                except ValueError:
                    if n == 8:
                        raise
    return txt


def content(out):
    with (out / "approximation.csv").open() as f:
        rows = list(csv.DictReader(f))
    with (out / "alternation.csv").open() as f:
        grid = list(csv.DictReader(f))
    text = """-- On 0 <= z <= 2.5, u=7z/(5(1+z)), v=1/(1+z).
-- The positive ratio to the dust + Lambda inverse rate, multiplied by b_0,
-- is P(u) sqrt((1-Omega) v^4 + Omega v). Test squared bounds.
-- Between each adjacent pair of alternating points use exact Bernstein
-- identities and strictly positive lower bounds. Alternation gives the
-- opposing bound by counting zeros of a polynomial of degree at most 5.
"""
    for row in rows:
        k = row["fit"]
        if not k.endswith("_des_step_scaled"):
            continue
        nodes = [(F(r["u"]), F(r["relative_error"])) for r in grid if r["fit"] == k]
        text += signs(
            k,
            [F(row["b" + str(j)]) for j in range(6)],
            F(row["omega"]),
            F(row["lower"]),
            F(row["upper"]),
            nodes,
        )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "approximation.plumb", content(args.out), "approximation_proof.csv")
