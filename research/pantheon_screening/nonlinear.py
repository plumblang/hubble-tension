"""Reproduce the conditional one-vector minimax bounds using the prior mask table."""

import argparse
import csv
from fractions import Fraction as F
from math import floor, lcm
from pathlib import Path
import shutil

from colour import HERE, axis, execute, fixed, packed, receipt, source
from nonlinear_ceiling import LAMBDA, MIX, SIZE, TV, upper
from nonlinear_rule import CUTS, HOSTS, KNOTS, lower, read_design

# Exact data/masks.csv from colour.lock. Neither the old contrast nor its mixture is used.
MASKS_SHA256 = "fca5e772f89d8c0b7ccf582794473cba8c4e07fec610f401ef30d3151b1d3554"


def read_masks():
    lines = source(HERE / "colour_patterns.csv", MASKS_SHA256)
    patterns, labels = {}, {}
    for row in csv.DictReader(lines):
        label = row["id"]
        mask = label.split("_", 1)[0].removeprefix("m")
        lo, hi = F(row["t_lo"]), F(row["t_hi"])
        if (
            len(mask) != len(HOSTS)
            or set(mask) != {"0", "1"}
            or mask in patterns
            or not 0 < lo < hi
        ):
            raise ValueError("invalid or duplicate mask")
        if mask in MIX and not label.endswith("_positional"):
            raise ValueError("missing positional witness")
        patterns[mask] = (lo, hi)
        labels[mask] = label
    if len(patterns) != 45 or not MIX.keys() <= patterns.keys():
        raise ValueError("incomplete mask support")
    return patterns, labels, "\n".join(lines) + "\n"


def outward(x, upper=True):
    # Decimal input for the exact-rational budget checks.
    sign = -1 if upper else 1
    return fixed(F(sign * floor(sign * x * 10**15), 10**15), 15)


def tables(design, labels, masks, null, powers, coords, h, term, tail):
    def integers(c):
        scale = lcm(*(x.denominator for x in c))
        return [int(x * scale) for x in c]

    scores = [integers(c) for c in design.scores()]
    hosts = packed(
        "id k q v r y b c",
        zip(HOSTS, design.k, design.q, design.v, *scores, strict=True),
    )
    bends = packed(
        "id x left center right",
        [
            [
                f"k{j}",
                fixed(KNOTS[j][0], 2),
                *(fixed(y, 9) for _, y in KNOTS[j - 1 : j + 2]),
            ]
            for j in range(1, len(KNOTS) - 1)
        ],
    )
    points = dict(zip(MIX, coords, strict=True))
    rows = []
    for mask, label in labels.items():
        aux, p, error = powers[mask]
        rows.append(
            [
                label,
                aux,
                outward(p, False),
                outward(error),
                MIX.get(mask, 0),
                *(fixed(v, 7) for v in points.get(mask, (0, 0, 0))),
            ]
        )
    results = packed("id aux rejection_lo error_hi weight x1 x2 x3", rows)
    budget = packed(
        "id cut_b cut_c primary_hi error_hi b_hi c_hi h multiplier excess_hi exterior_hi tv",
        [
            [
                "one_vector",
                *(fixed(c, 3) for c in CUTS),
                *map(outward, null),
                fixed(h, 7),
                fixed(LAMBDA, 2),
                outward(term),
                outward(tail),
                fixed(TV, 7),
            ]
        ],
    )
    return {
        "masks": ("colour.mask", masks),
        "scores": ("nonlinear.host", hosts),
        "bends": ("nonlinear.knot", bends),
        "powers": (None, results),  # shares the exact mask axis
        "budget": ("nonlinear.budget", budget),
    }


def prepare():
    design = read_design()
    patterns, labels, masks = read_masks()
    null, powers = lower(design, patterns)
    coords, h, term, tail = upper(design, patterns)
    bound, mask = min((p - e, m) for m, (_, p, e) in powers.items())
    data = tables(design, labels, masks, null, powers, coords, h, term, tail)
    return data, sum(null), bound, mask, LAMBDA * SIZE + term + tail + TV


def stage(work, data, replay):
    folder = work / "data"
    if not replay:
        if work.exists() and any(work.iterdir()):
            raise ValueError("start in an empty workspace")
        folder.mkdir(parents=True)
    for name, (role, text) in data.items():
        path = folder / f"{name}.csv"
        if not replay:
            if role:
                ids = [row["id"] for row in csv.DictReader(text.splitlines())]
                axis(folder, name, ids, role, "Dimensionless")
            path.write_bytes(text.encode())
        if path.read_bytes() != text.encode():
            raise ValueError(f"{name} differs from regenerated table")
    src = HERE / "nonlinear.plumb.in"
    if not replay:
        shutil.copyfile(src, work / "nonlinear.plumb")
    if (work / "nonlinear.plumb").read_bytes() != src.read_bytes():
        raise ValueError("module differs from reviewed source")


def run(binary, work, replay):
    data, size, power, mask, ceiling = prepare()
    stage(work, data, replay)
    reviewed = HERE / "nonlinear.lock"
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed nonlinear lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/nonlinear", "--target", "nonlinear.plumb")
    else:
        execute(
            binary,
            work,
            "check",
            "--locked",
            "nonlinear.plumb",
            "--out",
            "runs/nonlinear",
        )
    findings = receipt(work, "nonlinear")
    if len(findings) != 10:
        raise ValueError("expected ten nonlinear obligations")
    print("All", len(findings), "nonlinear expectations matched")
    print("Size at most", outward(size))
    print("Power at least", outward(power, False), "limiting certificate", mask)
    print("All-tests ceiling", outward(ceiling))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("workspace", type=Path)
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(Path(binary).resolve(), args.workspace.resolve(), args.replay)
