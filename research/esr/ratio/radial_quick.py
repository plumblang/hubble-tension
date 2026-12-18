"""Replay the ratio from two archived numeric matrices without the catalogue cache."""

from hashlib import sha256

import numpy as np

from cluster_fit import table
from direct import P95, Pair, limits
from radial_network import inputs, run
from releases import HERE, options

FILES = {
    "radial_inputs": "bfd6374ca5fafe3313bf3224e493bad5029f876bdf07910e931b7ba6c946550c",
    "radial_cov": "e7a0d0b31066151afe213493debfc8ee71249e4616d27635468af8df03b78008",
}


def replay(a):
    for stem, expected in FILES.items():
        filename = stem + ".csv"
        data = (HERE / "results" / filename).read_bytes()
        if sha256(data).hexdigest() != expected:
            raise ValueError("changed radial reduction " + stem)
        with (a.out / filename).open("xb") as f:
            f.write(data)
    panels, C = inputs(a.out)
    for key, j, name in [("narrow", 5, "dr2_narrow"), ("official", 4, "dr2")]:
        x, y = panels[key][1], panels[key][j]
        covariance = np.array([[C[key, r, c] for c in [j, 1]] for r in [j, 1]])
        p = Pair(key, (x.z, y.z), np.array([y.value, x.value]), covariance, "archived")
        lo, hi = p.bounds(P95)
        A, B = limits(p.z)
        (r,) = [
            row for row in table(HERE / "results" / "ratios.csv") if row["data"] == name
        ]
        values = [
            float(r[j])
            for j in ("R", "lo95", "hi95", "target0to2_lo95", "target0to2_hi95")
        ]
        np.testing.assert_allclose(
            [p.value, lo, hi, lo * A, hi * B], values, rtol=0, atol=1.0e-8
        )
        print(
            f"{key} H({x.z:.3f})/H({y.z:.3f}) = {p.value:.6f}, Gaussian 95% [{lo:.6f}, {hi:.6f}]"
        )
        print(f"  H(0.7)/H(1.5) with slope in [0,2] [{A * lo:.6f}, {B * hi:.6f}]")
    run(a)
    print("Simultaneous 95% envelopes with log slope in [0,2]")
    for q in table(a.out / "radial_network.csv"):
        if (
            q["band"] == "union95"
            and q["slope"] == "bounded"
            and q["panels"] in ("all", "remove_neighbourhood")
            and q["scale"] in ("free", "contrasts")
        ):
            print(
                f"  {q['panels']} {q['scale']} (n={q['n']}) [{q['low']}, {q['high']}]"
            )


if __name__ == "__main__":
    replay(options())
