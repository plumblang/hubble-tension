"""Sign-aware covering of coefficients for unresolved low-dimensional continuations."""

from collections import Counter

import numpy as np

from cluster_fit import table
from continuation import extension
from family import blocks
from high_forest import Z, variants
from high_separation import pending
from joint import Bench
from predictions import FOREST_CUT
from ratio_boxes import PAD, Field, Survey
from releases import DH, DM, MODELS, Block, options, write
from remainder import Check
from separation import narrow

# isort: split
from histories import basis


class Outside(Check):
    def __init__(self, g, k):
        self.k = k
        m = MODELS[k]
        self.s = g
        self.lo, self.hi, _ = m.box()[:, 1:]
        old = np.array([narrow(m, A) for A in basis(g.z[:-1], m.p, m.n)])
        v, J = extension(m)(np.r_[70.0, np.zeros(len(m.support))])
        far = np.c_[v[:2], J[:2, 1:]]
        self.map = np.concatenate([old, far[:, None, :]], axis=1)
        self.scale = abs(self.map[:, :, 1:]).max(axis=(0, 1))

    def evaluate(self, lo, hi):
        v = self.map @ np.r_[1.0, (lo + hi) / 2]
        w = abs(self.map[:, :, 1:]) @ ((hi - lo) / 2) + PAD
        y = np.stack([np.maximum(0, v - w), v + w])
        if np.min(y[1]) <= 0:
            return "nonpositive"
        span = np.max((hi - lo) * self.scale)
        key, *_ = self.s.restrict(y, depth_limit=6, use_tiles=span <= 0.1)
        return key


def run(b):
    out = b.args.out
    g = Survey(b, supplement=True)
    g.z = np.r_[g.z, Z]
    g.fields = [v for v in g.fields if v.name == "official"]
    g.tiles = g.tiles[:1]
    g.stops = g.stops[:1]
    (lim,) = [
        float(r["limit"])
        for r in table(out / "family.csv")
        if r["model"] == "lcdm" and r["data"] == "official"
    ]
    g.fields.append(
        Field.make("radial_official", dict(blocks(b))["official"], lim, g.z)
    )
    d = next(variants(b.args))
    h = Block(np.full(2, Z), d.y, d.c, np.array([DH, DM]))
    g.fields.append(Field.make("split281", h, FOREST_CUT, g.z))
    done = {r["model"] for r in table(out / "high_separation.csv")}
    rows, cells = [], []
    for k in pending(out):
        if k in done:
            continue
        if len(MODELS[k].support) > 3:
            raise ValueError("no low-dimensional cover for " + k)
        ok, n, leaves = Outside(g, k).search()
        counts = Counter(r[2] for r in leaves)
        print(k, ok, n, counts, flush=True)
        rows.append(
            [
                k,
                "covered" if ok else "open",
                n,
                len(leaves),
                max(len(r[1]) for r in leaves) - 1,
                "|".join(sorted(counts)),
            ]
        )
        cells.extend(leaves)
    write(out / "high_cover.csv", "model result nodes leaves depth keys", rows)
    write(out / "high_cells.csv", "model path obstruction", cells)


if __name__ == "__main__":
    run(Bench(options()))
