"""Check signed Gaussian projections and box support without rerunning the conic search."""

from collections import defaultdict

import numpy as np

from cluster_fit import table
from joint import Bench
from ratio_proof import claim
from releases import MODELS, options
from separation import Limits
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- x=A(1,b_1,...), A>0 and b_j in [0.02,50]. Each signed Gaussian
-- direction w contributes w^T y - sqrt(limit w^T C w). A valid solution
-- must obey ALL the requirements. No probability or independence is
-- assigned to the intersection. The original likelihood transfers, the
-- projection onto the numerical distance basis and the additional linear
-- inequalities (AP, candle, volume and profile envelopes) are premises.
-- Check the measurements and covariance in every selected direction,
-- and the support of their combined projected coefficients on the box.
-- Permit another 1e-10 per aggregated coefficient, independent of noise.

-- Stretch requires a*(ln h) < 0.90 to allow q < -0.10 at any z>=0.
-- For h>=40 this puts a < 0.90 / ln(40). Integrate the extremal envelope
-- for H(2.33)/H(z). The monotonicity argument is in METHODS.
def a_max = 0.90/ln(40)
def extremal(t) = exp(ln(40)*(exp(a_max*ln(3.33))-exp(a_max*ln(1+t))))
claim stretch_forest:
  integral(t in range(0,2.33),extremal(t)) < 4.248
  expect conditional_result
  by certified_quadrature
claim stretch_gap: 4.248 < 4.572 - 3*0.046
  expect conditional_result
  by exact_rational
"""


def gaussian(g, w):
    y = g.g.y
    C = g.g.cov
    i = np.flatnonzero(w)
    mean = tree(f"({lit(w[a])})*({lit(y[a])})" for a in i)
    var = tree(
        f"({lit(w[a])})*({lit(w[b])})*({lit(C[a, b])})" for a in i for b in i if C[a, b]
    )
    return f"(({mean}) - ({lit(g.radius)})*sqrt({var}))"


def part(k, limits, directions, conditions, row):
    m = MODELS[k]
    M = limits.matrix(m)
    pres = {}
    by = {g.key: g for g in limits.gaussian}
    lower = []
    slopes = []
    for r in directions:
        name, j = r["block"], int(r["row"])
        s = by[name]
        if name not in pres:
            pres[name] = np.zeros(len(s.index))
        if pres[name][j] != 0 or not float(r["weight"]):
            raise ValueError("duplicate or zero")
        pres[name][j] = float(r["weight"])
    for name, w in pres.items():
        g = by[name]
        lower.append(gaussian(g, w))
        slopes.extend((v, M[j]) for v, j in zip(w, g.index, strict=True) if v)
    extras = {r["key"]: float(r["weight"]) for r in conditions}
    if len(extras) != len(conditions) or any(v <= 0 for v in extras.values()):
        raise ValueError("wrong sign")
    faces = limits.faces(m)
    weights = []
    for _, name, x, y in faces:
        v = extras.get(name, 0.0)
        if v:
            lower.append(f"({lit(v)})*({lit(y)})")
            slopes.append((v, x))
        weights.append(v)
    if not set(extras) <= {r[1] for r in faces}:
        raise ValueError("unknown condition")
    w = {g.key: pres.get(g.key, np.zeros(len(g.index))) for g in limits.gaussian}
    lo, hi, _ = limits.evaluate(m, w, weights)
    if (
        lo <= 0
        or hi >= 0
        or max(abs(float(row[key]) - v) for key, v in [("lower", lo), ("upper", hi)])
        > 1e-7
    ):
        raise ValueError(("gap", k, lo, hi))
    text = claim("positive_" + k, tree(lower) + " > 0")
    terms = []
    for i in range(M.shape[1]):
        name = f"{k}_weight_{i}"
        q = tree(f"({lit(v)})*({lit(x[i])})" for v, x in slopes)
        text += f"def {name} = {q} + 1/10000000000\n"
        terms.append(name if i == 0 else f"{name}*b_{i}")
    params = "".join(f"forall b_{i} in [0.02,50], " for i in range(1, M.shape[1]))
    return text + claim("negative_" + k, params + tree(terms) + " < 0")


def source(b, limits=None, prefix="separation", header=HEADER):
    if limits is None:
        limits = Limits(b)
    out = b.args.out
    rows = table(out / (prefix + ".csv"))
    ds, extra = defaultdict(list), defaultdict(list)
    for name, obj in [("weights", ds), ("faces", extra)]:
        for r in table(out / (prefix + "_" + name + ".csv")):
            obj[r["model"]].append(r)
    if set(ds) != {r["model"] for r in rows} or set(extra) - set(ds):
        raise ValueError("missing family")
    return header + "".join(
        part(r["model"], limits, ds[r["model"]], extra[r["model"]], r) for r in rows
    )


if __name__ == "__main__":
    args = options(extra)
    proof(args, "separation.plumb", source(Bench(args)), "separation_checks.csv")
