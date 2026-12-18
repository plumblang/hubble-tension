"""Exclude missed islands beyond conservative rounded projection limits and design windows."""

from functools import lru_cache
from itertools import combinations

import numpy as np

from cluster_fit import table
from joint import Bench
from published_shapes import NAMES, logF, value
from ratio_boxes import Survey
from releases import MODELS, options, write

STEP = 2e-5
PANELS = ("BAO", "all")
CENTRES = np.arange(2, 25) / 10


def keep(b, panel):
    s = Survey(b, supplement=True)
    s.fields = [f for f in s.fields if f.name in ("unified", "mgs")]
    tiles = {"lya"}
    if panel == "BAO":
        s.angular = (0.0, 1e10)
    else:
        tiles.add("lrg2_wide")
    s.tiles = [g for g in s.tiles if g.key in tiles]
    s.stops = [np.searchsorted(s.z, t.z) for t in s.tiles]
    return s


def mesh(k, z):
    # r decreases with the shape coefficient. Use endpoint values and
    # separately bound midpoint integration error for each endpoint.
    limits = np.r_[0.0, z]
    counts = np.ceil(np.diff(limits) * 4096).astype(int)
    widths = np.repeat(np.diff(limits) / counts, counts)
    j = np.cumsum(counts) - 1
    mid = np.cumsum(widths) - widths / 2
    x = 1 + z[-1]

    @lru_cache(maxsize=500)
    def endpoint(p):
        r = np.exp(-logF(k, z, p) / 2)
        d = np.cumsum(widths * np.exp(-logF(k, mid, p) / 2))[j]
        if k == "lcdm":
            curvature = 0.75 * (3 * p * x * x) ** 2 + 3 * p * x
        elif k == "exponential":
            curvature = p * p / 4
        else:
            l = 1 + p * np.log(x)
            y1 = max(1.0, x ** (p - 1)) * l
            y2 = max(1.0, x ** (p - 2)) * (abs(p - 1) * l + p)
            curvature = y1 * y1 / 4 + y2 / 2
        err = 1e-8 + curvature * z * widths.max() ** 2 / 24
        return r, d, err

    def outer(a, b):
        r, d, e = endpoint(b)
        R, D, E = endpoint(a)
        return np.array(
            [[np.maximum(0.0, r - 1e-8), np.maximum(0.0, d - e)], [R + 1e-8, D + E]]
        )

    return outer


def cover(s, k, span):
    Y = mesh(k, s.z)
    stack = [("r", *span)]
    while stack:
        path, a, b = stack.pop()
        decision, _, _ = s.restrict(Y(a, b), depth_limit=16)
        if not decision and len(path) <= 30:
            mid = (a + b) / 2
            stack.extend([(path + "0", a, mid), (path + "1", mid, b)])
            continue
        yield [path, format(a, ".17g"), format(b, ".17g"), decision or "open"]
        if not decision:
            return


def forecast(bounds):
    t, w = np.polynomial.legendre.leggauss(32)
    for width in [0.0, 0.2]:
        z = CENTRES[:, None] + width * t / 2
        r = {}
        for k, edges in bounds.items():
            r[k] = np.array([np.exp(-logF(k, z, p) / 2) @ (w / 2) for p in edges[::-1]])
        for i, j in combinations(range(len(CENTRES)), 2):
            if CENTRES[j] - CENTRES[i] < width - 1e-9:
                continue
            prediction = np.array([r[k][:, j] / r[k][:, i] for k in NAMES])
            if (prediction[:, 0] > prediction[:, 1]).any():
                raise ValueError("parameter ordering")
            a, b, c = prediction
            up = min(b[0], c[0]) / a[1]
            down = a[0] / max(b[1], c[1])
            gap = np.log(max(1.0, up, down))
            yield [width, CENTRES[i], CENTRES[j], *prediction.flatten(), gap, gap / 6.0]


def run(b):
    out = b.args.out
    components = table(out / "published_regions.csv")
    meshes, summary, windows = [], [], []
    for panel in PANELS:
        s = keep(b, panel)
        bounds = {}
        for k in NAMES:
            (c,) = [r for r in components if r["panel"] == panel and r["model"] == k]
            lo, hi = MODELS[k].box()[:2]
            a, h = float(c["lower"]) - STEP, float(c["upper"]) + STEP
            bounds[k] = [a, h]
            for label, span in [("low", (lo[1], a)), ("high", (h, hi[1]))]:
                leaves = list(cover(s, k, span))
                print(panel, k, label, len(leaves), leaves[-1][-1], flush=True)
                meshes.extend([[panel, k, label, *v] for v in leaves])
                if leaves[-1][-1] == "open":
                    raise ValueError((panel, k, label, leaves[-1]))
            summary.append([panel, k, a, h, value(k, h), value(k, a)])
        windows.extend([[panel, *r] for r in forecast(bounds)])
    write(out / "published_outer.csv", "panel model lower upper R_min R_max", summary)
    write(
        out / "published_cells.csv",
        "panel model side path lower upper obstruction",
        meshes,
    )
    write(
        out / "published_windows.csv",
        "panel width low high lcdm_lo lcdm_hi exp_lo exp_hi index_lo index_hi min_log_gap log_sigma",
        windows,
    )


if __name__ == "__main__":
    run(Bench(options()))
