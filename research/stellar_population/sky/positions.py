"""Bind the four Plumb witnesses to R22 Table 2 and screen every host in the plane of the printed coordinates."""

import argparse
import csv
from collections import defaultdict
from fractions import Fraction
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGEST = "d4b9af2b5d65118f7ac44a41b7e8cd662dfd42a63b5c359ca402d8be3b4dbba4"
WITNESSES = (
    (
        "ngc4258_low",
        "N4258",
        1,
        (2447, 2429, 2581, 2436),
        "A257834 A27398 C085 A228912",
    ),
    (
        "ngc4258_high",
        "N4258",
        -1,
        (2581, 2509, 2579, 2551),
        "C085 A165100 C070 C262440",
    ),
    ("ngc7329_low", "N7329", 1, (2006, 2004, 2030, 2020), "84624 34699 174592 62679"),
    (
        "ngc7329_high",
        "N7329",
        -1,
        (2009, 2019, 2032, 2033),
        "160597 60513 186525 201472",
    ),
)
CENTRES = {"N4258": ("184.74", "47.3"), "N7329": ("340.1", "-66.48")}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def rows(path):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DIGEST, "wrong Table 2")
    table = (
        raw.decode().split(r"\startdata")[1].split(r"\enddata")[0].strip().splitlines()
    )
    require(len(table) == 3130, "wrong source count")
    result = []
    for line in table[:2593]:
        cells = line.split("&")
        # No magnitude or distance enters the calculation.
        result.append(tuple(cells[i].strip() for i in (0, 3, 1, 2, 9)))
    return result


def bind(table, coordinates):
    with coordinates.open() as stream:
        entries = csv.reader(stream)
        require(
            next(entries) == "id a0 d0 s rp dp zp ra da za rb db zb rc dc zc".split(),
            "wrong axes",
        )
        for (name, host, sign, idx, ids), entry in zip(WITNESSES, entries, strict=True):
            expected = [name, *CENTRES[host], str(sign)]
            for index, star in zip(idx, ids.split(), strict=True):
                galaxy, identifier, *values = table[index]
                require(galaxy == host and identifier == star, "wrong star")
                expected.extend(values)
            require(entry == expected, "incorrect position or abundance")


def turn(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (p[0] - a[0]) * (b[1] - a[1])


def hull(points):
    ordered = sorted(set(points))
    if len(ordered) <= 2:
        return ordered

    def chain(seq):
        outer = []
        for p in seq:
            while len(outer) >= 2 and turn(outer[-2], outer[-1], p) <= 0:
                outer.pop()
            outer.append(p)
        return outer[:-1]

    return chain(ordered) + chain(reversed(ordered))


def contains(boundary, p):
    if len(boundary) == 1:
        return p == boundary[0]
    if len(boundary) == 2:
        a, b = boundary
        return turn(a, b, p) == 0 and a <= p <= b
    return all(
        turn(a, b, p) >= 0 for a, b in zip(boundary, boundary[1:] + boundary[:1])
    )


def spread(points):
    """Largest excess of the upper level hull, in hundredths of a dex."""
    largest = 0
    for level in sorted({z for p, z in points}, reverse=True):
        boundary = hull(p for p, z in points if z >= level)
        for p, z in points:
            if z + largest < level and contains(boundary, p):
                largest = level - z
    return largest


def grid(value, scale):
    x = Fraction(value) * scale
    require(x.denominator == 1, "unexpected coordinate precision")
    return int(x)


def screen(table):
    grouped = defaultdict(list)
    for host, _, ra, dec, z in table:
        p = (grid(ra, 10**8), grid(dec, 10**8))
        grouped[host].append((p, grid(z, 100)))
    require(
        len(grouped) == 38 and sum(map(len, grouped.values())) == 2593,
        "wrong host sample",
    )
    return {h: gap for h, points in grouped.items() if (gap := spread(points))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table2", type=Path)
    args = parser.parse_args()
    table = rows(args.table2)
    bind(table, HERE / "data/positions.csv")
    defects = screen(table)
    require(defects == {"N4258": 2, "N7329": 2}, "unexpected planar defects")
    print(
        "All 16 occurrences match the release. Nonzero planar gaps in hundredths of a dex",
        defects,
    )


if __name__ == "__main__":
    main()
