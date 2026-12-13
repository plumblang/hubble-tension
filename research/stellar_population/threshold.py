"""Certify the least possible sensitivity to a single unknown metallicity step."""

import argparse
from fractions import Fraction as F
from pathlib import Path
import shutil

import numpy as np

from anchors import ANCHORS, load, select
from balance import (
    BITS,
    CONTROL,
    HERE,
    HOSTS,
    MASS,
    check_feasible,
    exact_solve,
    packed_weights,
    require,
)
from influence import axis, integral, verify_run
from colour import packed
from geometric import DEFAULT_SOURCE


# A basic solution from the minimax LP. Equalities are on the signed CDF
# just after the selected atoms, sorted by increasing metallicity.
THRESHOLD_ROWS = (
    1999,
    3095,
    1987,
    2557,
    2133,
    2261,
    1382,
    319,
    2412,
    307,
    2430,
    2070,
    2581,
    860,
    1159,
    1314,
    1194,
    2046,
    1366,
    1151,
    1379,
    1746,
    293,
    1369,
    1665,
)
EDGES = (0, 1, 2, 4, 8, 9, 10, 12, 14, 17, 18, 20, 23)
SIGNS = (1, -1, 1, 1, -1, 1, -1, -1, 1, 1, -1, -1, -1)


def witness(sample):
    names = HOSTS + ANCHORS
    idx = np.array([list(sample.indices).index(i) for i in THRESHOLD_ROWS])
    z = integral(sample.metal, BITS).astype(np.int64)
    p = integral(sample.features[:, 0], BITS).astype(np.int64)
    k = np.rint(sample.features[:, 1] * 100).astype(np.int64)
    np.testing.assert_array_equal(k / 100, sample.features[:, 1])
    h = np.array([names.index(name) + 1 for name in sample.host])
    sign = sample.sign.astype(np.int64)
    np.testing.assert_array_equal(sign, np.where(h < 10, 1, -1))
    require(len(idx) == 25 and np.all(np.diff(z[idx]) > 0), "bad witness order")
    atom = -2491080960
    require(
        len(z) == 1027
        and sum(h == 13) == 69
        and np.all(z[h == 13] == atom)
        and not np.any(z[h < 10] == atom)
        and max(z[h == 6]) < -(2**BITS // 4)
        and min(z[(h >= 10) & (h < 13)]) > -(2**BITS // 4),
        "unexpected metallicity support",
    )
    a = np.array(
        [h == j for j in range(1, 10)] + [h > 9, sign * p, sign * k, sign * z],
        dtype=np.int64,
    )
    b = np.array([*MASS[:9], 1, 0, 0, 0], dtype=object)
    cdf = (z[None, idx] <= z[idx, None]) * sign[idx]
    d = MASS[5] / 3
    rhs = np.r_[b, [int(t) * d for t in SIGNS]]
    matrix = np.vstack([a[:, idx], cdf[list(EDGES)]])
    # The first binding CDF value follows from the second, third and
    # prescribed N7250 mass. Check the discarded equation independently.
    keep = np.delete(np.arange(len(rhs)), len(b))
    y = exact_solve(matrix[keep], rhs[keep])
    check_feasible(matrix, rhs, y)
    cumulative = cdf.astype(object) @ y
    require(
        min(y) > 0 and max(abs(cumulative)) == d and cumulative[-1] == 0,
        "threshold gap",
    )
    w1 = sum(abs(cumulative)[:-1] * np.diff(z[idx])) / 2**BITS
    require(F("0.02677306") < w1 < F("0.02677307"), "transport cost")
    data = np.column_stack([h, p, k, z])
    return idx, data, y


def stage(sample, work, replay):
    idx, data, y = witness(sample)
    weights, den = packed_weights(y)
    require(den == 171376642269129652583427515400, "weight scale")
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        shutil.copyfile(HERE / "threshold.plumb.in", work / "threshold.plumb")
    for name, pick, values, fields in [
        ("catalogue", np.arange(len(data)), data, "id host period colour metal"),
        (
            "selected",
            idx,
            np.column_stack([data[idx], weights]),
            "id host period colour metal weight",
        ),
    ]:
        labels = [f"r22_{i:04d}" for i in sample.indices[pick]]
        content = packed(fields, zip(labels, *values.T, strict=True))
        path = folder / (name + ".csv")
        if not replay:
            axis(folder, name + "_axis", labels, "survey.design", "Dimensionless")
            path.write_text(content)
        require(path.read_text() == content, "unreviewed design rows")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    work = args.work.resolve()
    stage(select(load(args.r22), CONTROL + ANCHORS), work, args.replay)
    findings = verify_run(
        work, Path(binary).resolve(), args.source.resolve(), "threshold", args.replay
    )
    require(len(findings) == 8, "unexpected threshold checks")
    print(
        "Verified 1,027 design rows and a 25-star witness for the minimum worst step response."
    )


if __name__ == "__main__":
    main()
