"""Exact checks on a local representation of F and the 136 reported bands."""

from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise

import numpy as np

from cluster_fit import table
from radial_dust import rational
from radial_graph_proof import accepted
from radial_network import FIDS, SPEED, inputs
from radial_spline import Local
from ratio_proof import claim
from releases import options

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Positive H in flat GR with conserved dust d and negligible radiation.
-- F=(H/H0)^2=d*x^3+r, x=1+z. The residual r is a cubic on each cell.
-- Use Bernstein controls and test the positive quadratics dr/dz and
-- the cubic controls for 4F-xF' and 6r-xr'. They suffice for 0<s<2,
-- positive kinetic energy and positive potential. Check joins through
-- the second derivative. The coordinate basis has nonnegative weights
-- summing to one on each cell. The reconstruction is a premise.
-- The points below are decimal witnesses. All measurements use effective
-- redshifts and one ruler with no external calibration. Fitting, transfer,
-- selection, distance costs and the other geometry checks are external.
def cubic0(t,a,b,c,d) = a*(1-t)^3+3*b*t*(1-t)^2+3*c*t^2*(1-t)+d*t^3
def quad0(t,a,b,c) = a*(1-t)^2+2*b*t*(1-t)+c*t^2
"""


def symbolic():
    args = "forall t in [0,1], forall a in [0,300], forall b in [0,300], forall c in [0,300], forall d in [0,300], "
    s = claim(
        "differentiate",
        args + "deriv(t,cubic0(t,a,b,c,d))==3*quad0(t,b-a,c-b,d-c)",
        "exact_symbolic",
    )
    s += claim(
        "elevate",
        args + "forall x in [1,4], forall y in [1,4], "
        "(x*(1-t)+y*t)*quad0(t,a,b,c)==cubic0(t,x*a,(2*x*b+y*a)/3,(x*c+2*y*b)/3,y*c)",
        "exact_symbolic",
    )
    s += claim(
        "cube",
        args + "(a*(1-t)+b*t)^3==cubic0(t,a^3,a^2*b,a*b^2,b^3)",
        "exact_symbolic",
    )
    return s


def curves(a):
    data = defaultdict(list)
    for r in table(a.out / "radial_local_coefficients.csv"):
        t = data[r["id"]]
        if int(r["position"]) != len(t):
            raise ValueError("coefficient order")
        t.append(Q(r["value"]))
    for r in table(a.out / "radial_local.csv"):
        m = Local(float(r["dust"]), int(r["cells"]), r["mesh"])
        x = data.pop(r["id"])
        if len(x) != m.n + 2 or min(x) <= 0:
            raise ValueError("invalid coefficients")
        yield r, m, x
    if data:
        raise ValueError("unused coefficients")


def controls(z, d, coeff):
    widths = [b - a for a, b in pairwise(z)]
    r = 1 - d
    for j, h in enumerate(widths):
        q = coeff[j : j + 3]
        l = widths[j - 1] if j else Q(0)
        u = widths[j + 1] if j + 1 < len(widths) else Q(0)
        vel = [(h * q[0] + l * q[1]) / (l + h), q[1], (u * q[1] + h * q[2]) / (h + u)]
        poly = [r]
        for k in vel:
            r += h * k / 3
            poly.append(r)
        yield poly, vel


def branch(label, r, m, x, obs):
    z = list(map(rational, m.edges))
    d = Q(r["dust"])
    b = list(controls(z, d, x[1:-1]))
    nodes = np.array([[float(p) for p in v] for v, _ in b])
    F = m.T @ np.r_[1.0, np.array(x[1:-1], float)]
    measured = m.controls(m.features(m.grid))[:, 0]
    if np.max(abs(F - measured - (nodes.ravel() - (1 - float(d))))) > 1e-10:
        raise ValueError("independent expansion")
    upper = rational(r["width"]) + Q("0.00000001")
    if label is None:
        return ""
    k = label
    a = f"a{k}"
    p = f"h{k}"
    s = f"def d{k} = {lit(d)}\ndef {a} = {lit(x[-1])}\ndef {p} = {lit(x[0])}\n"
    last = None
    for i, ((l, u), (poly, vel)) in enumerate(zip(pairwise(z), b, strict=True)):
        tag = f"{k}_{i}"
        low, high = lit(1 + l), lit(1 + u)
        h = lit(u - l)
        q = [f"r{tag}_{j}" for j in range(4)]
        v = [f"v{tag}_{j}" for j in range(3)]
        checks = [f"{h}>0", f"{q[0]}>0"]
        for j in range(4):
            s += f"def {q[j]} = {lit(poly[j])}\n"
            if j:
                s += f"def {v[j - 1]} = 3*({q[j]}-{q[j - 1]})/{h}\n"
                checks.append(f"{v[j - 1]}>0")
        if last:
            y, t, step = last
            checks.extend(
                [
                    f"{y[3]}=={q[0]}",
                    f"{t[2]}=={v[0]}",
                    f"({t[2]}-{t[1]})*{h}==({v[1]}-{v[0]})*{step}",
                ]
            )
        else:
            checks.extend([f"{q[0]}+d{k}==1", f"0<{p}", f"0<{a}"])
        last = q, v, h
        for j in range(4):
            term = []
            if j < 3:
                term.append(f"{3 - j}*{low}*{v[j]}")
            if j:
                term.append(f"{j}*{high}*{v[j - 1]}")
            dx = "(" + "+".join(term) + ")/3"
            mass = f"d{k}*{low}^{3 - j}*{high}^{j}"
            checks.extend([f"{dx}<4*{q[j]}+{mass}", f"{dx}<6*{q[j]}"])
        s += accepted("tile" + tag, " and\n    ".join(checks))
    for i, w in enumerate(sorted({*(y.z for y in obs), 0.7, 1.5})):
        u = rational(w)
        j = min(bisect_right(z, u) - 1, len(b) - 1)
        t = lit((u - z[j]) / (z[j + 1] - z[j]))
        coef = ",".join(f"r{k}_{j}_{v}" for v in range(4))
        s += f"def f{k}_{i} = d{k}*{lit(1 + u)}^3+cubic0({t},{coef})\n"
    index = {
        w: f"f{k}_{i}" for i, w in enumerate(sorted({*(v.z for v in obs), 0.7, 1.5}))
    }
    checks = []
    for v in obs:
        t = index[v.z]
        l = f"({lit(v.value)}-{lit(upper)}*{lit(v.sd)})"
        h = f"({lit(v.value)}+{lit(upper)}*{lit(v.sd)})"
        if not v.direct:
            tests = f"{l}^2*{t}<{a}^2 and {a}^2<{h}^2*{t}"
        elif v.panel == "bc03":
            tests = f"{l}^2<{p}^2*{t} and {p}^2*{t}<{h}^2"
        else:
            y = f"{lit(SPEED)}^2*{t}"
            tests = f"({l}*{lit(FIDS)}*{a})^2<{y} and {y}<({h}*{lit(FIDS)}*{a})^2"
        checks.append(f"{l}>0 and {tests}")
    for i in range(0, len(checks), 8):
        s += accepted(f"data{k}_{i}", " and\n    ".join(checks[i : i + 8]))
    y = lit(Q(r["R"]))
    s += accepted("ratio" + k, f"({index[0.7]}/{index[1.5]}-{y}^2)^2<0.000000001^2")
    if upper < Q("1.34"):
        s += accepted("floor" + k, f"{lit(upper)} < 1.34")
    return s


def source(a):
    s = HEADER + symbolic()
    obs = [r for values in inputs(a.out)[0].values() for r in values]
    for r, m, x in curves(a):
        include = r["scope"] == "joint" and (
            (m.cells == 28 and m.d == 0.25)
            or (m.cells == 56 and m.mesh == "z" and m.d == 0.3)
            or (m.cells == 224 and m.mesh == "log")
        )
        label = "law" + r["id"] if include else None
        s += branch(label, r, m, x, obs)
    return s


if __name__ == "__main__":
    a = options(extra)
    proof(a, "local.plumb", source(a), "radial_local_checks.csv")
