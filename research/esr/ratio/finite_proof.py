"""Verify the two measured window means and the point ratio of each constructed curve."""

import csv

import numpy as np

from finite import bins
from ratio_proof import claim
from releases import options
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof


def log_piece(t, slope, bend, actual):
    s, b = lit(slope), f"({lit(bend)})"
    v = f"({s}+{b}*({t}))"
    if actual < 0:
        return v + " < 0", f"(-{s}^2/(2*{b}))"
    if actual > 2:
        return v + " > 2", f"(2*({t}) - (2-{s})^2/(2*{b}))"
    return f"{v} > 0 and {v} < 2", f"(({t})*({s}+{v})/2)"


def response(prefix, w, slope, bend, scale, end, edgeval):
    pieces, terms = [], []
    for z, weight in zip(w.z, w.raw, strict=True):
        t = f"ln((1+{lit(z)})/(1+{lit(w.target)}))"
        s = slope + bend * np.log((1 + z) / (1 + w.target))
        cond, logu = log_piece(t, slope, bend, s)
        pieces.append(cond)
        terms.append(f"{lit(weight)}*dilation({lit(z)},{lit(w.mean)})*exp(-{logu})")
    t = f"ln((1+{lit(end)})/(1+{lit(w.target)}))"
    s = slope + bend * np.log((1 + end) / (1 + w.target))
    cond, logu = log_piece(t, slope, bend, s)
    if s <= 2:
        raise ValueError("expected saturated end")
    pieces.append(cond)
    text = claim(prefix + "_branches", "\n    and ".join(pieces))
    text += claim(
        prefix + "_edge", f"({lit(scale)}*exp(-{logu}) - {lit(edgeval)})^2 < tolerance"
    )
    text += claim(
        prefix + "_mean",
        f"({lit(scale)}*({tree(terms)}) - {lit(w.observed)})^2 < tolerance",
    )
    return text


def source(args):
    _, (low, high) = bins(args)
    text = """-- Illustrations under two specific positive response windows only.
-- At each sample direct quadrature is a sum of weighted radial dilations.
-- The outer intervals have log slope clipped to [0,2]. The middle interval
-- has two linear ramps of relative width 1/8 flanking a constant slope.
-- Interpolation, support and the measurement model are external assumptions.
def tolerance = 1/100000000000000000000
def fid(x) = sqrt(0.315*x^3+0.685)
def dilation(z,m) = fid(1+z)/fid(1+m)
def gap = ln(2.4/1.8)
"""
    for w in [low, high]:
        total = tree(map(lit, w.raw))
        mean = tree(f"{lit(x)}*{lit(y)}" for x, y in zip(w.z, w.raw, strict=True))
        text += claim(
            w.tag.lower() + "_positive",
            f"{lit(min(w.raw))} > 0 and ({total} - 1)^2 < tolerance and ({mean} - {lit(w.mean)})^2 < 1/1000000000000000000",
        )
    with (args.out / "finite_witness.csv").open() as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        k = row["fit"] + "_" + row["target"]
        b, L, s, r, u, v, y, z, m, R = [
            float(row[q])
            for q in [
                "bend",
                "sufficient_L",
                "s_low",
                "s_high",
                "U_low",
                "U_high",
                "U_a",
                "U_b",
                "s_middle",
                "R",
            ]
        ]
        text += claim(
            k + "_shape",
            f"{lit(b)} > 0 and {lit(b)} < {lit(L)} and 0 < {lit(s)} and {lit(s)} < 2 and 0 < {lit(r)} and {lit(r)} < 2",
        )
        text += response(k + "_low", low, s, b, u, low.stop, y)
        text += response(k + "_high", high, r, -b, v, high.start, z)
        text += claim(
            k + "_glue",
            f"""0 < {lit(m)} and {lit(m)} < 2 and
    (ln({lit(y)}/{lit(z)}) - gap*(4+14*{lit(m)})/16)^2 < tolerance
    and ({lit(v)}/{lit(u)}-{lit(R)})^2 < tolerance""",
        )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "finite.plumb", source(args), "finite_checks.csv")
