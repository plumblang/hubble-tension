"""A three-window inequality for the whole positive quadratic/cubic rate cone."""

import numpy as np

from control_design import logs, windows
from joint import MAIN
from ratio_proof import claim
from releases import MODELS, options
from resolving import retained
from resolving_proof import EDGES, INDEX, bounds, flat

# isort: split
from resolution import extra, proof

HEADER = """-- E(z) = 1 + a*((1+z)^2-1) + b*((1+z)^3-1), a,b >= 0.
-- In a window, let Y be the reciprocal of the mean of 1/E.
-- The harmonic mean is superadditive and the arithmetic mean is an
-- upper bound. Hence each outer Y is bounded below by the same
-- combination of the component harmonic means and the middle Y is
-- bounded above by the combination of the arithmetic means.
-- For a match with any scale, the three m_i Y_i must agree within a
-- factor exp(0.02) even allowing both rate predictions 0.005 in ln units.
-- Weight the low and high bins by 0.256 and 0.744. Check a violation
-- for every coefficient separately. The mean inequalities and their
-- use for arbitrary coefficients are mathematical premises.
def weight = 0.256
def allowance = exp(0.02)
"""


def source(a):
    t = retained(a)
    text = HEADER
    nh = {0: ["1", "1", "1"]}
    z, w = windows(64)
    for j in (2, 3):
        text += f"def atom{j}(z)=(1+z)^{j}-1\n"
        coeff = []
        for i, (low, high) in enumerate(EDGES):
            atom = f"atom{j}(z)"
            if i == 1:
                edge = (((1 + z[INDEX[i]]) ** j - 1) @ w) + 1e-5
                coeff.append(f"{edge:.9f}")
            else:
                atom = "1/" + atom
                edge = 1 / ((1 + z[INDEX[i]]) ** j - 1) @ w + 1.0e-5
                coeff.append(f"(1/{edge:.9f})")
            text += claim(
                f"bound_{i}_{j}",
                f"integral(z in range({low},{high}),{atom}) < {edge:.9f}/5",
                "certified_quadrature",
            )
        nh[j] = coeff
    for s in MAIN:
        v = t[s, "lcdm"][1]
        y = np.exp(logs(MODELS["lcdm"], v, (z, w))[INDEX])
        name = "reading_" + s
        text += flat(name, v[1])
        fence, u = bounds(name, y, False)
        text += fence
        for j, (h, m, k) in nh.items():
            text += claim(
                f"contrast_{s}_{j}",
                f"weight*{u[0][0]}*{h}+(1-weight)*{u[2][0]}*{k} > allowance*{u[1][1]}*{m}",
            )
    return text


if __name__ == "__main__":
    a = options(extra)
    proof(a, "harmonic.plumb", source(a), "resolving_harmonic_checks.csv")
