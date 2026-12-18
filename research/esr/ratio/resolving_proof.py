"""Recheck the selected triplet against every allowed flat dust-plus-vacuum shape."""

import numpy as np

from cluster_fit import table
from control_design import logs, reference, windows
from control_proof import target
from joint import MAIN
from ratio_proof import claim
from releases import MODELS, options
from resolving import retained
from resolving_refit import BOUND, INDEX, I, J

# isort: split
from monotone import ATOMS, Form
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Inverse-rate integrals over [0.2,0.4], [1.6,1.8], [2.6,2.8].
-- Each history has its own arbitrary constant normalization and log error
-- bounded by 0.005 in each bin. The reference is flat dust and vacuum.
-- For increasing Omega in [0,1], d ln r / d Omega decreases with z.
-- Positive averaging retains this ordering in disjoint windows. Hence
-- the residual ln(candidate/reference) at high z minus that at low z
-- increases with Omega. At a supplied dividing Omega check one signed
-- inequality for each non-empty side, or a common intersection at that
-- Omega. The monotonicity argument, survey transfer, choice of design
-- and fit are external. The checker bounds each integral independently.
def limit = exp(4 * 0.005)
"""
EDGES = [("0.2", "0.4"), ("1.6", "1.8"), ("2.6", "2.8")]


def flat(name, omega):
    return f"def r_{name}(z) = 1/sqrt(1+{lit(omega)}*((1+z)^3-1))\n"


def curve(name, k, t):
    m = MODELS[k]
    if k == "lcdm":
        return flat(name, t[1])
    if isinstance(m, Form):
        terms = " + ".join(
            f"{lit(w)}*({ATOMS[j]})"
            for w, j in zip(t[1:], m.support, strict=True)
            if w > 0
        )
        expr = "1+" + terms
        if m.root == 2:
            expr = f"sqrt({expr})"
        elif m.root != 1:
            raise ValueError("unexpected root")
        return f"def r_{name}(z) = 1/({expr})\n"
    return target(name, k, t)


def bounds(name, means, primitive, precision=2e-7):
    pairs = []
    text = ""
    for i, (a, b) in enumerate(EDGES):
        if primitive:
            expr = f"(radial_{name}({b})-radial_{name}({a}))"
            method = "interval_enclosure"
        else:
            expr = f"integral(t in range({a},{b}),r_{name}(t))"
            method = "certified_quadrature"
        q = means[i] / 5
        if q <= precision:
            raise ValueError("positive integral required")
        lo, hi = (f"{v:.12f}" for v in [q - precision, q + precision])
        text += claim(f"low_{name}_{i}", expr + " > " + lo, method)
        text += claim(f"high_{name}_{i}", expr + " < " + hi, method)
        pairs.append((lo, hi))
    return text, pairs


def decision(name, om, u, v, y, d, miss):
    r = np.log(u / v)
    if abs(np.ptp(r) - 4 * BOUND) < 1.0e-6 or bool(np.ptp(r) > 4 * BOUND) != miss:
        raise ValueError("margin or switch")
    text = claim(
        "domain_" + name, f"{lit(om)} >= 0 and {lit(om)} <= 1", "exact_rational"
    )
    if miss:
        for sign, direction in [(-1, "below"), (1, "above")]:
            if (om == 0 and sign < 0) or (om == 1 and sign > 0):
                continue
            i, j = max(
                ((i, j) for i, j in zip(I, J, strict=True) if (i - j) * sign > 0),
                key=lambda ij: r[ij[0]] - r[ij[1]],
            )
            if r[i] - r[j] <= 4 * BOUND:
                raise ValueError("wrong direction at crossover")
            text += claim(
                f"{direction}_{name}_{i}_over_{j}",
                f"{y[i][0]}*{d[j][0]} > limit*{y[j][1]}*{d[i][1]}",
            )
    else:
        text += claim(
            "overlap_" + name,
            " and ".join(
                f"{y[i][1]}*{d[j][1]} < limit*{y[j][0]}*{d[i][0]}"
                for i, j in zip(I, J, strict=True)
            ),
        )
    return text


def source(a):
    data = retained(a)
    rows = {
        r["model"]: r
        for r in table(a.out / "resolving_detail.csv")
        if r["choice"] == "most" and float(r["log_bound"]) == BOUND
    }
    if set(data) != {(s, k) for s in MAIN for k in rows}:
        raise ValueError("missing design")
    text = HEADER
    nodes = windows(64)
    evaluate = reference(64)
    for k, row in rows.items():
        misses = []
        for s, label in zip(MAIN, ("common", "step"), strict=True):
            name = s + "_" + k
            ref = "ref_" + name
            om = float(row["omega_" + label])
            t = data[s, k][1]
            u = np.exp(logs(MODELS[k], t, nodes)[INDEX])
            v = np.exp(evaluate(np.array(INDEX), np.array(om)))
            miss = float(row[label + "_bound"]) > BOUND
            misses.append(miss)
            text += curve(name, k, t) + flat(ref, om)
            a1, y = bounds(name, u, bool(getattr(MODELS[k], "n", 0)))
            a2, d = bounds(ref, v, False)
            text += a1 + a2 + decision(name, om, u, v, y, d, miss)
        if int(all(misses)) != int(row["separated"]):
            raise ValueError("calibration decision")
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "forecast.plumb", source(a), "resolving_checks.csv")
