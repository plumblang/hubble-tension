"""Conditional Plumb checks of both branches of the arbitrary-curvature test."""

from itertools import batched
from math import ceil, floor

import numpy as np

from acceleration import MAG
from curved import PIVOT, SCALE, contrasts, distance, observations
from ratio_proof import claim
from releases import options
from transition_proof import tree

# isort: split
from render import literal
from resolution import extra, proof


def candles(tag, d, groups, X, ticks, pivot):
    a = 0.01 if tag == "dove_gls" else 0
    tag = tag.replace("dove_", "new_")
    selected = np.flatnonzero(ticks)
    lo, hi = max(d.z[ticks < 0]), min(d.z[ticks > 0])
    if pivot != PIVOT:
        raise ValueError("wrong pivot")
    text = claim(
        tag + "_split",
        f"ln(1+{literal(lo)}) < pivot and pivot < ln(1+{literal(hi)})",
    )
    for j, name in enumerate(np.unique(groups[selected])):
        ix = selected[groups[selected] == name]
        text += claim(tag + f"_group_{j}", tree(ticks[ix]) + " == 0", "exact_symbolic")
    for j, x in enumerate(X):
        resp = tree(f"({ticks[i]})*({literal(x[i])})" for i in selected if x[i] != 0)
        text += claim(tag + f"_column_{j}", f"({resp})^2 < 1000000")
    # Error from projected catalogue columns is below 1e-9 mag even with
    # coefficients of magnitude one for each column. Field offsets cancel exactly.
    raw = d.mu - MAG * np.log((1 + d.hel) * distance(np.log1p(d.z), a, 0.6))
    sigma = np.sqrt((ticks / SCALE) @ d.cov @ (ticks / SCALE))
    negative = tag == "earlier_gls"
    relation = "<" if negative else ">"
    total = 0
    name = "slack" if a else "turn"
    for k, ix in enumerate(batched(selected, 32)):
        expr = tree(
            f"({ticks[j]})*{name}({literal(d.mu[j])},{literal(d.z[j])},{literal(d.hel[j])})"
            for j in ix
        )
        val = sum(raw[j] * ticks[j] for j in ix) / 10**6
        lim = ceil(val) + 1 if negative else floor(val) - 1
        total += lim
        text += claim(tag + f"_data_{k}", f"({expr}) {relation} {lim * 10**6}")
    sd = floor(sigma * 1e9) - 1 if negative else ceil(sigma * 1e9) + 1
    label = "_under_budget" if negative else "_above_budget"
    text += claim(
        tag + label,
        f"{total}/100000000 {relation} threshold*{sd}/1000000000 + 1/1000000000",
    )
    return text


def geometry(args):
    (_, z, g, high), _ = observations(args)
    if z != 0.934:
        raise ValueError("epoch")
    h, m = map(literal, g.y)
    u, v = map(literal, g.cov.diagonal())
    text = ""
    for key, tau, scale in [
        ("zero", "ln(1.934)", "1.934"),
        ("slack", "shift(ln(1.934))", "1.934/exp(0.01*ln(1.934))"),
    ]:
        # tau(pivot) >= pivot. Tangent numerator is nonnegative at p=1.
        text += claim(
            key + "_tangent",
            f"curve({tau}) > (({tau})-pivot)*slope({tau})",
        )
        text += claim(
            key + "_anisotropy",
            f"""({scale})*curve({tau})*({h}-threshold*sqrt({u}))
    > {m}+threshold*sqrt({v})""",
        )
    text += claim(
        "mean_deceleration",
        f"""1.934*({h}-threshold*sqrt({u}))
    > exp(0.13*ln(3.33/1.934))*3.33*({literal(high.y[0])}+threshold*sqrt({literal(high.cov[0, 0])}))""",
    )
    return text


def source(args):
    txt = """-- The curvature split tests q >= 0 or q >= -0.01 throughout 0 to 0.934.
-- Assume FLRW before any antipode, distance duality, the effective redshifts
-- and the fixed projected variances. No absolute zero point or early ruler.
-- Statistical interpretation, whitening, weight construction and monotonicity
-- are external. Each sum uses ticks of 1e-14. The old control stays inconclusive.
def threshold = 4.2
def pivot = 0.36
def shape = sqrt(0.6)
def shift(t) = (exp(0.01*t)-1)/0.01
def curve(t) = (exp(shape*t)-exp(-shape*t))/(2*shape)
def slope(t) = (exp(shape*t)+exp(-shape*t))/2
def turn(m,z,h) = m - 5*ln((1+h)*curve(ln(1+z)))/ln(10)
def slack(m,z,h) = m - 5*ln((1+h)*curve(shift(ln(1+z))))/ln(10)
"""
    for args0 in contrasts(args):
        if args0[0] in ("dove_gls", "earlier_gls", "guard"):
            txt += candles(*args0)
    return txt + geometry(args)


if __name__ == "__main__":
    args = options(extra)
    proof(args, "curved.plumb", source(args), "curved_checks.csv")
