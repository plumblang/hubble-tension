"""Conditional kinetic bounds on a full lens-equivalent family in flat GR."""

from itertools import pairwise

from pair_verify import points
from ratio_proof import claim
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Positive H in flat GR, conserved dust with density d today in units
-- of the present critical density. A canonical remainder requires
-- J/x^3=cap-d >=0. The seed fraction w need not equal d.
-- x=1+z. Maps and angular observables use the same flat geometry.
def base(x,w) = 1+w*(x^3-1)
def r(z,w) = 1/sqrt(base(1+z,w))
def chi(z,w) = integral(t in range(0,z),r(t,w))
def cap(x,w,b,u) = w*(1+b*u)^4+4*b*sqrt(base(x,w))*(1+b*u)^3/(3*x^2)
def kinetic(z,w,b) = cap(1+z,w,b,chi(z,w))
def k(w,R) = sqrt(R*r(0.7,w)/r(1.5,w))
def gap(w,R) = k(w,R)*chi(1.5,w)-chi(0.7,w)
def edge(w,R) = (1-k(w,R))/gap(w,R)
def angle(w,b) = let u = chi(2.33,w) in u*(1+b*u)/r(2.33,w)

-- Conditional calculus. y=sqrt(S), L=1+b I, dI/dx=1/y.
def calc_x(x,w,b,L,y) = 3*w*x^2*L^4+4*b*y*L^3
def ceiling(x,w,b,L,y) = w*L^4+4*b*y*L^3/(3*x^2)
def map_energy(S,L) = S*L^4
claim chain_rule: forall x in [1,3.81], forall w in [0.01,0.95], forall b in [-0.25,0.25],
   forall L in [0.2975,1.7025], forall y in [1,8], forall S in [1,64],
   3*w*x^2*deriv(S,map_energy(S,L))+b*deriv(L,map_energy(y^2,L))/y==calc_x(x,w,b,L,y)
   expect conditional_result
   by exact_symbolic
claim identity: forall x in [1,3.81], forall w in [0.01,0.95], forall b in [-0.25,0.25],
   forall L in [0.2975,1.7025], forall y in [1,8],
   3*x^2*ceiling(x,w,b,L,y)==calc_x(x,w,b,L,y)
   expect conditional_result
   by exact_symbolic
claim kinetic_slope: forall x in [1,3.81], forall w in [0.01,0.95], forall b in [-0.25,0.25],
   forall u in [0,2.81], forall y in [1,8],
   3*x^2*deriv(b,ceiling(x,w,b,1+b*u,y))
    == 4*(1+b*u)^2*(y*(1+4*b*u)+3*w*u*(1+b*u)*x^2)
   expect conditional_result
   by exact_symbolic
-- At z=.7, the signed factor 1+4*b*u is strictly positive.
claim low_slope: forall b in [-0.25,0.25], forall u in [0,0.7],
   1+4*b*u > 0
   expect conditional_result
   by interval_enclosure
-- At z=2.81, use x^2/sqrt(S)>=sqrt(x) and chi<=2.
claim high_slope: forall u in [0,2],
   1+(-1+3*0.33*0.5*sqrt(3.81))*u>0
   expect conditional_result
   by interval_enclosure
-- At high w the logarithmic derivative of V=x r/(1+b chi)
-- is negative at and below V=1. The barrier argument is external.
claim drift: forall m in [0.848,1], forall v in [0,1], forall b in [-0.25,0.25],
   1-1.5*m-b*v<0
   expect conditional_result
   by interval_enclosure
"""


def source(out):
    text = HEADER

    def cells(name, grid, expression):
        nonlocal text
        for i, (lo, hi) in enumerate(pairwise(grid)):
            text += claim(
                f"{name}_{i}",
                f"forall w in [{lo},{hi}], {expression}",
                "certified_quadrature",
            )

    first = [
        0.05,
        0.056,
        0.063,
        0.072,
        0.084,
        0.10,
        0.12,
        0.145,
        0.175,
        0.21,
        0.25,
        0.28,
        0.30,
        0.315,
        0.33,
    ]
    mid = [0.33, 0.35, 0.38, 0.42, 0.47, 0.53, 0.59, 0.65]
    last = [0.65, 0.70, 0.75, 0.79, 0.82, 0.835, 0.842, 0.848]
    top = [0.848, 0.86, 0.88, 0.91, 0.935, 0.95]
    cells("cap_low", [0.01, 0.02, 0.03, 0.04, 0.045, 0.05], "kinetic(0.7,w,0.25)<0.3")
    cells("gap", first + mid[1:] + last[1:] + top[1:], "gap(w,0.64)>0")
    cells("length", [0.33, 0.43, 0.59, 0.75, 0.95], "chi(2.81,w)<2")
    cells("mid", first, "kinetic(0.7,w,edge(w,0.64))<0.30")
    cells("early", mid, "kinetic(2.81,w,edge(w,0.64))<0.30")
    text += """-- For R>=0.64105, add the following test on the remainder.
-- The within-DES contrast requires some q below -0.10
-- as checked separately in the transition project.
"""
    cells("later", last, "kinetic(2.81,w,edge(w,0.64105))<0.30")
    cells("candle", top, "kinetic(2.81,w,(0.9-1.5*w)/2)<0.30")
    text += """-- Alternative for R>=0.64. Require F(2.33) >= 4.434
-- from 4.572 +/- 0.046 at three reported errors.
"""
    text += claim("budget", "4.572-3*0.046==4.434", "exact_symbolic")
    cells(
        "forest",
        [0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.93, 0.95],
        "angle(w,edge(w,0.64))<4.434",
    )

    for _, s, k, t, A in points(out):
        if not s.startswith("both_"):
            continue
        suffix = s.removeprefix("both_")
        low, high = (
            ("0.30069", "0.30070") if suffix == "low" else ("0.27566", "0.27567")
        )
        w, b = map(lit, t[1:])
        v = f"{w},({b})"
        for i, (a, h) in enumerate(
            pairwise(
                [0, 0.1, 0.22, 0.4, 0.7, 1, 1.35, 1.7, 2, 2.3, 2.55, 2.7, 2.78, 2.81]
            )
        ):
            text += claim(
                f"lower_{suffix}_{i}",
                f"forall z in [{a},{h}], kinetic(z,{v})>{low}",
                "certified_quadrature",
            )
        text += claim(
            f"upper_{suffix}", f"kinetic(2.81,{v})<{high}", "certified_quadrature"
        )
        text += claim(
            f"adiabatic_{suffix}",
            f"kinetic(2.81,{v})<kinetic(0.7,{v})",
            "certified_quadrature",
        )
        if suffix == "high":
            text += claim(
                "negative_energy",
                f"base(3.81,{w})*(1+({b})*chi(2.81,{w}))^4<0.30*3.81^3",
                "certified_quadrature",
            )
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "pair_field.plumb", source(a.out), "pair_field_checks.csv")
