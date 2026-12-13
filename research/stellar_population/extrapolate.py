"""Exclude direct conversion at arbitrary real inputs using a finite cover."""

import argparse
import csv
from decimal import Decimal
from fractions import Fraction as F
import itertools
from math import prod
from pathlib import Path
import shutil

import numpy as np
from scipy.optimize import linprog

import conversion as cv

c = cv.c
require = c.require
HERE = cv.HERE
ROWS = (1325, 2022, 2006)
Y = (
    (F("8.42723"), F("8.40387")),
    (F("8.88389"), F("9.08395")),
    (F("8.87278"), F("9.20125")),
)
EPS = F("0.000505")
BOX = ((F("8.50"), F("8.70")), (F("9.20"), F("9.50")), (F("9.35"), F("9.81")))
HEADER = "id x1 x2 x3 h1 h2 h3 a1 a2 a3 b1 b2 b3"
OUTER = "id star x h ym yp"
ZERO = F(0)
NATIVE = HERE / "extrapolate.plumb.in"


def inputs():
    with (HERE / "loadings.csv").open() as stream:
        samples = list(csv.DictReader(stream))
    for i, (m, p) in zip(ROWS, Y, strict=True):
        row = samples[i]
        require(
            row["id"] == f"r{i}"
            and int(row["row"]) == i
            and int(row["base"]) == 100000 * m
            and int(row["step"]) == 100000 * (p - m),
            "conditional abundance pair changed",
        )
    with cv.SOURCE.open() as stream:
        records = list(csv.DictReader(stream))
    widths = [
        [F(1, 2 * 10 ** len(row[k].partition(".")[2])) for k in "abcd"]
        for row in records
    ]
    rm = tuple(sum(v) / 9 for v in zip(*widths, strict=True))
    rp = tuple(widths[2])
    require(
        rm == tuple(map(F, (".000045", ".0001445", ".000095", ".000095")))
        and rp == tuple(map(F, (".00005", ".00005", ".0005", ".00005"))),
        "printed coefficient resolution changed",
    )
    mean, p = cv.polynomials()
    return ((mean, rm), (p, rp))


def slope(a, x):
    return a[1] + 2 * a[2] * x + 3 * a[3] * x**2


def remainder(a, x, h):
    return abs(a[2] + 3 * a[3] * x) * h * h + abs(a[3]) * h**3


def tails(p, w):
    require(
        all(
            (-1) ** i * b - e > F("9.21") * (i == 0)
            for i, (b, e) in enumerate(zip(p, w, strict=True))
        ),
        "negative real axis",
    )
    upper = tuple(b + e for b, e in zip(p, w, strict=True))
    x = F(12)
    require(
        max(
            cv.evaluate(upper, x),
            slope(upper, x),
            upper[2] + 3 * upper[3] * x,
            upper[3],
        )
        < 0,
        "positive tail",
    )


def outer_cover(polys, epsilon=EPS):
    tails(*polys[1])
    cover = []
    for i, (lo, hi) in enumerate(BOX):
        stack = [(ZERO, lo), (hi, F(12))]
        while stack:
            low, r = stack.pop()
            x, h = (low + r) / 2, (r - low) / 2
            feasible = True
            for (p, w), target in zip(polys, Y[i], strict=True):
                radius = (
                    abs(slope(p, x)) * h
                    + remainder(p, x, h)
                    + cv.evaluate(w, r)
                    + epsilon
                )
                if abs(cv.evaluate(p, x) - target) > radius:
                    feasible = False
            if feasible:
                require(h > F(1, 10**10), "outside interval still feasible")
                stack.extend([(x, r), (low, x)])
            else:
                cover.append((ROWS[i], x, h, *Y[i]))
    return cover


def linearization(polys, centres, halves, epsilon=EPS):
    """For each M,P value write a central residual, 11 loadings and a radius."""
    data = []
    for j, (p, w) in enumerate(polys):
        for i, (x, h) in enumerate(zip(centres, halves, strict=True)):
            require(x > h > 0, "invalid box")
            row = [ZERO] * 11
            row[4 * j : 4 * j + 4] = [a * x**t for t, a in enumerate(w)]
            row[8 + i] = h * slope(p, x)
            radius = (
                epsilon + remainder(p, x, h) + cv.evaluate(w, x + h) - cv.evaluate(w, x)
            )
            data.append((cv.evaluate(p, x) - Y[i][j], row, radius))
    return data


def margin(terms, weights):
    require(
        len(weights) == len(terms) == 6 and abs(sum(map(abs, weights)) - 1) < F("1e-8"),
        "invalid dual weights",
    )
    subtotal = sum(
        t * b - abs(t) * e for t, (b, _, e) in zip(weights, terms, strict=True)
    )
    loss = sum(
        abs(sum(t * row[j] for t, (_, row, _) in zip(weights, terms, strict=True)))
        for j in range(11)
    )
    return subtotal - loss


def propose(terms):
    # The optimizer proposes a separating hyperplane. Only exact margins count.
    a, b = [], []
    for y, loads, e in terms:
        for sign in (1, -1):
            a.append([sign * v for v in loads] + [-1])
            b.append(e - sign * y)
    result = linprog(
        [0] * 11 + [1],
        np.asarray(a, float),
        np.asarray(b, float),
        bounds=[(-1, 1)] * 11 + [(None, None)],
        method="highs",
    )
    require(result.success, result.message)
    w = -result.ineqlin.marginals.reshape(6, 2)
    return tuple(F(round(x * 10**10), 10**10) for x in w[:, 0] - w[:, 1])


def generate(polys):
    stack = [BOX]
    records = []
    while stack:
        box = stack.pop()
        x = tuple((a + b) / 2 for a, b in box)
        h = tuple((b - a) / 2 for a, b in box)
        data = linearization(polys, x, h)
        weights = propose(data)
        if abs(sum(map(abs, weights)) - 1) < F("1e-8") and margin(data, weights) > 0:
            records.append((*x, *h, *weights))
            continue

        def uncertainty(i):
            return sum(d[2] + abs(d[1][8 + i]) for d in (data[i], data[i + 3]))

        i = max(range(3), key=uncertainty)
        lo, hi = box[i]
        require(max(h) > F("1e-8"), "no verified cut")
        for part in ((x[i], hi), (lo, x[i])):
            stack.append(box[:i] + (part,) + box[i + 1 :])
    return records


def verify(polys, records):
    bounds = []
    margins = []
    for row in records:
        x, h = row[:3], row[3:6]
        intervals = tuple((a - b, a + b) for a, b in zip(x, h, strict=True))
        require(
            all(
                low <= a < b <= r
                for (low, r), (a, b) in zip(BOX, intervals, strict=True)
            ),
            "leaf outside the domain",
        )
        bounds.append(intervals)
        margins.append(margin(linearization(polys, x, h), row[6:]))
    for left, right in itertools.combinations(bounds, 2):
        require(
            any(
                b <= low or r <= a for (a, b), (low, r) in zip(left, right, strict=True)
            ),
            "overlapping interiors",
        )

    def volume(box):
        return prod(b - a for a, b in box)

    require(sum(map(volume, bounds)) == volume(BOX), "incomplete cover")
    require(min(margins) > F(".00002"), "failed separating inequality")
    return min(margins)


def packed(header, rows):
    def exact(x):
        x = F(x)
        s = format(Decimal(x.numerator) / Decimal(x.denominator), "f")
        require(F(s) == x, "unrepresentable input")
        return s

    return c.packed(header, [[f"c{i}", *map(exact, row)] for i, row in enumerate(rows)])


def chosen():
    with (HERE / "extrapolate.csv").open() as f:
        reader = csv.reader(f)
        require(next(reader) == HEADER.split(), "wrong dual axes")
        rows = [tuple(map(F, data)) for i, *data in reader]
    require(
        packed(HEADER, rows) == (HERE / "extrapolate.csv").read_text(),
        "noncanonical dual table",
    )
    return rows


def stage(work, outer, leaves, replay):
    name = "extrapolate.plumb"
    data = work / "data"
    if not replay:
        data.mkdir(parents=True)
        (work / name).write_bytes(NATIVE.read_bytes())
    require(
        (work / name).read_bytes() == NATIVE.read_bytes(),
        "unreviewed extrapolation program",
    )
    for label, head, rows, count in (
        ("exterior", OUTER, outer, 52),
        ("interior", HEADER, leaves, 35),
    ):
        require(len(rows) == count, "unexpected cover size")
        table = data / (label + ".csv")
        content = packed(head, rows)
        if not replay:
            c.axis(
                data,
                label + "_axis",
                [f"c{i}" for i in range(count)],
                "z94." + label,
                "Dimensionless",
            )
            table.write_text(content)
        require(table.read_text() == content, "changed " + label)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    exe = shutil.which(args.plumb)
    if not exe:
        raise SystemExit("Supply the pinned Plumb compiler")
    polys = inputs()
    outer = outer_cover(polys)
    leaves = chosen()
    gap = verify(polys, leaves)
    work = args.work.resolve()
    stage(work, outer, leaves, args.replay)
    checks = c.verify_run(
        work, Path(exe).resolve(), args.source.resolve(), "extrapolate", args.replay
    )
    require(len(checks) == 7, "unexpected extrapolation result count")
    print(
        f"{len(outer)} intervals and {len(leaves)} joint boxes excluded, minimum separation {float(gap):.9f}"
    )


if __name__ == "__main__":
    main()
