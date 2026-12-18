"""Exact feasibility and exclusion certificates for the two initial growth amplitudes."""

from collections import defaultdict
from fractions import Fraction as F

from cluster_fit import table
from ratio_proof import claim
from releases import options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Whitened affine residuals M (D,F,1) from growth_design.csv.
-- The background, mode integration, data reduction, Cholesky factors
-- and the smooth subhorizon limit are premises. Each row uses its
-- own data covariance. Do not multiply overlapping likelihoods.
-- For a negative result every feasible nonnegative pair would imply
-- q <= 0 for the weighted quadratic below. The augmented Gram matrix
-- is positive definite, hence q>0 for every pair. Reconstruct its
-- coefficients by evaluating the degree-two polynomial on six points.
-- The nonnegative coordinates are x,y with D=x+y, F=x/2+3y/2,
-- or directly D,F for the broadened initial conditions.
"""


def case(r):
    return "_".join(r[c] for c in ("stage", "sample", "model", "law"))


def block(name, data):
    terms = [
        f"(({lit(F(r['D']))})*d+({lit(F(r['F']))})*v+({lit(F(r['constant']))}))^2"
        for r in data
    ]
    return f"def {name}(d,v) = {tree(terms)}\n"


def positive(r, rows, cone=None):
    tag = case(r) + "_" + r["choice"]
    d, v = F(r["displacement"]), F(r["velocity"])
    if r["choice"] != "expanded":
        if r["initial"] and abs(d * F(r["initial"]) - v) < F(1, 10**8):
            v = d * F(r["initial"])
        check = f"{lit(d)}>0 and {lit(d)}<=2*{lit(v)} and 2*{lit(v)}<=3*{lit(d)}"
        if cone:
            l, h = map(lit, cone)
            check = f"{lit(d)}>0 and {l}*{lit(d)}<={lit(v)} and {lit(v)}<={h}*{lit(d)}"
    else:
        check = f"{lit(d)}>=0 and {lit(v)}>=0 and {lit(d)}+{lit(v)}>0"
    tests = [
        f"{case(r)}_{p['data']}({lit(d)},{lit(v)}) < {lit(F(p['cut']))}" for p in rows
    ]
    return claim("point_" + tag, " and\n    ".join([check, *tests]), "exact_rational")


def negative(r, rows, cone=None):
    tag = case(r) + "_" + r["choice"]
    coeff = [F(z["weight"]) for z in rows]
    a, b = (F(r[k]) for k in ("tilt1", "tilt2"))
    check = [f"{lit(y)}>=0" for y in [*coeff, a, b]]
    xy = "x,y" if r["choice"] == "expanded" else "x+y,(x+3*y)/2"
    if cone:
        l, h = map(lit, cone)
        xy = f"x+y,{l}*x+{h}*y"
    terms = []
    for p, v in zip(rows, coeff, strict=True):
        den = lit(F(p["cut"]))
        check.append(f"{den}>0")
        if v:
            terms.append(f"({lit(v)})*({case(r)}_{p['data']}({xy})/{den}-1)")
    q = "q_" + tag
    text = f"def {q}(x,y) = {tree(terms)} -2*({lit(a)}*x+{lit(b)}*y)\n"
    c, u, v, h, d, e = (f"{j}_{tag}" for j in "cuvhde")
    text += f"""def {c} = {q}(0,0)
def {u} = ({q}(1,0)+{q}(-1,0))/2-{c}
def {v} = ({q}(0,1)+{q}(0,-1))/2-{c}
def {h} = ({q}(1,1)-{q}(1,0)-{q}(0,1)+{c})/2
def {d} = ({q}(1,0)-{q}(-1,0))/4
def {e} = ({q}(0,1)-{q}(0,-1))/4
"""
    check.extend(
        [
            f"{u}>0",
            f"{u}*{v}>{h}^2",
            f"({u}*{v}-{h}^2)*{c} > {v}*{d}^2+{u}*{e}^2-2*{h}*{d}*{e}",
        ]
    )
    return text + claim("excluded_" + tag, " and\n    ".join(check), "exact_rational")


def source(out, prefix="growth", cones=None):
    matrices, budgets = defaultdict(list), defaultdict(list)
    for r in table(out / f"{prefix}_design.csv"):
        matrices[case(r) + "_" + r["data"]].append(r)
    for r in table(out / f"{prefix}_budgets.csv"):
        budgets[case(r), r["choice"]].append(r)
    text = HEADER.replace("growth_design.csv", prefix + "_design.csv") + "".join(
        block(k, L) for k, L in matrices.items()
    )
    for r in table(out / f"{prefix}_common.csv"):
        v = budgets.pop((case(r), r["choice"]))
        if len(v) != 6 - int(r["choice"].startswith("omit_")):
            raise ValueError("budget count")
        cone = None if cones is None else cones[r["choice"]]
        if r["result"] == "inside":
            text += positive(r, v, cone)
        elif r["result"] == "conflict":
            text += negative(r, v, cone)
        else:
            raise ValueError("no certificate")
    if budgets:
        raise ValueError("missing test")
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "intersection.plumb", source(a.out), "growth_checks.csv")
