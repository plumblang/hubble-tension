"""Check the equality witnesses at finite tolerance and the stipulated kinetic signs."""

import numpy as np

from cluster_fit import table
from control_proof import bracket, target
from joint import MAIN
from local_law import FIRST
from local_law import case as certificate
from menu_summary import snapshot
from ratio_proof import claim
from releases import MODELS, options
from window_recovery import observable

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Retrospective reverse forecast. Fixed Lambda data for the three
-- redshift windows of width 0.2 centered at 0.3, 1.2 and 2.7. The
-- interval integral or exact polynomial primitive lies within the
-- recorded bounds. Both ends must agree to 0.00001 in D_H/r_d with
-- the same three tabulated means. For ratios only, remove a single common
-- multiplier from the three means, leaving both ratios unchanged.
-- Same_ruler has no such multiplier. Check feasibility at these points
-- only. Neither model selection nor off-curve transfer is established.
"""


def enclose(name, A, q, exact=False):
    text = ""
    for j, expect in enumerate(q):
        txt, (lo, hi) = bracket(name, j, expect / A, exact, radius=5e-8)
        text += txt + claim(
            f"match_{name}_{j}",
            f"{lit(A)} > 0 and 5*{lit(A)}*{lo} > {lit(expect)}-0.00001 and "
            f"5*{lit(A)}*{hi} < {lit(expect)}+0.00001",
            "exact_rational",
        )
    return text


def source(a):
    ref = {
        s: (t, A) for l, s, k, t, A in snapshot(a) if l == "continued" and k == "lcdm"
    }
    text = HEADER + FIRST
    values = {}
    for s in MAIN:
        t, A = ref[s]
        values[s] = np.exp(observable(MODELS["lcdm"], np.r_[t, A], 64))
        name = "reference_" + s
        text += f"def r_{name}(z) = 1/sqrt(1+{lit(t[1])}*((1+z)^3-1))\n"
        text += enclose(name, A, values[s])
    for r in table(a.out / "window_recovery.csv"):
        k, s, law, mode = (r[j] for j in ("model", "sample", "law", "mode"))
        if r["seed"] == "open":
            continue
        t = np.array(
            [float(r[p]) for p in ["h", *[f"p{i}" for i in range(1, 13)]] if r[p]]
        )
        name = f"{k}_{law}_{mode}_{s}"
        text += target(name, k, t)
        A = float(r["amplitude"])
        if mode == "ratios":
            A *= np.exp(-float(r["log_scale"]))
        text += enclose(name, A, values[s], bool(MODELS[k].n))
        if law == "continued":
            continue
        if MODELS[k].n:
            text += certificate(law, mode + "_" + s, k, t)
        elif k == "cpl":
            text += claim(
                f"positive_{name}",
                f"1+({lit(t[2])})>0 and 1+({lit(t[2])})+({lit(t[3])})*281/381>0",
                "exact_rational",
            )
        elif k == "fluid":
            c = lit(t[1])
            p = lit(t[2])
            text += claim(
                f"positive_{name}",
                f"({c})*({p}) > 0.75 and ({c})*({p})*exp(({p}-3)*ln(3.81))>0.75",
            )
        else:
            raise ValueError("matter hypothesis")
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "fits.plumb", source(args), "window_checks.csv")
