"""Certify the first change in the upper-limit decision as the field box widens."""

import argparse
import csv
from fractions import Fraction as F
from pathlib import Path
import shutil

import numpy as np
from scipy.special import ndtri

from calibrators import HERE, inputs, fit
from power_bounds import normal
from projection import ANCHORS, FIELDS, PROXIES, RADII, source
from run import execute, receipt
from stage import axis, outward

WIDTH_95 = F(59377, 39387)
WIDTH_99 = F(72231, 50092)
END = F("1.51")


def boundaries(directory, controls):
    fields = {}
    for line in source(directory / "Table_I.txt", FIELDS)[21:]:
        host, *values, radius = line.split()
        fields[host, radius] = tuple(map(F, values))
    rows = []
    states = []
    hosts = set(h for h, _ in fields) - set(ANCHORS) - {"M31", "SMC"}
    for index, name in enumerate(PROXIES):
        for radius in RADII:
            key = name + "_" + radius.replace(".", "_")
            cut = {}
            k = 3 * index
            for host in sorted(hosts):
                low, mid, _ = fields[host, radius][k : k + 3]
                parts = []
                for anchor in ANCHORS:
                    _, m, high = fields[anchor, radius][k : k + 3]
                    a, b = mid - m, mid - low + high - m
                    if b <= 0:
                        raise ValueError("nonincreasing width")
                    parts.extend([a, b])
                r = max(a / b for a, b in zip(parts[::2], parts[1::2], strict=True))
                cut[host] = r
                scaled = [v * 100000 for v in parts]
                if not all(v.denominator == 1 for v in scaled):
                    raise ValueError("unexpected precision")
                rows.append(
                    [key + "_" + host, *map(int, scaled), r.numerator, r.denominator]
                )
            if {h for h, t in cut.items() if t >= 1} != controls[key]:
                raise ValueError("original masks changed")
            points = sorted({F(1), END, *(v for v in cut.values() if 1 < v < END)})
            for j, (left, right) in enumerate(
                zip(points[:-1], points[1:], strict=True)
            ):
                fixed = {h for h, t in cut.items() if t >= right}
                if not fixed or fixed != {
                    h for h, t in cut.items() if t > (left + right) / 2
                }:
                    raise ValueError("unaccounted boundary")
                if not j and fixed != controls[key]:
                    raise ValueError("unexpected transition at one")
                states.append((f"{key}_{j}", left, right, fixed))
    return rows, states


def limits(nominal, alternate, states):
    experiments = []
    for y, cov, names, *_, selected in [nominal, alternate]:
        experiments.append((y, cov, names, fit(y, cov, selected["full"])))
    rows = []
    for key, left, right, fixed in states:
        row = [key, left.numerator, left.denominator]
        for y, cov, names, full in experiments:
            subset = fit(y, cov, np.flatnonzero(np.isin(names, list(fixed))))
            d, variance = full.mean - subset.mean, subset.variance - full.variance
            if variance <= 0:
                raise ValueError("nonpositive variance")
            row.extend([*outward(d), *outward(variance)])
        rows.append(row)
    return rows


def summary(states, rows):
    for p, zlo, zhi in [
        (".95", "1.644853", "1.644854"),
        (".99", "2.326347", "2.326348"),
    ]:
        if not normal(F(zlo))[1] < F(p) < normal(F(zhi))[0]:
            raise ValueError("unverified quantile")
        for i, tag in [(3, "published"), (7, "alternative")]:
            changes = []
            for (key, left, right, fixed), row in zip(states, rows, strict=True):
                lo, hi, vlo, vhi = map(F, row[i : i + 4])
                if (
                    hi < F("0.1538965945")
                    and F(zhi) ** 2 * vhi < (F("0.1538965945") - hi) ** 2
                ):
                    continue
                if (
                    lo < F("0.1538965946")
                    and F(zlo) ** 2 * vlo < (F("0.1538965946") - lo) ** 2
                ):
                    raise ValueError("undecided change point")
                changes.append(
                    (
                        left,
                        key,
                        right,
                        sorted(fixed),
                        float(lo) + ndtri(float(p)) * np.sqrt(float(vlo)),
                    )
                )
            first = min(changes)
            expected = (
                WIDTH_95 if p == ".95" else (WIDTH_99 if tag == "published" else F(1))
            )
            if first[0] != expected:
                raise ValueError("unexpected sensitivity")
            print(tag, p, first, flush=True)


def write(work, rows, states):
    work.mkdir(parents=True)
    folder = work / "data"
    folder.mkdir()
    shutil.copyfile(HERE / "width.plumb.in", work / "width.plumb")
    for name, header, values in [
        ("widths", "id,a,b,c,d,e,f,num,den", rows),
        ("states", "id,num,den,dl,dh,vl,vh,al,ah,wl,wh", states),
    ]:
        axis(folder, name, [v[0] for v in values], "width.entry", "Dimensionless")
        with (folder / (name + ".csv")).open("x", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(header.split(","))
            writer.writerows(values)


def collect(directory):
    nominal, alternate = inputs(directory), inputs(directory, True)
    fields, states = boundaries(directory, nominal[4])
    rows = limits(nominal, alternate, states)
    summary(states, rows)
    return fields, rows


def run(binary, directory, work, replay):
    fields, rows = collect(directory)
    reviewed = HERE / "width.lock"
    if not replay:
        write(work, fields, rows)
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed sensitivity")
    for name, table in [("widths", fields), ("states", rows)]:
        with (work / "data" / (name + ".csv")).open() as stream:
            if list(csv.reader(stream))[1:] != [list(map(str, row)) for row in table]:
                raise ValueError("different field or fit")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/width", "--target", "width.plumb")
    else:
        execute(binary, work, "check", "--locked", "width.plumb", "--out", "runs/width")
    print(len(receipt(work, "width")), "width expectations passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
