"""Replay signed cost bounds from stored weights, without a solver."""

from collections import defaultdict
from decimal import Decimal, localcontext
from functools import lru_cache
from math import sqrt

import numpy as np

from cluster_fit import table
from joint import MAIN, Bench
from radial_gate import Gates
from radial_training import Training, bands, targets
from ratio_proof import claim
from releases import MODELS, options
from resolving_simplex import Panel
from transition_proof import tree

# isort: split
from render import literal as lit
from resolution import extra, proof

HEADER = """-- Test whether a shared history can fit the rate bands, candles and clocks
-- in flat GR with conserved matter and a canonical scalar. No new likelihood.
-- Numerical projection onto the calibrated 80-node training coordinates,
-- construction of the necessary inequalities Lx>=b, and assembly of
-- S = w.y + v.b and q = w.C + v.L are premises. The generator recomputes
-- the projections from nonnegative multipliers and the original panels.
-- It checks all feature intervals with independent decimal calculations.
-- If ||w||<=1 and v>=0, ||y-Cx|| >= w.(y-Cx) >= S-q.x.
-- Check the norm and the lower bound over the projected enclosing box.
-- A bound below the budget has no implication of feasibility.
claim tangent: forall a in [0,100], forall p in [0,100],
    p^3 - 3*a^2*p + 2*a^3 == (p-a)^2*(p+2*a)
  expect conditional_result
  by exact_symbolic
claim product_bound: forall x in [0,200], forall h in [0,500],
    forall l in [0,200], forall p in [0,500],
    x*h-l*h-p*x+l*p == (x-l)*(h-p)
  expect conditional_result
  by exact_symbolic
"""
EXACT = "exact_rational"


@lru_cache(131072)
def dex(v):
    return Decimal(str(float(v)))


def dec(x):
    return format(x, "f")


def projection(M, b, weights):
    coeff = [Decimal(0)] * M.shape[1]
    c = Decimal(0)
    for i, w in weights.items():
        if not 0 <= i < len(b):
            raise ValueError("wrong coordinate")
        q = dex(w)
        c += q * dex(b[i])
        row = M[i]
        for j in np.flatnonzero(row):
            coeff[j] += q * dex(row[j])
    return c, coeff


def load(a, name, fields, *, positive=False):
    out = defaultdict(dict)
    for r in table(a.out / ("radial_training_" + name + ".csv")):
        key = tuple(r[k] for k in fields)
        i = int(r["row"])
        v = float(r["weight"])
        if i in out[key] or v == 0 or not np.isfinite(v) or (positive and v < 0):
            raise ValueError("invalid multiplier")
        out[key][i] = v
    return out


def audit(test, case, programs, obs, width):
    class Bounds:
        j = 0

        def limits(self, T):
            y = []
            p = test.poly
            axis = 0 if self.j == 0 else 2
            for index, row in enumerate(T):
                for sign in (1, -1):
                    key = case, str(self.j)
                    c, d = projection(p.L, p.b, programs.pop(key))
                    for a, b, u in zip(row, d, p.max, strict=True):
                        c += min(Decimal(0), sign * dex(a) - b) * dex(u)
                    threshold = sign * test.intervals[axis + self.j % 2][index]
                    if c - dex(threshold) < Decimal("1.e-8"):
                        raise ValueError(
                            ("invalid linear enclosure", case, self.j, c, threshold)
                        )
                    y.append(sign * threshold)
                    self.j += 1
            return np.array(y).reshape(-1, 2).T

    checked = bands(Bounds(), test.Y, test.R, obs, width)
    for v, w in zip(test.intervals, checked, strict=True):
        if not np.array_equal(v, w):
            raise ValueError("interval transfer")


def certificate(tag, record, test, s, v, w):
    C, y = test.system(s)
    a, p = projection(C, y, w)
    b, q = projection(test.L, test.b, v)
    lo, hi = test.box
    S = a + b
    coeff = [x + y for x, y in zip(p, q, strict=True)]
    norm = tree(f"({lit(x)})^2" for x in w.values())
    text = claim("unit_" + tag, norm + " < 1", EXACT)
    terms = []
    # Split the independent support into short interval claims. Round each
    # partial upper endpoint outwards, leaving room for interval arithmetic.
    for i in range(0, len(coeff), 10):
        group = range(i, min(i + 10, len(coeff)))
        axes = "".join(f"forall x{j} in [{lit(lo[j])},{lit(hi[j])}], " for j in group)
        expr = tree(f"({dec(coeff[j])})*x{j}" for j in group)
        bound = sum(
            max(coeff[j] * dex(lo[j]), coeff[j] * dex(hi[j])) for j in group
        ) + Decimal("1.e-10")
        terms.append("(" + dec(bound) + ")")
        text += claim(f"support_{tag}_{i}", axes + expr + " < " + dec(bound))
    value = sqrt(float(record["lower"])) - 1.0e-7
    if value <= 0:
        raise ValueError("need positive bound")
    text += claim(f"cost_{tag}", f"({dec(S)}) - {tree(terms)} > {lit(value)}", EXACT)
    if record["excluded"] == "1":
        text += claim(
            f"exceeds_{tag}", f"{lit(value)}^2 > {lit(test.panel.cuts[s])}", EXACT
        )
    return text


def source(a):
    p = Panel(Bench(a))
    front = Gates(a)
    programs = load(a, "ranges", ("case", "target"), positive=True)
    weights = load(a, "weights", ("case", "sample", "type"))
    boxes = defaultdict(list)
    for r in table(a.out / "radial_training_box.csv"):
        values = boxes[r["case"]]
        if int(r["coordinate"]) != len(values):
            raise ValueError("bad coordinate order")
        values.append((float(r["lower"]), float(r["upper"])))
    features = defaultdict(list)
    for r in table(a.out / "radial_training_features.csv"):
        values = features[r["case"], r["basis"]]
        if int(r["node"]) != len(values):
            raise ValueError("bad order")
        values.append(float(r["bound"]))
    rows = {(r["case"], r["sample"]): r for r in table(a.out / "radial_training.csv")}
    text = HEADER
    # An inverse measurement at 0.51 encloses A by the assumed slope.
    datum = front.data["dr1"][0]
    if datum.direct or datum.z != 0.51:
        raise ValueError("scale anchor")
    text += claim(
        "normalization",
        f"{lit(datum.value)} - 2*{lit(datum.sd)} > 10 and ({lit(datum.value)} + 2*{lit(datum.sd)})*1.51^2 < 60",
        EXACT,
    )
    for i, (k, d, width, segment, phase, _) in enumerate(targets(a)):
        case = str(i)
        if width > 2:
            raise ValueError("unjustified normalization")
        m = MODELS[k]
        front.configure(m, d, width, segment)
        supplied = []
        for name in ("Y", "U", "H", "K"):
            for side in ("min", "max"):
                values = features.pop((case, name + "_" + side))
                supplied.append(values[0] if name == "K" else np.array(values))
        test = Training(front, p, m, width, tuple(supplied))
        audit(test, case, programs, p.c, width)
        if not np.array_equal(np.array(boxes.pop(case)).T, test.box):
            raise ValueError("different projection box")
        for s, sample in enumerate(MAIN):
            record = rows.pop((case, sample))
            if (
                float(record["width"]),
                record["model"],
                record["phase"],
                float(record["dust"]),
            ) != (width, k, phase, d):
                raise ValueError("different fit")
            v, w = [weights.pop((case, sample, label)) for label in ("cut", "residual")]
            if min(v.values()) <= 0:
                raise ValueError("negative weight")
            text += certificate(f"case{i}_{sample}", record, test, s, v, w)
    if programs or weights or rows or features or boxes:
        raise ValueError("unused projection")
    return text


if __name__ == "__main__":
    a = options(extra)
    with localcontext() as ctx:
        ctx.prec = 120
        proof(a, "training.plumb", source(a), "radial_training_checks.csv")
