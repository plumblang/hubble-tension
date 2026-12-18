"""Exact a posteriori checks on the profiled shear costs at specified ratios."""

import numpy as np

from cluster_fit import table
from ratio_proof import claim
from releases import options
from shear_data import load
from shear_inputs import VECTORS
from shear_score import Contrast
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- DES Y3 gammat and COVMAT. Small-angle source bins 3 and 4
-- and lens bins 1 and 2. Coordinate order fixed in shear_data.py.
-- Coefficients below are the decimal representations of the published
-- binary values. One arbitrary lens amplitude at each angle. Assumptions
-- on angular weights, transfer, calibration, covariance and the specified
-- predictions are external. This checks costs, not global minima.
-- Let Y=1e4 D y and C=1e8 D V D^T where D=[Id,-diag(R)].
-- The positive weights u give scaled Gershgorin discs bounded below
-- by 1/250. For approximate solution x the exact cost is bounded below
-- by L=x^T(2Y-Cx), above by L+250||Y-Cx||^2. See METHODS.
"""


def measured(tag, p):
    n = len(p.group)
    text = ""
    for i in range(n):
        text += f"def {tag}_y{i}(r) = 10000*({lit(p.y[i])}-r*({lit(p.y[i + n])}))\n"
        for j in range(i + 1):
            text += f"""def {tag}_cov{i}_{j}(r,t) = 100000000*(
    {lit(p.c[i, j])}-r*({lit(p.c[n + i, j])})-t*({lit(p.c[i, n + j])})+r*t*({lit(p.c[n + i, n + j])}))
"""
    return text


def equations(tag, p, name, r, q):
    v = tag + "_" + name
    n = len(p.group)
    D = np.c_[np.eye(n), -np.diag(r[p.group])]
    C = 1.0e8 * (D @ p.c @ D.T)
    Y = 1.0e4 * D @ p.y
    H = 2 * np.diag(C.diagonal()) - abs(C)
    u = np.linalg.solve(H, np.ones(n))
    x = np.linalg.solve(C, Y)
    if u.min() <= 0 or abs(x @ Y - q) > 1.0e-6:
        raise ValueError((v, u.min(), x @ Y, q))
    text = f"\ndef {v}_b0 = {lit(r[0])}\ndef {v}_b1 = {lit(r[1])}\n"
    for i, g in enumerate(p.group):
        text += f"""def {v}_y{i} = {tag}_y{i}({v}_b{g})
def {v}_u{i} = {lit(round(u[i], 6))}
def {v}_x{i} = {lit(round(x[i], 10))}
"""
        for j in range(i + 1):
            text += f"def {v}_c{i}_{j} = {tag}_cov{i}_{j}({v}_b{g},{v}_b{p.group[j]})\n"
    lower, rem = [], []
    for i in range(n):
        u0 = f"{v}_u{i}"
        line = [f"{v}_c{max(i, j)}_{min(i, j)}" for j in range(n)]
        bound = tree([f"abs({c})*{v}_u{j}" for j, c in enumerate(line) if i != j])
        prod = tree([f"{c}*{v}_x{j}" for j, c in enumerate(line)])
        text += claim(
            f"{v}_row{i}",
            f"{u0}>0 and ({line[i]}-1/250)*{u0}>{bound}",
            "exact_rational",
        )
        text += f"def {v}_e{i} = {v}_y{i}-({prod})\n"
        lower.append(f"({v}_y{i}+{v}_e{i})*{v}_x{i}")
        rem.append(f"{v}_e{i}^2")
    text += f"def {v}_lower = {tree(lower)}\ndef {v}_error = {tree(rem)}\n"
    text += claim(
        f"{v}_cost", f"abs({v}_lower-({lit(q)})) < 1/1000000", "exact_rational"
    )
    text += claim(f"{v}_norm", f"{v}_error < 1/1000000000000", "exact_rational")
    text += claim(f"{v}_correction", f"250*{v}_error < 1/1000000000", "exact_rational")
    return text


def source(a):
    text = HEADER
    for key in VECTORS:
        p = Contrast.read(load(a, key), "small")
        text += measured(key, p)
        f = [
            r
            for r in table(a.out / "shear_ratios.csv")
            if r["selection"] == key and r["angles"] == "small"
        ]
        text += equations(
            key,
            p,
            "fit",
            np.array([float(r["best"]) for r in f]),
            float(f[0]["joint_cost"]),
        )
        for r in table(a.out / "shear_sensitivity.csv"):
            if (
                r["selection"] == key
                and r["law"] == "continued"
                and r["sample"] == "des_step"
                and r["mode"] in ("central", "surface")
                and r["model"] in ("lcdm", "b4_05_12345")
            ):
                label = (
                    ("lambda" if r["model"] == "lcdm" else "quintic") + "_" + r["mode"]
                )
                text += equations(
                    key,
                    p,
                    label,
                    np.array([float(r["beta1"]), float(r["beta2"])]),
                    float(r["small"]),
                )
    return text


if __name__ == "__main__":
    args = options(extra)
    proof(args, "shear.plumb", source(args), "shear_checks.csv")
