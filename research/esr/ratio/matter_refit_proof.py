"""Certify scalar signs and growth residuals of every endpoint in the refit ledger."""

import numpy as np
from scipy.stats import chi2

from cluster_fit import table
from growth_intersection import CUTS, IDS
from matter_limit import terms
from matter_proof import HEADER
from matter_refit import DOF, residuals
from ratio_proof import claim
from releases import Library, options
from tracers import wiggle_cov
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof


def source(a):
    lib = Library(a.std)
    obs = {k: lib.block(v) for k, v in IDS.items()}
    wiggle = wiggle_cov(a)
    text = (
        HEADER.split("claim pressure:")[0]
        + """-- Check the sign condition as in matter.plumb, now point by point.
-- Below limit the residual is a scalar for b<0 and constant when b=0.
-- Growth transfers, ODE and whitening are premises as before.
-- Compare the six sums of squared whitened residuals at one common
-- amplitude. An excess at a minimax point is only a point failure.
"""
    )
    for r in table(a.out / "matter_refit.csv"):
        label = "_".join(r[k] for k in ("law", "branch", "metric"))
        x = np.array([float(r[k]) for k in ("h", "omega", "b", "scale", "sigma8")])
        w, b = x[1:3]
        L = lit(terms(w, b, 0.0)[3] - 1.0e-9)
        text += claim(
            "edge_" + label, f"limit({lit(w)},{lit(b)})>{L}", "certified_quadrature"
        )
        text += claim(
            "scalar_" + label,
            f"{L}>0 and {lit(b)}<=0 and {lit(w)}>0 and {lit(w)}<1 and\n"
            f"    2*{lit(w)}*(1+{L}+{L}^2+{L}^3)>4/3",
            "exact_rational",
        )
        blocks, _, d, _ = residuals(obs, wiggle, x, r["law"])
        cut = (
            chi2.isf(0.0027 / 6, DOF)
            if r["law"] == "wide"
            else np.array(list(CUTS.values()))
        )
        actual = max(e @ e / c for e, c in zip(blocks, cut, strict=True))
        if (
            abs(d - float(r["dust"])) > 1.0e-9
            or abs(float(r["maximum"]) - actual) > 1.0e-7
            or (actual < 1) != (r["inside"] == "1")
        ):
            raise ValueError("changed point")
        for k, e, c, n in zip(CUTS, blocks, cut, DOF, strict=True):
            if len(e) != n:
                raise ValueError("axis count")
            expr = tree([f"({lit(v)})^2" for v in e])
            if e @ e < c:
                title, op = "inside_", "<"
            else:
                title, op = "miss_", ">"
            if k == "said" and r["law"] in ("linear", "quadratic"):
                k = "sixdf"
            text += claim(
                title + label + "_" + k, f"{expr} {op} {lit(c)}", "exact_rational"
            )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "refits.plumb", source(args), "matter_refit_checks.csv")
