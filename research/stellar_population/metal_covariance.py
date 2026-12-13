"""Identify a conditional abundance loading from cross-host covariance blocks."""

import argparse
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

import numpy as np

import coincidence as c
from population import R22_HASH, checked

require = c.require
N = 2593
PIVOTS = (0, 1200, 2006)
UNIT = 1 << c.BITS
GRID = 100000
SCALE = float(np.float32(0.2))
SOLAR = 869000
SLOTS = 3132319
EDGE = 1 << 57
HEADER = "id row host metal base step first second edge1 edge2 bridge"


def raw_design(r22):
    panel = c.catalogue(r22, 2662)
    x, v, keep = c.system(r22)
    np.testing.assert_array_equal(keep[:N], np.arange(N))
    hosts = np.array([panel.names.index(panel.rows[i][0]) for i in range(N)])
    np.testing.assert_array_equal(x[:N, :38], hosts[:, None] == np.arange(38))
    z = x[:N, 42]
    metal = np.array([panel.rows[i][3] for i in range(N)], dtype=np.int64)
    np.testing.assert_array_equal(z * UNIT, metal)
    table = checked(r22 / "table2.tex", R22_HASH["table2.tex"])
    rows = table.read_text().splitlines()[8 : 8 + N]
    printed = [float(line.split("&")[9]) for line in rows]
    np.testing.assert_array_equal(np.round(z, 2), printed)
    base = np.rint(z * GRID).astype(np.int64) + SOLAR
    np.testing.assert_array_equal(np.float32(base / GRID - float(np.float32(8.69))), z)
    return panel, hosts, metal, base, v[:N, :N].copy()


def extract(v, groups, pivots=PIVOTS):
    i, j, k = pivots
    require(len({groups[i], groups[j], groups[k]}) == 3, "pivots must span three hosts")
    require(v[i, k] * v[i, j] * v[j, k] > 0, "zero or inconsistent pivot signs")
    a = math.sqrt(v[i, j] * v[i, k] / v[j, k])
    b = v[i, j] / a
    loads = np.where(groups == groups[i], v[j] / b, v[i] / a)
    steps = np.rint(loads * GRID / SCALE).astype(np.int64)
    if sum(map(int, steps)) < 0:
        steps = -steps
    require(np.all(steps != 0), "zero recovered step")
    return steps


def offsets(base, steps):
    return (base + steps) / GRID - base / GRID


def mismatches(v, groups, delta, square):
    require(
        v.shape == (N, N) and groups.shape == delta.shape == (N,), "wrong dimensions"
    )
    require(
        np.isfinite(delta).all() and np.isfinite(square) and square > 0, "invalid mode"
    )
    require(np.array_equal(v, v.T), "asymmetric covariance")
    count = errors = 0
    for start in range(0, N, 128):
        r = slice(start, start + 128)
        use = groups[r, None] != groups[None, :]
        use &= np.arange(N)[r, None] < np.arange(N)[None, :]
        pred = np.float32(np.outer(delta[r], delta) * square)
        count += int(use.sum())
        errors += int(np.count_nonzero(pred[use] != v[r][use]))
    require(count == SLOTS, "changed host pairing")
    return errors


def certify(v, groups, metal, base, steps):
    require(len(np.unique(groups)) == 38, "wrong host count")
    require(
        (steps.min(), steps.max(), np.gcd.reduce(steps), steps.sum(), (steps < 0).sum())
        == (-5078, 32847, 1, 13163008, 418),
        "unexpected loading support",
    )
    delta = offsets(base, steps)
    require(mismatches(v, groups, delta, SCALE**2) == 0, "cross-host mismatch")
    rows = []
    for i, step in enumerate(map(int, steps)):
        j, k = [h for h in PIVOTS if groups[h] != groups[i]][:2]
        require(len({groups[i], groups[j], groups[k]}) == 3, "degenerate triplet")
        raw = [v[i, j], v[i, k], v[j, k]]
        edges = [int(x * EDGE) for x in raw]
        require(
            all(e / EDGE == x for e, x in zip(edges, raw, strict=True)), "inexact edge"
        )
        a, b, d = edges
        require(step * a > 0 and step * b > 0 and d > 0, "wrong sign")
        r = F(500000**2 * a * b, EDGE * d)
        e = F(1, 10**7)
        require(
            (abs(step) - F(1, 2)) ** 2
            < r * (1 - e) / (1 + e) ** 2
            < r * (1 + e) / (1 - e) ** 2
            < (abs(step) + F(1, 2)) ** 2,
            "ambiguous integer",
        )
        rows.append(
            [
                f"r{i}",
                i,
                1 + int(groups[i]),
                int(metal[i]),
                int(base[i]),
                step,
                j,
                k,
                *edges,
            ]
        )
    return rows


def controls(v, groups, base, steps):
    delta = offsets(base, steps)
    tests = (
        ("direct grid", steps / GRID, SCALE**2, 3),
        ("binary64 scale", delta, 0.2**2, 1129549),
        ("binary32 square", delta, float(np.float32(SCALE**2)), 1552966),
        ("common offset", offsets(base + 1000, steps), SCALE**2, 0),
        ("double grid coordinates", offsets(2 * base, 2 * steps), (SCALE / 2) ** 2, 0),
    )
    for name, d, s, n in tests:
        count = mismatches(v, groups, d, s)
        require(count == n, f"changed control {name}: {count}")
        print(f"{name} mismatches {count}/{SLOTS}")


def stage(work, rows, replay):
    name = "metal_covariance.plumb"
    template = (c.HERE / (name + ".in")).read_bytes()
    data = work / "data"
    content = c.packed(HEADER, rows)
    require(content == (c.HERE / "loadings.csv").read_text(), "changed loadings")
    if not replay:
        data.mkdir(parents=True)
        (work / name).write_bytes(template)
        c.axis(data, "mode_axis", [r[0] for r in rows], "metal.grid", "Dimensionless")
        (data / "mode.csv").write_text(content)
    require((work / name).read_bytes() == template, "unreviewed mode program")
    require((data / "mode.csv").read_text() == content, "changed mode table")


def run(binary, root, r22, work, replay):
    panel, groups, metal, base, v = raw_design(r22)
    steps = extract(v, groups)
    rows = certify(v, groups, metal, base, steps)
    controls(v, groups, base, steps)
    stage(work, rows, replay)
    checks = c.verify_run(work, binary, root, "metal_covariance", replay)
    require(len(checks) == 7, "unexpected mode check count")
    print(f"Verified {SLOTS} cross-host cells and {N} conditional integer steps.")
    return panel, v, steps


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    exe = shutil.which(args.plumb)
    if not exe:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(exe).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.work.resolve(),
        args.replay,
    )
