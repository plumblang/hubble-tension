"""Certify the matter limit, scalar signs and single-amplitude compatibility."""

from fractions import Fraction as F

import numpy as np
from scipy.stats import chi2

from growth_intersection import CUTS
from matter_limit import DATA, GRID, reduce
from ratio_proof import claim
from regular import amplitude
from releases import options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Formal dust limit, no radiation. u=sqrt(a), S=w+(1-w)*u^6,
-- y=sqrt(S), L=1+2 b integral from u to 1 of 1/y, L'= -2b/y.
-- B=E^2*a^3. The total enthalpy per x^3 is C=B-u B'/6.
def B(S,L) = S*L^4
def C(u,w,b,L,y) = w*L^4+4*b*u*y*L^3/3
def horizon(w) = integral(u in range(0,1),2/sqrt(w+(1-w)*u^6))
def limit(w,b) = 1+b*horizon(w)
def matter(w,b) = w*limit(w,b)^4
claim pressure:
    forall u in [0,1], forall w in [0.2,0.95], forall b in [-0.25,0],
    forall L in [0.4,1], forall S in [0.2,1], forall y in [0.4,1],
      B(w+(1-w)*u^6,L)-u*(6*(1-w)*u^5*deriv(S,B(S,L))
      -2*b*deriv(L,B(y^2,L))/y)/6==C(u,w,b,L,y)
  expect conditional_result
  by exact_symbolic
claim kinetic:
    forall u in [0,1], forall w in [0.2,0.95], forall b in [-0.25,0],
    forall L in [0.4,1], forall H in [0.4,1], forall y in [0.4,1],
      C(u,w,b,L,y)-w*H^4==
      w*(L-H)*(1+H/L+(H/L)^2+(H/L)^3)*L^3+4*b*u*y*L^3/3
  expect conditional_result
  by exact_symbolic
-- H=L(0) here. H/L>=0.9 on the two selected negative-b trajectories.
-- L-H >= -2 b u/y by monotonicity of S. Thus the bracket is enough.
claim sign:
    forall w in [0.33,0.34], forall r in [0.9,1], forall S in [0.33,1],
      2*w*(1+r+r^2+r^3) - 4*S/3 > 0
  expect conditional_result
  by interval_enclosure
-- External growth integrations and Cholesky transforms. A fit is a single
-- positive sigma8 satisfying each ellipsoid, with no independence assumption.
-- A failed pair has costs above the cuts at the separating sigma8. The
-- quasar cost has negative slope there, the velocity cost positive slope.
"""


def squared(k, v, c):
    values = [f"(({lit(y)})*s+({lit(z)}))^2" for y, z in zip(v, c, strict=True)]
    return f"def {k}(s) = {tree(values)}\n"


def connection(tag, labels, tests, ray, cuts):
    result, low, high, left, right = amplitude(tests, ray, cuts)
    if low == "" or high == "":
        raise ValueError("empty ellipsoid")
    mid = F(str((low + high) / 2))
    s = lit(mid)
    if result == "inside":
        conditions = [f"{s}>0"] + [f"{labels[k]}({s}) < {lit(cuts[k])}" for k in tests]
        return claim("shared_" + tag, " and\n    ".join(conditions), "exact_rational")
    conditions = []
    for k, sign in [(left, "<"), (right, ">")]:
        v = labels[k]
        conditions.extend(
            [
                f"{v}({s})>{lit(cuts[k])}",
                f"{v}({s}+1)-{v}({s}-1){sign}0",
            ]
        )
    return claim("separate_" + tag, " and\n    ".join(conditions), "exact_rational")


def source(a):
    text = HEADER
    for s, t, _A, d, I, L, _age, _err, _diff, path, _norm, _q, ray, blocks in reduce(a):
        _, w, b = t
        for name, val, at in [
            ("horizon", I, lit(w)),
            ("limit", L, f"{lit(w)},{lit(b)}"),
            ("matter", d, f"{lit(w)},{lit(b)}"),
        ]:
            term = f"{name}({at})"
            for tag, condition in [
                ("lo", f"{term}>{lit(val - 1e-9)}"),
                ("hi", f"{term}<{lit(val + 1e-9)}"),
            ]:
                text += claim(f"{name}_{s}_{tag}", condition, "certified_quadrature")
        if b < 0:
            text += claim(
                "branch_" + s,
                f"{lit(w)}>0.33 and {lit(w)}<0.34 and {lit(L - 1e-9)}>0.9 and {lit(b)}<0",
                "exact_rational",
            )
        labels = {k: f"cost_{s}_{k}" for k in blocks}
        costs = {k: g[:, :2] @ ray for k, g in blocks.items()}
        for k, g in blocks.items():
            text += squared(labels[k], costs[k], g[:, 2])
        for rule in ("nominal", "wide", "omit_said", "omit_qso"):
            tests = {k: g for k, g in blocks.items() if rule != "omit_" + k}
            cuts = (
                CUTS
                if rule != "wide"
                else {k: chi2.isf(0.0027 / 6, len(g)) for k, g in tests.items()}
            )
            text += connection(s + "_" + rule, labels, tests, ray, cuts)
        for key, _, _, _, z, y, lo, hi, width, *_ in DATA:
            if not key.startswith("stiskalek_"):
                continue
            if lo != hi or width:
                raise ValueError("asymmetric data")
            G = path[np.searchsorted(GRID, z), 2]
            tests = {k: g for k, g in blocks.items() if k not in {"said", "desi"}}
            tests[key] = np.array([[G / lo / ray[0], 0.0, -y / lo]])
            labels[key] = "cost_" + s + "_" + key
            costs[key] = tests[key][:, :2] @ ray
            text += squared(labels[key], costs[key], tests[key][:, 2])
            cuts = dict(CUTS)
            cuts[key] = cuts["said"]
            text += connection(s + "_" + key, labels, tests, ray, cuts)
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "matter.plumb", source(args), "matter_checks.csv")
