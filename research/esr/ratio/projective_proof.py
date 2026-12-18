"""Uniform obstruction on the shear-equivalent family using two survey supports."""

from itertools import pairwise

import numpy as np
from scipy.stats import chi2

from cluster_fit import table
from family import blocks
from joint import Bench
from predictions import TAIL
from ratio_proof import claim
from releases import DH, DM, options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

# A signed combination found from the closest common ray at R=0.6233.
# Moving the 0.706 transverse coefficient inside the separating half-space
# leaves nonzero margins on both the theory and observation sides.
WEIGHTS = (
    -57501,
    -102260,
    -361885,
    -185110,
    -266369,
    80495,
    -30118,
    140306,
    28459,
    36583,
    750912,
    78377,
    -58020,
    -68086,
    65296,
    24895,
    7636,
    45089,
    10249,
    746731,
)
CELLS = (
    0.01,
    0.02,
    0.035,
    0.055,
    0.08,
    0.11,
    0.145,
    0.18,
    0.22,
    0.25,
    0.275,
    0.295,
    0.308,
    0.322,
    0.34,
    0.37,
    0.41,
    0.46,
    0.52,
    0.59,
    0.67,
    0.76,
    0.85,
    0.95,
)
COARSE = (0.01, 0.025, 0.055, 0.105, 0.16, 0.24, 0.34, 0.49, 0.69, 0.95)
BUDGETS = (31.657094, 21.846583)

HEADER = """-- A local family, not an extrapolation before the split forest.
-- Flat geometry. w is the shape of a seed dust + Lambda curve.
-- The transformed history is a new background equation. It has
-- no assigned stress tensor. x is a dimensionless distance H0 D_M/c.
def map_b(x,b) = x/(1+b*x)
claim safe_branch: forall x in [0,2.81], forall b in [-0.25,0.25],
  1+b*x>=0.2975
  expect conditional_result
  by interval_enclosure
claim derivative: forall x in [0,2.81], forall b in [-0.25,0.25],
  (1+b*x)^2*deriv(x,map_b(x,b)) == 1
  expect conditional_result
  by exact_symbolic
claim source_ratio: forall x in [0,2.81], forall y in [0.000001,2.81],
    forall b in [-0.25,0.25],
    (1+b*x)*(1-map_b(x,b)/map_b(y,b)) == 1-x/y
  expect conditional_result
  by exact_symbolic
claim composition: forall x in [0,2.81], forall b in [-0.25,0.25], forall t in [0,1],
   map_b(map_b(x,b),t) == map_b(x,b+t)
  expect conditional_result
  by exact_symbolic
claim difference: forall x in [0,3], forall y in [0,3], forall t in [0,1],
    (1+t*y)^2-(1+t*x) == t*(2*y-x)+t^2*y^2
  expect conditional_result
  by exact_symbolic

-- The signed linear contrast uses one arbitrary positive scale A for both
-- overlapping data sets. Never combine their log likelihoods. Below are
-- the separate lower supports, for budgets rounded outwards. The Gaussian
-- approximation, row reduction, common ruler and transfer rules are premises.
def inverse(z,w) = 1/sqrt(1+w*((1+z)^3-1))
def chi(z,w) = integral(t in range(0,z),inverse(t,w))
def k(w) = sqrt(0.6233*inverse(0.7,w)/inverse(1.5,w))
def gap(w) = k(w)*chi(1.5,w)-chi(0.7,w)
def edge(w) = (1-k(w))/gap(w)
def dm(z,w,b) = chi(z,w)/(1+b*chi(z,w))
def dh(z,w,b) = inverse(z,w)/(1+b*chi(z,w))^2
"""


def measurements(b):
    d = b.blocks["official"]
    e = dict(blocks(b))["chain"]
    limit = next(
        float(r["limit"])
        for r in table(b.args.out / "family.csv")
        if r["model"] == "lcdm" and r["data"] == "chain"
    )
    if chi2.isf(TAIL, len(d.z)) > BUDGETS[0] or limit > BUDGETS[1]:
        raise ValueError("changed thresholds")
    # Project out the isotropic row but keep the entire old allowance.
    return d.subset(np.isin(d.role, [DM, DH])), e


def support(d, weights, cut):
    mean = tree(f"({v})*({lit(x)})" for v, x in zip(weights, d.y, strict=True))
    var = tree(
        f"({u * v})*({lit(d.cov[i, j])})"
        for i, u in enumerate(weights)
        for j, v in enumerate(weights)
        if d.cov[i, j]
    )
    return f"(({mean})-1.008*sqrt({lit(cut)}*({var})))"


def source(a):
    groups = measurements(Bench(a))
    text = HEADER
    k = 0
    terms = []
    for j, (d, cut) in enumerate(zip(groups, BUDGETS, strict=True)):
        weights = WEIGHTS[k : k + len(d.y)]
        k += len(d.y)
        for w, r, z in zip(weights, d.role, d.z, strict=True):
            f = "dh" if r == DH else "dm"
            if f == "dh" and ((w > 0 and z < 0.903) or (w < 0 and z > 0.706)):
                raise ValueError("radial signs")
            if f == "dm" and ((w > 0 and z < 1.484) or (w < 0 and z > 1.321)):
                raise ValueError("distance signs")
            terms.append(f"({w})*{f}({lit(z)},w,b)")
        text += f"def min_{j} = {support(d, weights, cut)}\n"
    if k != len(WEIGHTS):
        raise ValueError("different inputs")
    text += claim("observed_side", "min_0 + min_1 > 470")
    for name, v in [("allsky", terms), ("sky_dm", [x for x in terms if "*dm(" in x])]:
        text += f"def {name}(w) = let b = edge(w) in\n  " + "\n  + ".join(v) + "\n"
    for name, grid, expr in [
        ("gapcheck", COARSE, "gap(w)>0"),
        ("safe", COARSE, "edge(w)>-0.25"),
        ("dm_only", COARSE, "sky_dm(w)<0"),
        ("order", COARSE, "2*dm(0.903,w,edge(w))-dm(1.321,w,edge(w))>0"),
        ("shape", CELLS, "allsky(w)<0"),
    ]:
        for j, (lo, hi) in enumerate(pairwise(grid)):
            text += claim(
                name + "_" + str(j),
                f"forall w in [{lo},{hi}], {expr}",
                "certified_quadrature",
            )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "projective.plumb", source(args), "projective_checks.csv")
