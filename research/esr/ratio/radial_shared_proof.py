"""Check a shared H0 and BAO ruler for the smooth joint points and their target extremes."""

from cluster_fit import table
from radial_evaluate import parameters
from radial_extreme import floor
from radial_fit_proof import continuous, readings
from radial_graph_proof import accepted, product, witness
from radial_joint import FLOOR_BAND
from radial_minimax import Experiment
from radial_network import FIDS, SPEED, TARGET, inputs, label, panels
from releases import MODELS, options
from resolving_proof import curve

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- One BAO scale A=c/(H0*r_d) shared across reductions. A clock
-- predicts H0/r(z), uncorrected inverse measures A*r(z), and the direct
-- BAO coordinates are c/(147.78*A*r(z)). r=H0/H. No template is re-fit.
-- First bound the exact ratio over arbitrary positive absolutely continuous
-- log histories with log slope between zero and two. Use 1.34 reported errors
-- per entry as a discrepancy measure. Then substitute each selected smooth
-- fit at every redshift, allowing 0.00001 for decimal transfer in these
-- residuals only. For the floor witnesses also test 1.34 itself.
-- The budgets and joint optimization are external. See the sibling
-- radial_link geometry, peaks and forest projects for the separate tests.
"""


def selected(a):
    for r in table(a.out / "radial_joint.csv"):
        if (
            r["slope"] == "1"
            and r["mode"] == "linked"
            and (
                r["model"] in ("lcdm", "p1_148", "b4_05_12345")
                or float(r["width"]) <= FLOOR_BAND
            )
        ):
            yield "joint", r
    for r in table(a.out / "radial_extreme.csv"):
        yield r["side"], r


def points(a):
    for law, r in selected(a):
        tag = law + "_" + r["sample"] + "_" + r["model"]
        yield "radial", tag, r["model"], parameters(r), float(r["A"])


def anchors(a, X, c):
    g = floor(a)
    index = {v.key: v for group in X.panels for v in group}
    t = lit(FLOOR_BAND)
    text = ""
    for key, (i, j), v in zip(
        ("minimum", "maximum"), (TARGET, TARGET[::-1]), g.interval(TARGET), strict=True
    ):
        code, ratio = witness(key, X.panels, c, "common", t, g, i)
        z, q = product(key, g, g.path(label(i), label(j)), index, c, t)
        cap = f"1/({q})" if key == "minimum" else q
        text += (
            code
            + z
            + accepted(
                "floor_" + key,
                f"(({ratio})-{lit(v)})^2 < 0.0000001^2 and (({cap})-{lit(v)})^2 < 0.0000001^2",
            )
        )
    return text


def linked(tag, X, k, q, amp, width, value):
    h = q[0]
    scales = {
        g[0].panel: (
            h
            if g[0].panel == "bc03"
            else f"({lit(SPEED)}/({lit(FIDS)}*{lit(amp)}))"
            if g[0].direct
            else amp
        )
        for g in X.panels
    }
    # Use the original shared A in both directions. Do not round a transformed amplitude separately.
    code = readings(
        tag,
        X,
        scales,
        min(width, FLOOR_BAND - 1.0e-5) if width <= FLOOR_BAND else width,
        value,
    )
    return curve(tag, k, q) + code


def source(a):
    data, c = inputs(a.out)
    X = Experiment(dict(panels(data))["all"])
    text = HEADER + anchors(a, X, c)
    for law, r in selected(a):
        k = r["model"]
        tag = law + "_" + r["sample"] + "_" + k
        q = parameters(r)
        text += linked(tag, X, k, q, float(r["A"]), float(r["width"]), r["R"])
        if k.startswith("b4_12"):
            text += continuous(tag, MODELS[k], q)
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "joint_rates.plumb", source(a), "radial_shared_checks.csv")
