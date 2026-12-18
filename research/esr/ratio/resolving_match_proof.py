"""Re-integrate all fitted inverse rates and check both mock decision thresholds."""

import numpy as np

from cluster_fit import table
from control_design import logs, windows
from joint import MAIN
from ratio_proof import claim
from releases import MODELS, options
from resolving import retained
from resolving_proof import INDEX, bounds, curve

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Two sets of hypothetical central readings from the continued
-- reference fits. Fit each law under both supernova calibration policies.
-- Use free scale for these three synthetic inverse-rate windows. Log
-- half-width 0.005 for a match, 0.010 if the reference is allowed its
-- own band. Test the fitted scale for a witness, or exhibit a pair
-- whose ratio misses for every scale at that point. The physical bin
-- response, fit and other constraints are separate.
def match_factor = exp(0.005)
def overlap_factor = exp(0.010)
"""


def read(r):
    return np.array(
        [float(r[key]) for key in ["h", *[f"p{i}" for i in range(1, 13)]] if r[key]]
    )


def source(a):
    data = retained(a)
    text = HEADER
    nodes = windows(64)
    controls = {}
    for mock in MAIN:
        t = data[mock, "lcdm"][1]
        v = np.exp(logs(MODELS["lcdm"], t, nodes)[INDEX])
        label = "target_" + mock
        text += curve(label, "lcdm", t)
        fence, pairs = bounds(label, v, False, precision=2.0e-8)
        controls[mock] = v, pairs
        text += fence
    pending = {(mock, s, k) for mock in MAIN for s, k in data}
    for row in table(a.out / "resolving_joint.csv"):
        mock, s, k = [row[c] for c in ("mock", "sample", "model")]
        pending.remove((mock, s, k))
        if row["cluster_ok"] != "1":
            raise ValueError("missing gas check")
        v, d = controls[mock]
        key = mock + "_" + s + "_" + k
        t = read(row)
        m = MODELS[k]
        u = np.exp(logs(m, t, nodes)[INDEX])
        if (
            max(abs(u - [float(row[c]) for c in ("pred_low", "pred_mid", "pred_high")]))
            > 1.0e-9
        ):
            raise ValueError("wrong rates")
        text += curve(key, k, t)
        exact = bool(getattr(m, "n", 0))
        fence, y = bounds(key, u, exact, precision=1.0e-9 if exact else 1.0e-7)
        text += fence
        A = lit(row["scale"])
        i, j = np.argmax(u / v), np.argmin(u / v)
        for flag, factor in [
            ("matches", "match_factor"),
            ("overlaps", "overlap_factor"),
        ]:
            if row[flag] == "1":
                msg = " and ".join(
                    f"{A}*{lo}*{factor} > {b} and {A}*{hi} < {l}*{factor}"
                    for (lo, hi), (l, b) in zip(y, d, strict=True)
                )
                prefix = "accept_"
            else:
                msg = f"{y[i][0]}*{d[j][0]} > {factor}^2*{y[j][1]}*{d[i][1]}"
                prefix = "miss_"
            text += claim(prefix + flag + "_" + key, msg)
    if pending:
        raise ValueError("missing synthetic point")
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "imitate.plumb", source(a), "resolving_match_checks.csv")
