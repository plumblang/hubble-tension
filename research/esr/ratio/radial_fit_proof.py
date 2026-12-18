"""Check radial witnesses, selected lower bounds and a continuous slope certificate."""

from fractions import Fraction as F
from math import comb

from cluster_fit import table
from radial_bounded import TARGETS, Bounded
from radial_evaluate import obstructions, parameters, trials
from radial_minimax import Experiment, Linear
from radial_network import inputs, panels
from ratio_proof import claim
from releases import MODELS, options
from resolving_proof import curve
from transition_proof import tree

# isort: split
from render import horner, powers
from render import literal as lit
from resolution import extra, on_cell, proof

HEADER = """-- Radial minimax. One free positive amplitude for each reduction.
-- Direct measurements scale as H, inverse coordinates as 1/H. Inequalities
-- use original signed residuals, with 0.00001 of a quoted error for decimal
-- transfer in the upper endpoints. No marginal likelihoods are multiplied.
-- The numerical lower calculation supplies necessary half spaces in the
-- coefficient box (ordered scale elimination, continued inverse-rate
-- controls and, when stated, sampled slope constraints). Their projection
-- and the observational transfers are external. For selected laws check
-- the positive weights, weighted sums and support over the entire box,
-- allowing 1e-11 more per aggregate coefficient independently of the noise.
-- One bounded inverse-rate winner also has a continuous slope certificate.
"""
EXACT = "exact_rational"


def lower(name, X, m, terms):
    w = float(terms[0]["lower"])
    v = (
        Bounded(X, m, int(terms[0]["parts"]), False)
        if "parts" in terms[0]
        else Linear(X, m)
    )
    B = v.matrix(w)[[int(t["j"]) for t in terms]]
    weight = [lit(float(t["weight"])) for t in terms]
    z = claim(name + "_signed", " and ".join(f"0 < {x}" for x in weight), EXACT)
    hi = []
    for j, c in enumerate(B.T):
        s = tree(f"({lit(u)})*{q}" for u, q in zip(c, weight, strict=True))
        a = f"coef_{name}_{j}"
        z += f"def {a} = {s}\n"
        L, U = (1.0, 1.0) if not j else (v.lo[j - 1], v.hi[j - 1])
        k = F("1e-11") + sum(F(lit(u)) * F(q) for u, q in zip(c, weight, strict=True))
        q = max(k * F(lit(L)), k * F(lit(U)))
        ceiling = lit(q)
        z += claim(
            f"{name}_edge_{j}",
            f"({a}+0.00000000001)*{lit(L)} <= {ceiling} and ({a}+0.00000000001)*{lit(U)} <= {ceiling}",
            EXACT,
        )
        hi.append(ceiling)
    z += claim(name + "_excluded", tree(hi) + " < 0", EXACT)
    return z


def positive(tag, poly):
    cells = [(0, 1)]
    text = ""
    while cells:
        i, n = cells.pop()
        if n > 2048:
            raise ValueError((tag, "no positive cover"))
        weights = on_cell(poly, i, n)
        eps = F("1e-10")
        deg = len(weights) - 1
        if min(weights) <= eps:
            cells.extend(((2 * i + 1, 2 * n), (2 * i, 2 * n)))
            continue
        key = f"tile_{tag}_{n}_{i}"
        terms = [lit(eps)]
        for j, w in enumerate(weights):
            parts = [lit((w - eps) * comb(deg, j))]
            if j:
                parts.append(f"u^{j}")
            if j < deg:
                parts.append(f"(1-u)^{deg - j}")
            terms.append(" * ".join(parts))
        text += f"def {key}(u) = {tree(terms)}\n"
        text += claim(
            f"{key}_same",
            f"forall u in [0,1], {key}(u) == {tag}(({i}+u)/{n})",
            "exact_symbolic",
        )
        text += claim(f"{key}_positive", f"forall u in [0,1], {key}(u) > 0")
    return text


def continuous(tag, m, t):
    # u = axis(z) / axis(2.81). Rational coordinates for these three pivots.
    if m.p not in (-1, 1, 2):
        raise ValueError("rational powers only")
    p = int(m.p)
    L = (1 - F("3.5") ** (-p)) / p
    U = (1 - F("3.81") ** (-p)) / (p * L)
    P = [a * U**j for j, a in enumerate(powers(m.coefficients(t)))]
    D = [
        ((1 + p) + p * j) * a - ((j + 1) * P[j + 1] / (L * U) if j + 1 < len(P) else 0)
        for j, a in enumerate(P)
    ]
    top = [2 * a - b for a, b in zip(P, D, strict=True)]
    s = f"""-- Normalized coordinate u on the full continued interval.
def val_{tag}(u) = {horner(P)}
def dot_{tag}(u) = {horner(D)}
def cap_{tag}(u) = 2*val_{tag}(u)-dot_{tag}(u)
"""
    s += claim(
        f"end_{tag}", f"axis_{tag}(0) == 0 and axis_{tag}(2.81) == {lit(U)}", EXACT
    )
    s += claim(
        f"rate_{tag}",
        f"""forall u in [0,1],
      val_{tag}(u) == density_{tag}({lit(U)}*u)
      and dot_{tag}(u) == {1 + p}*val_{tag}(u) - ({lit(1 / (L * U))}-({p})*u)*deriv(u,val_{tag}(u))""",
        "exact_symbolic",
    )
    for name, C in [("val", P), ("dot", D), ("cap", top)]:
        s += positive(name + "_" + tag, C)
    return s


def readings(tag, X, scales, width, R):
    lo, hi = lit(float(R) - 1.0e-7), lit(float(R) + 1.0e-7)
    ratio = f"r_{tag}(1.5)/r_{tag}(0.7)"
    z = claim(tag + "_ratio", f"{lo} < {ratio} and {ratio} < {hi}")
    for g in X.panels:
        a = scales[g[0].panel]
        if not isinstance(a, str):
            a = lit(a)
        for q in g:
            r = f"r_{tag}({lit(q.z)})"
            x = f"{a}/{r}" if q.direct else f"{a}*{r}"
            w = f"{lit(width + 1e-5)}*{lit(q.sd)}"
            z += claim(
                f"{tag}_{q.panel}_{q.i}",
                f"0 < {x} and ({x}-{lit(q.value)})^2 < ({w})^2",
            )
    return z


def source(a):
    X = Experiment(dict(panels(inputs(a.out)[0]))["all"])
    cases = trials(a)
    lows = obstructions(a)
    scale = table(a.out / "radial_scales.csv")
    text = HEADER
    for suite, k in lows:
        if k in (*TARGETS, "lcdm"):
            text += lower("bound_" + suite + "_" + k, X, MODELS[k], lows[suite, k])
    for suite, keys in [
        (
            "all",
            ["lcdm", "b1_12_123456789abc", "b4_05_12345", "p1_148", "cpl", "fluid"],
        ),
        ("bounded", ["b0_12_123456789abc", "b4_05_12345", "p1_123456789"]),
    ]:
        for k in keys:
            tag = suite + "_" + k
            a = cases[suite, k]
            t = parameters(a)
            text += curve(tag, k, t)
            if suite == "bounded" and k.startswith("b0_"):
                text += continuous(tag, MODELS[k], t)
            amps = {
                r["panel"]: float(r["scale"])
                for r in scale
                if (r["suite"], r["model"]) == (suite, k)
            }
            text += readings(tag, X, amps, float(a["upper"]), a["R"])
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "rates.plumb", source(args), "radial_fit_checks.csv")
