"""Passing separate budgets need not imply equal likelihood or indistinguishable data."""

from itertools import batched

import numpy as np
from scipy.special import ndtr

from geometry import calc, scaled, score
from joint import MAIN, Bench
from pair_verify import points
from releases import options, write
from shear_degeneracy import Orbit

# isort: split
from fitting import MAG


def distances(photo, t):
    if photo.sn.cal.any():
        raise ValueError("relative candles only")
    I = Orbit.evaluate(photo.sn.z, t)[1]
    raw = photo.sn.W @ (MAG * np.log(I / photo.sn.z)) - photo.wy
    beta = -photo.proj @ raw
    y = raw + photo.WX @ beta
    if abs(y @ y - photo.direct(Orbit, t)[0]) > 1.0e-7:
        raise ValueError("nuisance projection")
    return y, beta


def contrast(x, y):
    d = y - x
    dist = d @ d
    q = d @ (x + y)
    if abs(q - (y @ y - x @ x)) > 1.0e-8:
        raise ValueError("cost accounting")
    return [x @ x, y @ y, q, dist, ndtr(-np.sqrt(dist) / 2)]


def run(a):
    b = Bench(a)
    c = b.study.cc
    rows = []
    for first, second in batched(points(a.out), 2):
        what = first[1].removesuffix("_low")
        t, A = first[-2:]
        u, B = second[-2:]
        for name in MAIN:
            sn = b.photo(name)
            x, dx = distances(sn, t)
            y, dy = distances(sn, u)
            step = dy[-1] - dx[-1] if sn.step else ""
            rows.append([what, name, "nuisance", *contrast(x, y), dx[0], dy[0], step])

        def clock(v):
            return c.W @ (v[0] / Orbit.evaluate(c.z, v)[0] - c.y)

        rows.append(
            [what, "clocks", "fixed", *contrast(clock(t), clock(u)), "", "", ""]
        )
        for k in ("official", "expanded", "dr16_bao", "dr1_fs_bao", "narrow_split"):
            block = b.blocks[k]
            for label, amps in [("fixed", (A, B)), ("profile", (None, None))]:
                v = []
                h = []
                for theta, amp in zip((t, u), amps, strict=True):
                    p = Orbit.evaluate(block.z, theta)
                    scale, q = score(block, *p, amp)
                    shift = np.where(scaled(block), scale, 1.0) * calc(block, *p)
                    e = block.W @ (shift - block.y)
                    if abs(e @ e - q) > 1.0e-7:
                        raise ValueError("geometry projection")
                    v.append(e)
                    h.append(scale)
                rows.append([what, k, label, *contrast(*v), *h, ""])
    write(
        a.out / "projective_cost.csv",
        "case data scale cost_low cost_high delta d2 error amplitude_low amplitude_high delta_step",
        rows,
    )


if __name__ == "__main__":
    run(options())
