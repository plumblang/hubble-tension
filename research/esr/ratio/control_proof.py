"""Certify window integrals and scale-free separation at a dividing matter fraction."""

import re
from decimal import Decimal
from itertools import chain

import numpy as np

from cluster_fit import table
from control_design import FOCUS, MAIN, reference
from control_growth import controls
from local_light import restricted
from menu_summary import snapshot
from ratio_proof import claim
from releases import MODELS, options

# isort: split
from render import expansion
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Flat dust and vacuum with 0 <= Omega_m <= 1. One positive but
-- arbitrary normalization per prediction. Three equal top hats in redshift.
-- The derivative of ln r_Lambda with respect to Omega_m is strictly
-- decreasing in z. Its average with positive r weights retains that ordering
-- between disjoint bins. Thus each high/low ratio decreases with Omega_m.
-- The moving-scale argument and bin transfer are outside the checker.
-- Error radius per bin for EACH model in log space, not a variance.
def radius = 0.00146
"""

BINS = [("0.2", "0.4"), ("1.1", "1.3"), ("2.6", "2.8")]


def target(name, k, t):
    shape = MODELS[k]
    if shape.n:
        # Reuse the exact primitive of the inverse-rate polynomial.
        text = expansion(shape, t).replace("override ", "")
        return re.sub(
            r"\b(length|axis|density|area|r|radial)\b",
            lambda match: match[1] + "_" + name,
            text,
        )
    if k == "fluid":
        u, n = map(lit, t[1:])
        return f"def r_{name}(z) = 1/sqrt(1+{u}*(exp({n}*ln(1+z))-1))\n"
    if k == "cpl":
        expr = expansion(shape, t).splitlines()[0].split(" = ")[1]
        return f"def r_{name}(z) = {expr}\n"
    raise ValueError(k)


def bracket(name, k, y, exact, radius=2e-7):
    lo, hi = BINS[k]
    if exact:
        expr = f"(radial_{name}({hi}) - radial_{name}({lo}))"
        method = "exact_rational"
    else:
        expr = f"integral(t in range({lo},{hi}),r_{name}(t))"
        method = "certified_quadrature"
    txt = ""
    limits = []
    for sign, op, tag in [(-1, ">", "lower"), (1, "<", "upper")]:
        edge = f"{y / 5 + sign * radius:.10f}"
        if Decimal(edge) <= 0:
            raise ValueError("log domain")
        limits.append(edge)
        txt += claim(f"{tag}_{name}_{k}", expr + " " + op + " " + edge, method)
    return txt, limits


def case(r, t):
    name = "_".join(r[k] for k in ["model", "law", "sample"])
    ref = "dust_" + name
    om = float(r["omega"])
    idx = np.array([1, 10, 25])
    if [r[k] for k in ["lo", "mid", "hi"]] != ["0.3", "1.2", "2.7"] or not 0 < om < 1:
        raise ValueError("triplet")
    text = "\n" + target(name, r["model"], t)
    text += f"def r_{ref}(z) = 1/sqrt(1+{lit(om)}*((1+z)^3-1))\n"
    y, d = [], []
    for j, mu in enumerate(np.exp(reference(64)(idx, np.array(om)))):
        a, b = bracket(name, j, float(r[f"y{j + 1}"]), bool(MODELS[r["model"]].n))
        c, e = bracket(ref, j, mu, False)
        y.append(b)
        d.append(e)
        text += a + c
    # At the dividing Omega the two outside bins stand on the same
    # side of the middle residual. One ratio can only widen in either half.
    positive = float(r["e1"]) > 0
    for side, i in [("below", 0), ("above", 2)]:
        a, b = (i, 1) if positive else (1, i)
        text += claim(
            side + "_" + name,
            f"{y[a][0]} * {d[b][0]} > exp(4*radius) * {y[b][1]} * {d[a][1]}",
        )
    return text


def run(args):
    rows = {
        (r["model"], r["law"], r["sample"]): r
        for r in table(args.out / "control_joint.csv")
        if r["group"] == "all_eight"
    }
    theta = {
        (k, law, s): t
        for law, s, k, t, _ in chain(
            snapshot(args), restricted(args.out), controls(args.out)
        )
        if (k, law) in FOCUS
    }
    if set(rows) != set(theta) or len(rows) != len(FOCUS) * len(MAIN):
        raise ValueError("incomplete predictions")
    proof(
        args,
        "triples.plumb",
        HEADER + "".join(case(r, theta[k]) for k, r in rows.items()),
        "control_checks.csv",
    )


if __name__ == "__main__":
    run(options(extra))
