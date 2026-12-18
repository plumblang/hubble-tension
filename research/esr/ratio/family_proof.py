"""Verify the pair cut for complete coefficient boxes at the two actual redshifts."""

import csv
from itertools import pairwise

import numpy as np

from family import PAIR, pair_sets
from joint import Bench
from ratio_proof import claim
from releases import MODELS, options

# isort: split
from exclusions import coefficients
from monotone import ATOMS, Form
from render import literal
from resolution import extra, proof


def head():
    return "".join(f"def atom_{i}(z) = {a}\n" for i, a in enumerate(ATOMS))


def linear(m, w, z):
    """Collect terms before interval evaluation. A coefficient occurs only once."""
    root = isinstance(m, Form)
    if root:
        terms = ["(" + " + ".join(w) + ")"]
    else:
        terms = []
    ran = "[0,50]" if root else "[0.02,50]"
    params = "".join(f"forall q{j} in {ran}, " for j in m.support)
    for j in m.support if root else range(m.n + 1):
        name = f"atom_{j}" if root else f"term_{m.label.split('_')[0]}_{m.n}_{j}"
        inner = " + ".join(
            f"({v})*{name}({literal(a)})" for v, a in zip(w, z, strict=True)
        )
        q = f"q{j} * " if j in m.support else ""
        terms.append(f"{q}({inner})")
    return params + " +\n    ".join(terms)


def thresholds(sets):
    txt = """-- R=H(0.706)/H(1.490) > 0. Each pair has one common free ruler.
-- The recovered bin is conditional on the Gaussian reconstruction in supplement.py.
-- Outer brackets. For a positive R the largest variance is at correlation -1.
-- For each bracket f(R) > 0 outside by convexity and the endpoint derivative signs.
"""
    for name, pair, (l, u) in sets:
        a, b = map(literal, pair.y)
        v, w = map(literal, np.diag(pair.c))
        wide = f" + 9*sqrt({v}*{w})" if name.endswith("_any") else ""
        txt += f"""
def low_{name} = {literal(l)}
def high_{name} = {literal(u)}
def lead_{name} = {b}^2 - 9*{w}
def middle_{name} = {a}*{b}{wide}
def gap_{name}(r) = lead_{name}*r^2-2*middle_{name}*r+{a}^2-9*{v}
"""
        txt += claim(
            f"bracket_{name}",
            f"""lead_{name} > 0
    and gap_{name}(low_{name}) > 0 and gap_{name}(high_{name}) > 0
    and lead_{name}*low_{name} < middle_{name}
    and lead_{name}*high_{name} > middle_{name}""",
        )
    for i, axis in enumerate(("low", "high")):
        ordered = [f"{axis}_{q[0]}" for q in sorted(sets, key=lambda q: q[2][i])]
        txt += claim(
            axis + "_ordering",
            " and ".join(f"{a} < {c}" for a, c in pairwise(ordered)),
            "exact_rational",
        )
    return txt


def run(args):
    b = Bench(args)
    sets = list(pair_sets(b))
    txt = thresholds(sets) + head()
    known = set()
    with (args.out / "family_pair.csv").open() as f:
        cases = list(csv.DictReader(f))
    for row in cases:
        m = MODELS[row["model"]]
        lower = [(v[0], name) for name, _, v in sets if row[name] == "-1"]
        upper = [(v[1], name) for name, _, v in sets if row[name] == "1"]
        if not (lower or upper):
            continue
        if lower and upper:
            raise ValueError("inconsistent direction")
        lim = "low_" + min(lower)[1] if lower else "high_" + max(upper)[1]
        s = "<" if lower else ">"
        if m.label == "constant":
            cond = f"1 {s} {lim}"
        elif m.label == "selfpower":
            cond = f"exp((1.706*ln(1.706)-2.49*ln(2.49))/2) {s} {lim}"
        else:
            txt += coefficients(m, known)
            w = (
                ["1", f"(-1)*{lim}^{m.root}"]
                if isinstance(m, Form)
                else ["(-1)*" + lim, "1"]
            )
            cond = f"{linear(m, w, PAIR)} {s} 0"
        txt += claim(f"exclude_{m.label}_at_{lim}", cond)
    proof(args, "boxes.plumb", txt, "boxes.csv")


if __name__ == "__main__":
    run(options(extra))
