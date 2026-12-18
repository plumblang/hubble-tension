"""Cases where no growing combination can stay positive at the tested redshifts."""

from collections import defaultdict
from fractions import Fraction as Q

import numpy as np

from cluster_fit import table
from growth_intersection import IDS, Z
from radial_local_modes import background
from radial_transfer import CONES, detailed
from releases import Library, options, write
from tracers import wiggle_cov


def columns(out):
    col = defaultdict(list)
    for row in table(out / "radial_local_columns.csv"):
        key = row["id"], row["k"]
        group = col[key]
        if float(row["z"]) != Z[len(group)]:
            raise ValueError("grid")
        group.append([Q(row[k]) for k in ("D_d", "D_f", "F_d", "F_f")])
    if any(len(x) != len(Z) for x in col.values()):
        raise ValueError("incomplete transfer")
    return {k: np.asarray(x) for k, x in col.items()}


def allowed(lines, low, high):
    left, right = Q(low), None if high is None else Q(high)
    i = j = -1
    for a, (y, v) in enumerate(lines):
        if not v:
            if y <= 0:
                raise ValueError("degenerate rate constraint")
            continue
        z = -y / v
        if v > 0 and z > left:
            i, left = a, z
        if v < 0 and (right is None or z < right):
            j, right = a, z
    if right is not None and left >= right:
        return None, i, j, left, right
    t = left + 1 if right is None else (left + right) / 2
    if min(lines @ [1, t]) <= 0:
        raise ValueError("sign mismatch")
    return t, i, j, left, right


def signs(results):
    for (idx, k), M in results.items():
        for mode, cols in (("phase", M[:, :2]), ("monotone", M.reshape(-1, 2))):
            for name, (l, h) in {"nonnegative": (0, None), **CONES}.items():
                y, i, j, a, b = allowed(cols, l, h)
                yield idx, k, mode, name, y, i, j, a, b, cols


def run(a):
    data = columns(a.out)
    rows = []
    for idx, k, mode, name, y, i, j, l, h, _ in signs(data):
        rows.append(
            [
                idx,
                k,
                mode,
                name,
                "conflict" if y is None else "possible",
                float(l),
                float(h) if h is not None else "",
                str(y) if y is not None else "",
                i,
                j,
            ]
        )
    write(
        a.out / "radial_local_sign.csv",
        "id k premise initial result lower upper witness lower_row upper_row",
        rows,
    )
    lib = Library(a.std)
    obs = {k: lib.block(n) for k, n in IDS.items()}
    w = wiggle_cov(a)
    matrices, fits, budgets = [], [], []
    for r, bg in background(a):
        key = [r["sample"], "spline" + r["id"], "dust" + str(round(bg.om * 100))]
        # A single scale-independent amplitude is meaningful in the smooth
        # approximation. The finite modes above are a check of that premise.
        M = np.array(data[r["id"], "0"], float)
        A, B, D = detailed(key, "smooth", bg, obs, w, (M[0, :2], M[:, 2:]))
        matrices.extend(A)
        fits.extend(B)
        budgets.extend(D)
    for suffix, header, rows in [
        ("design", "data row D F constant", matrices),
        (
            "common",
            "choice result upper lower tight initial amplitude displacement velocity tilt1 tilt2",
            fits,
        ),
        ("budgets", "choice data chi cut weight", budgets),
    ]:
        write(
            a.out / f"radial_smooth_{suffix}.csv",
            "stage sample model law " + header,
            rows,
        )


if __name__ == "__main__":
    run(options())
