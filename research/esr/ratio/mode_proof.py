"""Growth witnesses at the five adjusted points and the narrower initial conditions."""

from types import SimpleNamespace

import numpy as np

from cluster_fit import table
from control_growth import Field
from growth_intersection import CUTS, IDS, cases, design, solve
from growth_proof import HEADER, block, case, negative, positive
from releases import MODELS, Library, options
from tracers import wiggle_cov

# isort: split
from growth import Background
from resolution import extra, proof

INTRO = """-- Whitened matrices evaluated by growth_intersection.design.
-- For zero and half use D=x+y and F=y or F=x/2+y respectively.
-- At the adjusted point use the original interval [1/2,3/2].
"""


def definitions(row, blocks):
    text = ""
    for key, M in blocks.items():
        rows = [dict(zip(("D", "F", "constant"), map(str, t), strict=True)) for t in M]
        text += block(f"{case(row)}_{key}", rows)
    return text


def source(a):
    lib = Library(a.std)
    obs = {k: lib.block(n) for k, n in IDS.items()}
    w = wiggle_cov(a)
    text = (
        INTRO
        + HEADER[HEADER.index("-- The background") : HEADER.index("-- The nonnegative")]
    )
    prior = {
        (case(r), r["local"]): r
        for r in table(a.out / "regular_initial.csv")
        if r["limits"] == "nominal"
    }
    for tag, s, k, law, bg in cases(a):
        _now, _y, blocks = design(bg, obs, w)
        row = {"stage": tag, "sample": s, "model": k, "law": law}
        text += definitions(row, blocks)
        for label, u in [("zero", 0.0), ("half", 0.5)]:
            cone = u, 1.0
            f = solve(blocks, cone=cone)
            d, v = f.initial
            initial = np.clip(v / d, *cone)
            prompt = dict(
                row,
                choice=label,
                initial=str(initial),
                displacement=str(d),
                velocity=str(v),
                tilt1=str(f.tilt[0]),
                tilt2=str(f.tilt[1]),
            )
            budgets = [
                {"data": n, "weight": str(lam), "cut": str(CUTS[n])}
                for n, lam in zip(blocks, f.weights, strict=True)
            ]
            result = prior[case(row), "said" if not u else "said_half"]
            if abs(float(result["max_cost"]) - f.maximum) > 1e-7:
                raise ValueError("growth cost")
            text += (positive if result["status"] == "inside" else negative)(
                prompt, budgets, cone
            )
    for r in table(a.out / "growth_adjust.csv"):
        if r["seed"] == "open":
            continue
        k = r["model"]
        t = np.array([float(r[p]) for p in ("h", "p1", "p2", "p3") if r[p]])
        fit = SimpleNamespace(model=MODELS[k], theta=t, amp=[float(r["amplitude"])])
        bg = (Background if k == "lcdm" else Field)(
            r["law"], fit, t[1] if k != "fluid" else 0.30
        )
        now, _, blocks = design(bg, obs, w)
        init = float(r["initial"])
        d = float(r["sigma"]) / (now @ np.array([1.0, init]))
        prompt = dict(
            r,
            stage="adjusted_" + r["stage"],
            choice=r["freedom"],
            displacement=str(d),
            velocity=str(d * init),
        )
        text += definitions(prompt, blocks)
        text += positive(prompt, [{"data": n, "cut": str(CUTS[n])} for n in blocks])
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "modes.plumb", source(a), "mode_checks.csv")
