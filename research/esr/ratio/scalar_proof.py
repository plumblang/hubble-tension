"""Plumb identities and domain checks for E=1+a(x²-1)+b(1-1/x)²."""

import csv
from fractions import Fraction as F

from numpy.polynomial import Polynomial

from completion import polynomials
from ratio_proof import claim
from releases import options

# isort: split
from render import literal
from resolution import extra, positive, proof


def content(row):
    name = row["completion"]
    a, b, d = [F(row[k]) for k in ("a", "b", "dust")]
    # The lower bound for the first fit is stronger than its chosen 0.25.
    f = F("0.2936") if name == "dust025" else d
    P, Q = polynomials(a, b, Polynomial([F(1), F(5, 2)]))
    x = Polynomial([F(1), F(5, 2)])
    num = 4 * P * Q - 3 * f * x**7
    text = f"""
def a_{name} = {literal(a)}
def b_{name} = {literal(b)}
def p_{name}(x) = a_{name}*x^4 + (1-a_{name}+b_{name})*x^2 - 2*b_{name}*x + b_{name}
def q_{name}(x) = a_{name}*x^4 + b_{name}*(x-1)
def e_{name}(x) = 1 + a_{name}*(x^2-1) + b_{name}*(1-1/x)^2
def speed_{name}(x,d) = x*deriv(x,e_{name}(x)^2)/3 - d*x^3
def density_{name}(x,d) = e_{name}(x)^2 - d*x^3
def certificate_{name}(u) = 4*p_{name}(1+2.5*u)*q_{name}(1+2.5*u) - 3*{literal(f)}*(1+2.5*u)^7
"""
    text += claim(
        "kinematic_" + name,
        f"""forall x in [1,3.5],
    e_{name}(x)*x^2 == p_{name}(x)
    and x^3*deriv(x,e_{name}(x)) == 2*q_{name}(x)""",
        "exact_symbolic",
    )
    text += claim(
        "continuity_" + name,
        f"""forall x in [1,3.5], forall d in [0,1],
    x*deriv(x,density_{name}(x,d)) == 3*speed_{name}(x,d)
    and 3*x^4*speed_{name}(x,d) == 4*p_{name}(x)*q_{name}(x)-3*d*x^7""",
        "exact_symbolic",
    )
    if name == "dust025":
        text += claim(
            "failure_at_030",
            """4*p_dust025(2.11)*q_dust025(2.11) < 3*0.2937*2.11^7
    and 4*p_dust025(2.24)*q_dust025(2.24) - 3*0.30*2.24^7 < -0.06*3*2.24^4""",
            "exact_rational",
        )
    for n in (1, 2, 4, 8, 16, 32, 64):
        try:
            return text + positive("certificate_" + name, list(num.coef), n)
        except ValueError:
            continue
    raise ValueError("positive kinetic certificate")


def run(args):
    with (args.out / "matter.csv").open() as src:
        rows = {r["completion"]: r for r in csv.DictReader(src)}
    text = """-- x=1+z, u=z/2.5. Condition on flat GR and conserved dust d.
-- density denotes the remaining effective density F-d*x^3
-- and speed is the squared scalar speed, in present critical-density units.
"""
    text += """-- The two sparse p=0 histories have E=x/P with u=ln(x)/ln(3.5).
def sparse_ten(u,a,b) = 1 + 120*(a-1)*u^7*(1-u)^3 + 10*(b-1)*u^9*(1-u)
def sparse_twelve(u,a,b) = 1 + 495*(a-1)*u^8*(1-u)^4 + 12*(b-1)*u^11*(1-u)
"""
    text += claim(
        "fixed_endpoints",
        """forall a in [0.02,50], forall b in [0.02,50],
    sparse_ten(0,a,b) == 1 and sparse_ten(1,a,b) == 1
    and sparse_twelve(0,a,b) == 1 and sparse_twelve(1,a,b) == 1""",
        "exact_symbolic",
    )
    text += claim(
        "sparse_density",
        """3.5^2 - 0.3*3.5^3 < 0
    and (3.5^2-1)/(3.5^3-1) == 18/67""",
        "exact_rational",
    )
    text += claim(
        "sparse_kinetic_obstruction",
        """forall d in [0,1],
    3.5^2 - d*3.5^3 - (1-d) == (3.5^3-1)*(18/67-d)""",
        "exact_symbolic",
    )
    text += "".join(content(rows[k]) for k in ("dust025", "dust030_refit"))
    proof(args, "canonical.plumb", text, "canonical.csv")


if __name__ == "__main__":
    run(options(extra))
