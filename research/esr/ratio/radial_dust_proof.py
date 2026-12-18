"""Check the radial LP dual exactly and exhibit histories, with no refitting."""

from collections import defaultdict
from fractions import Fraction as Q

import numpy as np

from cluster_fit import table
from radial_dust import Law, physical
from radial_graph_proof import accepted
from radial_network import FIDS, SPEED, inputs
from ratio_proof import claim
from releases import options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Flat GR, conserved dust, nondecreasing residual density, no radiation.
-- One unknown BAO ruler and H0, effective redshifts, same symmetric bands.
-- F=(H/H0)^2 and F0=1 before homogeneous rescaling. The last two variables
-- are (c/(H0*rd))^2/1000 and (100/H0)^2. G v>=0 from the reported bands,
-- F_j-F_i>=d*(x_j^3-x_i^3) and F_j<=F_i*(x_j/x_i)^4.
-- For each linear fractional objective e.v/f.v with f.v>0 check e+wG=u*f
-- and w>=0, implying e.v/f.v <= u. A negative optimum for the largest
-- common slack rules out even zero slack. Generator constructs G. It tests
-- every primal with exact fractions. Selected interiors below check the
-- same rows in Plumb. The expansion and survey transfer laws are premises.
-- Let t=x/x_i, M=d*x_i^3, h=F_i-M. The two extremal continuations give
-- every allowed endpoint by a convex mixture b. For M,h>=0 and b in [0,1]
-- the following factorizations are nonnegative on t>=1.
def segment(t,h,m,b) = (1-b)*(h+m*t^3)+b*(h+m)*t^4
"""
DOM = "forall t in [1,4], forall h in [0,256], forall m in [0,64], forall b in [0,1], "


def segments():
    return (
        claim("start", DOM + "segment(1,h,m,b)==h+m", "exact_symbolic")
        + claim(
            "dust_floor",
            DOM + "t*deriv(t,segment(t,h,m,b))-3*m*t^3==b*t^3*(4*h*t+m*(4*t-3))",
            "exact_symbolic",
        )
        + claim(
            "upper_slope",
            DOM + "4*segment(t,h,m,b)-t*deriv(t,segment(t,h,m,b))==(1-b)*(4*h+m*t^3)",
            "exact_symbolic",
        )
    )


def four(data):
    t = Q("1.34")
    low, high = data["dr1"][0], data["dr14"][3]
    a, b = data["bc03"][9], data["bc03"][12]
    if [p.z for p in (low, a, b, high)] != [0.51, 0.6797, 1.037, 1.944]:
        raise ValueError("support changed")

    def value(v, s):
        return f"({lit(v.value)}{s}{lit(t)}*{lit(v.sd)})"

    s = f"""-- At the 1.34 band the non-dust monotonicity alone bounds D=d*H0^2.
-- U and L are the two absolute clock bounds. k bounds (H_high/H_low)^2.
-- The same common ruler and clock calibration are essential.
def U = {value(a, "+")}
def L = {value(b, "-")}
def k = ({value(high, "+")}*{lit(FIDS)}*{value(low, "+")}/{lit(SPEED)})^2
def dv1 = 1.6797^3-1.51^3
def dv2 = 2.944^3-2.037^3
def cap = (k*U^2-L^2)/(k*dv1+dv2)
"""
    s += claim(
        "mass_sum",
        "forall d in [0,20000], forall p in [0,2000000], forall q in [0,2000000], "
        "k*(U^2-d*dv1-p)+(k*p-q)+(q-L^2-d*dv2)==(cap-d)*(k*dv1+dv2)",
        "exact_symbolic",
    )
    s += accepted(
        "cap_value",
        "k>0 and dv1>0 and dv2>0 and L>0 and 0.13530889<cap/10000 and cap/10000<0.13530890 and 0.3*67.1587^2<cap and cap<0.3*67.1588^2",
    )
    return s


def batched(key, tests):
    return "".join(
        accepted(f"{key}_{j}", " and\n    ".join(tests[j : j + 8]))
        for j in range(0, len(tests), 8)
    )


def record(r, law, weights, point):
    key = r["case"]
    w = float(r["width"])
    goal = r["goal"]
    cap = Q(r["exact"])
    G, e, f = law.system(w, goal, True)
    indices = [law.names.index(name) for name in weights]
    coeff = np.array(list(weights.values()))
    if (
        min(coeff) < 0
        or np.any(coeff @ G[indices] + e != cap * f)
        or abs(physical(goal, cap) - float(r["outer"])) > 1.0e-7
    ):
        raise ValueError(("wrong support", key))
    s = f"def u{key} = {lit(cap)}\n"
    check = []
    for i, v in zip(indices, coeff, strict=True):
        s += f"def w{key}_{i} = {lit(v)}\n"
        check.append(f"w{key}_{i}>=0")
    for j in range(len(f)):
        terms = [f"w{key}_{i}*({lit(G[i, j])})" for i in indices if G[i, j]]
        if terms or e[j] or f[j]:
            expr = tree(terms + [lit(e[j])])
            check.append(f"{expr} == u{key}*({lit(f[j])})")
    if goal == "gap":
        if point or cap >= 0:
            raise ValueError("not a conflict")
        return s + batched("reject" + key, [*check, f"u{key}<0"])
    v = np.array([point.pop(n) for n in law.labels])
    h = (e @ v) / (f @ v)
    if point or min(G @ v) <= 0 or not 0 <= cap - h < Q(1, 1000000) or v[0] != 1:
        raise ValueError(("outer and inner do not meet", key))
    if not np.allclose(
        law.point(v),
        [float(r[k]) for k in ("R", "H0", "A", "d")],
        atol=1.0e-8,
        rtol=1.0e-9,
    ):
        raise ValueError("witness summary")
    s += batched("support" + key, check)
    if (w == 1.34 and (r["dust"] == "0.3" or goal in ("dust", "omega"))) or (
        r["dust"] == "lcdm" and w == 1.96 and goal in ("low", "high")
    ):
        for j, a in enumerate(v):
            s += f"def x{key}_{j} = {lit(a)}\n"

        def expr(row):
            return tree([f"({lit(z)})*x{key}_{j}" for j, z in enumerate(row) if z])

        check = [
            f"x{key}_0==1",
            f"{expr(f)}>0",
            f"{expr(e)}> (u{key} - 0.000001)*({expr(f)})",
        ]
        check.extend(f"{expr(row)}>0" for row in G)
        s += batched("inside" + key, check)
    return s


def source(a):
    data = inputs(a.out)[0]
    s = HEADER + segments() + four(data)
    weights, points = defaultdict(dict), defaultdict(dict)
    for path, axis, label, pool in [
        ("weights", "edge", "weight", weights),
        ("points", "variable", "value", points),
    ]:
        for row in table(a.out / f"radial_dust_{path}.csv"):
            vs = pool[row["case"]]
            if row[axis] in vs:
                raise ValueError("duplicate")
            vs[row[axis]] = Q(row[label])
    for r in table(a.out / "radial_dust.csv"):
        k = r["case"]
        law = Law(data, r["dust"])
        s += record(r, law, weights.pop(k), points.pop(k, {}))
    if points or weights:
        raise ValueError("surplus")
    return s


if __name__ == "__main__":
    a = options(extra)
    proof(a, "rates.plumb", source(a), "radial_dust_checks.csv")
