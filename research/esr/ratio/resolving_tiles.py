"""Tighten the profile bounds for close synthetic experiments."""

import numpy as np
from scipy.spatial import ConvexHull

from cluster_fit import Q, baseline, convention, table
from cluster_strict import profiles
from gas_data import gas
from high_forest import variants
from high_separation import Extended
from joint import Bench
from ratio_boxes import Survey, Tile
from releases import options, write
from resolving_cone import TRIALS
from resolving_screen import Additional, Gas
from resolving_simplex import Panel


def perimeter(tile, n):
    # On a sub-square the discrepancy between the bilinear interpolant
    # and either triangular plane is bounded by |mixed|/(4 n^2).
    x, y = [grid * s for grid, s in zip(tile.grid, tile.factors, strict=True)]
    z = tile.values - tile.budget - 1e-9
    pts = [np.array([x[i], y[j]]).T for i, j in [np.nonzero(z <= 0)]]
    corners = np.stack([z[:-1, :-1], z[1:, :-1], z[:-1, 1:], z[1:, 1:]])
    ix, iy = np.nonzero((corners.min(0) <= 0) & (corners.max(0) > 0))
    u = np.linspace(0, 1, n + 1)
    v = u[:, None]
    a, b, c, d = corners[:, ix, iy, None, None]
    delta = np.abs(a - b - c + d) / (4 * n * n)
    Z = (1 - v) * ((1 - u) * a + u * c) + v * ((1 - u) * b + u * d) - delta

    # Every feasible grid vertex is covered by its row's extremes.
    # Use all edge crossings, including the triangulation diagonals.
    def add(j, A, B):
        pts.append(
            np.array(
                [
                    x[ix[j]] + A * (x[ix[j] + 1] - x[ix[j]]),
                    y[iy[j]] + B * (y[iy[j] + 1] - y[iy[j]]),
                ]
            ).T
        )

    for edge in (0, n):
        j, r = np.nonzero(Z[:, :, edge] <= 0)
        add(j, u[r], u[edge])
    for da, db in [(0, 1), (1, 0), (1, 1)]:
        low = Z[:, : n + 1 - da, : n + 1 - db]
        high = Z[:, da:, db:]
        j, r, t = np.nonzero((low <= 0) != (high <= 0))
        frac = low[j, r, t] / (low[j, r, t] - high[j, r, t])
        add(j, (r + da * frac) / n, (t + db * frac) / n)
    return np.vstack(pts)


def hull(points):
    poly = ConvexHull(points)
    H = -poly.equations[:, :2]
    vals = np.array([(w @ points.T).min() for w in H])
    return np.c_[H, vals - 1.0e-8]


def tiles(b):
    g = Survey(b, supplement=True)
    out = {t.key: t for t in g.tiles if t.key in ("lya", "lrg2_wide")}
    r = next(u for u in profiles(b.args.out) if u.tag == "lrg2_base")
    p = convention(b.args)[2][2]
    out[r.tag] = Tile(
        r.tag,
        r.z,
        (Q, Q),
        r.grid,
        next(iter(r.cuts.values())),
        np.array(baseline(r.z))[:, 0] * p,
    )
    return out


def rows(data, k):
    return [
        float(q["ruler"])
        * np.array([1] + [float(q[f"p{i}"]) for i in range(1, 13) if q[f"p{i}"]])
        for q in data
        if q["model"] == k
    ]


def run(b):
    a = b.args
    p = Panel(b)
    cone = Extended(b, next(variants(a)))
    g = Gas(p, gas(a))
    data = table(a.out / "resolving_joint.csv")
    raw = tiles(b)
    todo = [r for r in table(a.out / "resolving_screen.csv") if r["result"] == "open"]
    tests = []
    grids = []
    for n in [8, 32, 96]:
        if not todo:
            break
        for name, tile in raw.items():
            points = perimeter(tile, n)
            h = hull(points)
            cone.grids[name] = (tile.z, h)
            grids.append([name, n, len(points), len(h)])
        cone.extra.clear()
        for r in list(todo):
            mock, k, rule = r["mock"], r["model"], r["rule"]
            t = Additional(p, k, g, cone, rows(data, k))
            q = t.sweep(p.frames[mock], TRIALS[rule])
            tests.append([mock, rule, k, n, *q])
            print(*tests[-1], flush=True)
            if q[0] == "covered":
                todo.remove(r)
    write(
        a.out / "resolving_tiles.csv",
        "mock rule model n result cells depth remaining shape training gas separation",
        tests,
    )
    write(a.out / "resolving_polygons.csv", "tile n vertices planes", grids)


if __name__ == "__main__":
    run(Bench(options()))
