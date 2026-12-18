"""Replay coasting contrasts from individual magnitudes and the two high-redshift coordinates."""

from itertools import batched
from math import ceil, floor

import numpy as np

from depth import directions, protect
from joint import Bench
from ratio_proof import claim
from releases import DH, options, pick
from sn_calibration import catalogs

# isort: split
from render import literal
from resolution import extra, proof

SCALE = 10**14


def tree(vals):
    vals = list(vals)
    if not vals:
        return "0"
    if len(vals) == 1:
        return str(vals[0])
    mid = len(vals) // 2
    return "(" + tree(vals[:mid]) + " + " + tree(vals[mid:]) + ")"


def projection(k, d, w, labels, protect_bias):
    # Quantize weights, balance each field exactly, then re-project the covariance.
    ticks = np.rint(w * SCALE).astype(np.int64)
    txt = ""
    bias = d.column("biasCor_mu")
    for f, tag in enumerate(np.unique(labels[w != 0])):
        ix = np.flatnonzero((labels == tag) & (w != 0))
        ticks[ix[np.argmax(abs(w[ix]))]] -= sum(ticks[ix])
        a, b = ix[ticks[ix] < 0], ix[ticks[ix] > 0]
        if not len(a) or not len(b) or d.z[a].max() >= d.z[b].min():
            raise ValueError("sign split")
        txt += claim(
            f"{k}_offset_{f}",
            f"{tree(ticks[ix])} == 0 and {literal(max(d.z[a]))} < {literal(min(d.z[b]))}",
            "exact_symbolic",
        )
        if protect_bias:
            resp = tree(f"({ticks[j]})*({literal(bias[j])})" for j in ix)
            txt += claim(f"{k}_response_{f}", f"({resp})^2 < 1000000")
    ratio = ticks / SCALE
    if max(abs(ratio - w)) > 1.0e-11:
        raise ValueError("projection")
    sigma = np.sqrt(ratio @ d.cov @ ratio)
    lo, up = 0, 0
    for h, js in enumerate(batched(np.flatnonzero(ticks), 40)):
        term = list(js)
        value, _, dt, _ = d.contrast(
            np.where(np.isin(np.arange(len(ticks)), term), ratio, 0.0)
        )
        lim = floor(value * 1e8) - 1
        timeline = ceil(dt * 1e8) + 1
        lo += lim
        up += timeline
        mag = tree(
            f"({ticks[j]})*coast({literal(d.mu[j])},{literal(d.z[j])},{literal(d.hel[j])})"
            for j in js
        )
        t = tree(f"({ticks[j]})*ln(1+{literal(d.z[j])})" for j in js)
        txt += claim(
            f"{k}_block_{h}",
            f"""({mag}) > {lim * 10**6}
    and ({t}) < {timeline * 10**6}""",
        )
    return txt, lo, up, ceil(sigma * 10**9) + 1, ticks


def candle(k, d, w, labels, exponent, protect_bias):
    txt, lo, up, error, _ = projection(k, d, w, labels, protect_bias)
    # For q >= -e, the excess over coasting is at most
    # MAG times log integral_0^1 exp(e*t*y)dy plus a nonincreasing term.
    # Its derivative is bounded above by MAG * e * exp(e*t) / 2.
    txt += claim(
        f"{k}_contrast",
        f"""ln(1.706) < 0.535
    and {lo}/100000000 - threshold * {error}/1000000000 >
        (5/ln(10)) * {exponent} * exp({exponent}*0.535) / 2 * {up}/100000000""",
    )
    return txt


def source(args):
    old, d = catalogs(args)
    field = d.column("FIELD", str)
    deep = np.array(["X3" in a or "C3" in a for a in field])
    text = """-- Condition on the released variance of each external linear contrast.
-- For each low-redshift group the coefficient on any intercept is exactly zero.
-- Weights are integer multiples of 1e-14. The first z group is negative.
-- The tested magnitudes, redshifts and weights enter the checked block sums.
-- Non-acceleration implies a nonincreasing residual in flat FLRW.
-- Variance propagation, sign ordering, the monotonicity argument and the
-- Gaussian tail prescription are external. No fit or joint p-value here.
def threshold = 4.2
def coast(m,z,h) = m - 5*ln((1+h)*ln(1+z))/ln(10)
"""
    for tag, data, e in [("dovekie", d, "0.10"), ("yfive", old, "0.03")]:
        text += candle(tag, data, data.weight(), np.zeros(len(data.z)), e, False)
    for k, labels, X in directions(d, field, deep):
        if k == "distinct_props":
            text += candle("guarded", d, protect(d, labels, X), labels, "0.06", True)
    b = Bench(args)
    for case, e in [("official", "0.03"), ("expanded", "0.06")]:
        g = pick(b.blocks[case], (0.706, DH), (2.33, DH))
        left, right = map(literal, g.y)
        s, u = map(literal, np.diag(g.cov))
        text += claim(
            "earlier_" + case,
            f"""1.706 * ({left} - threshold * sqrt({s}))
    > 3.33 * ({right} + threshold * sqrt({u})) * exp({e}*ln(3.33/1.706))""",
        )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "transition.plumb", source(args), "transition.csv")
