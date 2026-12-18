"""Certify positivity/obstruction for the quintics fitted on the two alternative data products."""

import csv
from fractions import Fraction as F
from math import comb

from numpy.polynomial import Polynomial

from ratio_proof import claim
from releases import options

# isort: split
from render import horner, literal
from resolution import extra, positive, proof


def certify(key, coeff):
    for n in (1, 2, 4, 8, 16, 32, 64):
        try:
            return positive(key, coeff, n)
        except ValueError:
            continue
    raise ValueError((key, "Bernstein cover"))


def content(row):
    k = row["case"]
    f = F(row["dust"])
    fixed = k.endswith("_fixed")
    if fixed:
        f = F(".200") if k == "table_fixed" else F(".194")
    u = Polynomial([F(0), F(1)])
    q = [F(1), *[F(row[x]) for x in "abcde"]]
    P = sum(q[j] * comb(5, j) * u**j * (1 - u) ** (5 - j) for j in range(6))
    v = Polynomial([F(1), -F(5, 7)])
    # Polynomial.deriv introduces a binary scale factor even on a rational array.
    dp = Polynomial([j * c for j, c in enumerate(P.coef) if j])
    D = 2 * P - F(7, 5) * v * dp
    S = 2 * D - 3 * f * v * P**3
    if not all(isinstance(c, F) for c in S.coef):
        raise ValueError("lost exact decimal coefficients")
    txt = f"""
def p_{k}(u) = {horner(list(P.coef))}
def r_{k}(u) = v(u)^2*p_{k}(u)
def d_{k}(u) = {horner(list(D.coef))}
def c_{k}(u) = 2*d_{k}(u)-3*{literal(f)}*v(u)*p_{k}(u)^3
"""
    txt += claim(
        "kinematics_" + k,
        f"""forall u in [0,1],
    -1.4*deriv(u,r_{k}(u)) == v(u)*d_{k}(u)""",
        "exact_symbolic",
    )
    if fixed:
        high = "0.2016" if k == "table_fixed" else "0.1943"
        txt += claim(
            "fails_" + k, f"""2*d_{k}(w) < 3*{high}*v(w)*p_{k}(w)^3""", "exact_rational"
        )
    return txt + certify("p_" + k, list(P.coef)) + certify("c_" + k, list(S.coef))


def run(args):
    with (args.out / "quintic_matter.csv").open() as f:
        cases = list(csv.DictReader(f))
    txt = """-- Flat GR, conserved dust d, remaining density in a canonical scalar.
-- x=1+z, u=1.4*(1-1/x), v=1/x, r=H0/H=v^2*P.
-- d_case is the numerator of the logarithmic expansion slope.
-- c_case is 3*v*P^3 times (F_x/(3*x^2) - d), F=(H/H0)^2.
-- Fixed fits test lower bounds on the dust cap, then disprove higher ones at z=0.11.
def v(u) = 1 - 5*u/7
def w = 1.4*(1-1/1.11)
"""
    txt += "".join(content(row) for row in cases)
    proof(args, "field.plumb", txt, "field.csv")


if __name__ == "__main__":
    run(options(extra))
