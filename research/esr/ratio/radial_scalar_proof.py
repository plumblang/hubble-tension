"""Continuous scalar reconstruction checks for the repaired radial histories."""

from fractions import Fraction as F
from math import ceil, comb

from cluster_fit import table
from continuation import Z, coordinate
from radial_evaluate import parameters
from radial_minimax import Experiment
from radial_network import inputs, panels
from radial_shared_proof import linked, selected
from ratio_proof import claim
from releases import MODELS, options
from resolving_proof import curve
from transition_proof import tree

# isort: split
from render import horner, powers
from render import literal as lit
from resolution import extra, on_cell, proof

HEADER = """-- Flat GR, separately conserved pressureless component d, no radiation,
-- positive H. A canonical scalar requires F_x/(3*x^2) >= d, where
-- x=1+z, F=(H/H0)^2. Let u be the pivot coordinate and P the degree
-- twelve inverse-rate polynomial, so H0/H=P/x^(1+p). D=(1+p)P
-- -(1/L-p*u)P' gives d ln H/d ln x = D/P. The kinetic condition is
-- 2D >= 3*d*g*P^3 with g=x^(1-2p).
-- Reproduce point failures, then check explicit repaired histories.
-- On each tile reproduce P exactly. D has degree-n Bernstein controls
-- d_j formed by multiplying P' by the linear coordinate factor and
-- degree-elevating. Check P_j>0, D_j<2P_j, and the degree-(n+1)
-- inequalities 2*elevate(D) > 3*d*chord(g)*controls(P)^3.
-- The nonnegative partition of unity and Jensen imply these suffice.
-- g is exponential, constant or linear in u and is below its chord.
-- These implications, the GR premises and the optimization are external.
-- Test the shared rate bands at the repaired coefficients too.
"""
PIECES = 16


def violation(tag, k, t, z):
    m = MODELS[k]
    co = powers(m.coefficients(t))
    dp = horner([i * a for i, a in enumerate(co) if i])
    s = curve(tag, k, t)
    s += f"def gradient_{tag}(u) = {dp}\n"
    s += claim(
        "derivative_" + tag,
        f"forall u in [0,2], gradient_{tag}(u) == deriv(u,density_{tag}(u))",
        "exact_symbolic",
    )
    s += f"""def u_{tag} = axis_{tag}({lit(z)})
def g_{tag} = (1+{lit(z)})^({1 - int(2 * m.p)})
def q_{tag} = density_{tag}(u_{tag})
def d_{tag} = {lit(1 + m.p)}*q_{tag} - (1/length_{tag}-{lit(m.p)}*u_{tag})*gradient_{tag}(u_{tag})
"""
    s += claim(
        "negative_kinetic_" + tag,
        f"0 < q_{tag} and 2*d_{tag} < 3*0.25*g_{tag}*q_{tag}^3",
    )
    return s


def tiles(tag, m, t, d):
    n = m.n
    end = F(ceil(coordinate(Z, m.p)[0] * 1.0e11) + 1, 10**11)
    h = lit(end / PIECES)
    coeff = [x * end**j for j, x in enumerate(powers(m.coefficients(t)))]
    p = lit(m.p)
    g = {0: f"exp(length_{tag}*u)", 0.5: "1", 1: f"1-length_{tag}*u"}[m.p]
    s = f"def g_{tag}(u) = {g}\n"
    s += claim(f"max_u_{tag}", f"0 < length_{tag} and axis_{tag}(2.81) < {lit(end)}")
    for cell in range(PIECES):
        key = f"{tag}_{cell}"
        low = f"({cell}*{h})"
        high = f"({cell + 1}*{h})"
        a = f"((1/length_{tag}-{p}*{low})/{h})"
        b = f"((1/length_{tag}-{p}*{high})/{h})"
        div = on_cell(coeff, cell, PIECES)
        q = [f"q_{key}_{i}" for i in range(n + 1)]
        v = [f"d_{key}_{i}" for i in range(n + 1)]
        poly = []
        for j, y in enumerate(div):
            s += f"def {q[j]} = {lit(y)}\n"
            terms = [f"{comb(n, j)}*{q[j]}"]
            if j:
                terms.append(f"t^{j}")
            if j < n:
                terms.append(f"(1-t)^{n - j}")
            poly.append("*".join(terms))
        s += claim(
            "axis_" + key,
            f"forall t in [0,1], density_{tag}(({cell}+t)*{h}) == {tree(poly)}",
            "exact_symbolic",
        )
        lines = []
        for j in range(n + 1):
            dot = f"(1+{p})*{q[j]}"
            if j < n:
                dot += f" - {a}*{n - j}*({q[j + 1]}-{q[j]})"
            if j:
                dot += f" - {b}*{j}*({q[j]}-{q[j - 1]})"
            s += f"def {v[j]} = {dot}\n"
            lines.append(f"0 < {q[j]} and {v[j]} < 2*{q[j]}")
        s += claim("density_" + key, " and ".join(lines))
        lines = []
        for j in range(n + 2):
            terms = []
            for i, x, w in [(j, low, n + 1 - j), (j - 1, high, j)]:
                if w:
                    terms.append(f"{w}*(2*{v[i]}-3*{lit(d)}*g_{tag}({x})*{q[i]}^3)")
            lines.append(" + ".join(terms) + " > 0")
        s += claim("kinetic_" + key, " and ".join(lines))
    return s


def source(a):
    text = HEADER
    X = Experiment(dict(panels(inputs(a.out)[0]))["all"])
    rows = {
        (r["law"], r["sample"], r["model"]): r
        for r in table(a.out / "radial_capacity.csv")
    }
    for i, (law, r) in enumerate(selected(a)):
        key = ("floor" if law == "joint" else law), r["sample"], r["model"]
        if key in rows:
            t = parameters(r)
            text += violation(
                "fail" + str(i), key[-1], t, float(rows.pop(key)["z_kinetic"])
            )
    if rows:
        raise ValueError("untested fitted histories")
    for i, r in enumerate(table(a.out / "radial_scalar.csv")):
        k = r["model"]
        tag = "field" + str(i)
        q = parameters(r)
        text += linked(tag, X, k, q, float(r["A"]), float(r["width"]), r["R"])
        text += tiles(tag, MODELS[k], q, float(r["dust"]))
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "fields.plumb", source(a), "radial_scalar_checks.csv")
