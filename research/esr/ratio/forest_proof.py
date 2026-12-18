"""Bound the single-bin forest implication for flat pressureless matter plus Lambda."""

from math import ceil, floor

import numpy as np

from forest_ratio import FLEX, cases, invert, rate
from ratio_proof import claim
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

ALGEBRA = """-- Conditional flat LCDM. E2 = H(z)^2/H0^2, w is the matter fraction.
-- Positive square root. Same redshift and angular transfer as forest_limits.
-- Forward distance uses the continuous integral. The proof checks the signs at
-- the endpoints. The monotone-integral implication is explained in METHODS.
def hi = 2.33
def c3(t) = (1+t)^3 - 1
def e2(w,t) = 1 + w*c3(t)
def R2(w) = e2(w,0.7) / e2(w,1.5)
def inv_m(r) = (1-r^2) / (r^2*c3(1.5)-c3(0.7))
def measured(w) = integral(t in range(0,hi), sqrt(e2(w,hi)/e2(w,t)))

claim positive: forall w in [0,1], forall t in [0,2.33], e2(w,t) > 0
  expect conditional_result
  by interval_enclosure
claim ordering: forall w in [0,1], forall v in [0,1], forall t in [0,2.33],
  e2(v,hi)*e2(w,t)-e2(w,hi)*e2(v,t) ==
    (v-w)*(hi-t)*((1+hi)^2+(1+t)*(1+hi)+(1+t)^2)
  expect conditional_result
  by exact_symbolic
claim decreasing: forall w in [0,1], forall v in [0,1],
  e2(w,0.7)*e2(v,1.5)-e2(v,0.7)*e2(w,1.5) == (v-w)*(c3(1.5)-c3(0.7))
  expect conditional_result
  by exact_symbolic
claim recover: forall r in [0.56,0.8], R2(inv_m(r)) == r^2
  expect conditional_result
  by exact_symbolic
"""


def source(args):
    text = ALGEBRA
    for d in cases(args):
        lo, hi = d.bounds(3)
        if len(d.y) == 1:
            # Use the printed rounded half-width directly for the proof.
            y, s = lit(d.y[0]), lit(np.sqrt(d.cov[0, 0]))
            rule = f"(({y}-f)^2 - 9*{s}^2)"
            centre = y
        else:
            x, y = map(lit, d.y)
            a, b = map(lit, np.diag(d.cov))
            cov = f"(-sqrt({a}*{b}))" if d.worst else f"({lit(d.cov[0, 1])})"
            rule = f"(({x}-{y}*f)^2 - 9*({a}+{b}*f^2-2*f*{cov}))"
            centre = f"({x}/{y})"
            text += claim(d.name + "_leading", f"{y}^2 - 9*{b} > 0")
        text += f"def {d.name}_residual(f) = {rule}\n"
        for name, x, sign, rounding in [
            ("ceiling", lo, "<", ceil),
            ("floor", hi, ">", floor),
        ]:
            key = d.name + "_" + name
            bound = rounding(rate(invert(x)) * 1e6) / 1e6
            # Move away from an exact decimal endpoint towards the exterior.
            witness = x + (-1 if name == "ceiling" else 1) * 1e-9
            text += f"def {key}_omega = inv_m({lit(bound)})\n"
            text += claim(
                key + "_criterion",
                f"0 < {key}_omega and {key}_omega < 1 and {lit(witness)} {sign} {centre} and {d.name}_residual({lit(witness)}) > 0",
            )
            text += claim(
                key + "_integral",
                f"measured({key}_omega) {sign} {lit(witness)}",
                "certified_quadrature",
            )
    for label, side in [("low", "> 4.351754"), ("high", "< 4.351756")]:
        text += claim(
            "quintic_level_" + label,
            f"measured(inv_m({lit(FLEX)})) {side}",
            "certified_quadrature",
        )
    text += claim("nonoverlap", f"{lit(FLEX)} - 3*0.003075 > 0.642892")
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "forest.plumb", source(args), "forest_checks.csv")
