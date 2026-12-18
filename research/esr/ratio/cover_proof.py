"""Prove separating inequalities on entire coefficient boxes for four radial reductions."""

import copy
import csv
from collections import defaultdict
from dataclasses import replace
from fractions import Fraction as F
from itertools import pairwise
from math import ceil, floor, sqrt

import numpy as np
from numpy.polynomial import Polynomial

from cover import parent
from family import blocks, profile_term
from family_proof import claim, coefficients, head, linear
from joint import Bench
from releases import MODELS, options

# isort: split
from monotone import Form
from render import literal
from resolution import extra, positive, proof


def read(args, tag, name):
    with (args.out / (name + ".csv")).open() as stream:
        yield from (r for r in csv.DictReader(stream) if r["data"] == tag)


def covering(name, members):
    m = MODELS[members[0]]
    if name == "selfpower":
        if members != [name]:
            raise ValueError(members)
        return m
    support = tuple(int(j, 16) - int(isinstance(m, Form)) for j in name.split("_")[-1])
    model = replace(m, support=support)
    if model.label != name or tuple(sorted(set(support))) != support:
        raise ValueError(name)
    for child in members:
        h = MODELS[child]
        if parent(h) != parent(model) or not set(h.support) <= set(support):
            raise ValueError(("outside cover", name, child))
        if replace(h, support=model.support) != model:
            raise ValueError(("mismatched model", name, child))
    return model


def bound_term(name, y, v, w, k, p):
    # Under the null every component is inside one marginal box.
    # Numerical minimization only proposes a bound and a split.
    r = float(k) + 0.001
    est, mid = profile_term(float(y), sqrt(float(v)), p, float(w), r)
    lo = F(floor((float(y) - sqrt(float(v) * r)) * 1e9), 10**9)
    hi = F(ceil((float(y) + sqrt(float(v) * r)) * 1e9), 10**9)
    bound = F(floor((est - 1e-5) * 1e7), 10**7)
    l, u, a, b, c, wt = map(literal, (lo, hi, y, v, bound, w))
    txt = claim(
        name + "_contains",
        f"{l} > 0 and {l} < {a} and {u} > {a} and {b} > 0"
        f"\n    and ({l}-{a})^2 > {literal(k)}*{b} and ({u}-{a})^2 > {literal(k)}*{b}",
        "exact_rational",
    )
    cut = F(round(mid * 1e9), 10**9)
    edges = [lo, cut, hi] if lo < cut < hi else [lo, hi]
    for j, (left, right) in enumerate(pairwise(edges)):
        key = name + f"_part_{j}"
        x = Polynomial([left, right - left])
        poly = (x**p * ((x - y) ** 2 - v * bound) + v * w) * 10**6
        txt += f"""def {key}_x(u) = {literal(left)} + {literal(right - left)}*u
def {key}(u) = 1000000*({key}_x(u)^{p}*(({key}_x(u)-{a})^2-{b}*({c}))+{b}*({wt}))
"""
        for cells in (1, 2, 4, 8, 16, 32, 64):
            try:
                txt += positive(key, list(poly.coef), cells)
                break
            except ValueError:
                if cells == 64:
                    raise
    return txt, bound


def certify(m, g, w, k, known):
    name = "plane_" + m.label
    z = list(map(literal, g.z))
    y = list(map(literal, g.y))
    v = list(map(literal, np.diag(g.cov)))
    ws = list(map(literal, w))
    if m.label == "selfpower":
        dot = " + ".join(
            f"({a})*exp(-(1+{x})*ln(1+{x})/2)" for a, x in zip(ws, z, strict=True)
        )
        txt = ""
    else:
        txt = coefficients(m, known)
        dot = linear(m, ws, g.z)
    txt += claim(name, dot + " < 0")
    if isinstance(m, Form):
        terms = []
        for j, (a, b, c) in enumerate(zip(y, v, ws, strict=True)):
            s, val = bound_term(name + f"_term_{j}", F(a), F(b), F(c), k, m.root)
            txt += s
            terms.append("(" + literal(val) + ")")
        return txt + claim(
            name + "_sum", " + ".join(terms) + " > " + literal(k), "exact_rational"
        )
    u = " + ".join(f"({a})*{b}" for a, b in zip(ws, y, strict=True))
    den = " + ".join(f"({a})^2*{b}" for a, b in zip(ws, v, strict=True))
    txt += f"def {name}_shift = {u}\ndef {name}_var = {den}\n"
    return txt + claim(
        name + "_outside",
        f"{name}_shift > 0 and {name}_var > 0 and {name}_shift^2 > {literal(k)}*{name}_var",
        "exact_rational",
    )


def source(args, tag, g):
    expected = {}
    for r in read(args, tag, "family"):
        if r["result"] == "separated":
            expected[r["model"]] = F(r["limit"])
    owners = defaultdict(list)
    for r in read(args, tag, "certificates"):
        owners[r["family"]].append(r["model"])
    if sorted(v for vs in owners.values() for v in vs) != sorted(expected):
        raise ValueError("incomplete or duplicate cover")
    known = set()
    txt = f"""-- Radial reduction {tag}. One free positive amplitude A, positive x_i = A H0/H(z_i).
-- For a linear history check w.x < 0, w.y > 0 and (w.y)^2 > K w.C.w.
-- For a root model check w.(x^(-p)) < 0. If chi2 <= K each x_i is inside
-- the certified marginal. There each (x_i-y_i)^2 / v_i + w_i/x_i^p
-- exceeds its component bound after multiplying by v_i x_i^p > 0.
-- The component bounds sum to more than K. This contradicts chi2 <= K.
-- Members and omitted coordinates (0 for roots, 1 for Bernstein) in certificates.csv.
""" + head()
    for r in read(args, tag, "separators"):
        name = r["family"]
        members = owners.pop(name)
        if len(members) != int(r["count"]):
            raise ValueError("members")
        (k,) = {expected[c] for c in members}
        w = [float(r[f"w{i}"]) for i in range(len(g.y))]
        txt += certify(covering(name, members), g, w, k, known)
    if owners:
        raise ValueError("missing certificates")
    return txt


def run(args):
    for tag, g in blocks(Bench(args)):
        dest = copy.copy(args)
        dest.scratch = args.scratch / tag
        print("checking", tag, flush=True)
        proof(dest, "cover.plumb", source(args, tag, g), "cover_" + tag + ".csv")


if __name__ == "__main__":
    run(options(extra))
