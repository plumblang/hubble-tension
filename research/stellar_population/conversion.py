"""Test one direct composition of the two historical abundance scales."""

import argparse
import csv
from fractions import Fraction as F
import hashlib
from pathlib import Path
import pickletools
import shutil
import tarfile
import zipfile

import numpy as np

import metal_covariance as mc

c = mc.c
require = mc.require
HERE = c.HERE
SOURCE = HERE / "z94.csv"
LABELS = (
    "KK04",
    "PP04-N2",
    "PP04-O3N2",
    "T04",
    "M13-N2",
    "M13-O3N2",
    "D16",
    "C17-N2",
    "C17-O3N2",
)
LOW, HIGH = F("8.4"), F("9.3")
UNIT = 10**8
XUNIT = 10**9
GAP = F("0.0040469")
RAW = {
    "teimoorinia-arxiv-v1-src.tar": "af3141cd060badca608fbb9c9a0d0fad5dc462a96549d68b2076319f9881f2e2",
    "main.tex": "1e8ef87e0ee7c29b693dcb51b4d670baf620349ae9caf8f168c6ac24cd8d5fc0",
    "Polynomial.zip": "f71165d8fd6b9d25a2348a791425e7e76210f4f19457598ef95feedbd4620ff1",
    "coefficients.npy": "422306477d4dc4fc73deae95fe4b98e5b1d530632b2ba258da226b531a38b080",
}
SAMPLE = (0, 2032, 2006, 2007)
EDGES = (32990839177216, 138982952271872, 105403975204864)
CELLS = (8492410368, 25121148928, 27896041472)
STAR_IDS = (54672, 186525, 84624, 102600)
HEADER = "id row host base step separator latent"
MSTAR = tuple(map(F, ("8.653008108", ".742931263", "-.230665456", "-.597853691")))
PSTAR = tuple(map(F, ("8.69", "1", "-.015376476", "-.487632187")))


def pinned(blob, name):
    require(hashlib.sha256(blob).hexdigest() == RAW[name], "unverified " + name)
    return blob


def companion(blob):
    # Read only opcodes. Never load an object array or import the companion app.
    payload = blob[10 + int.from_bytes(blob[8:10], "little") :]
    ops = [(op.name, a) for op, a, _ in pickletools.genops(payload)]
    data = {}
    for i, (op, key) in enumerate(ops):
        if op != "BINUNICODE" or not key.endswith("_Z94"):
            continue
        chunk = ops[i + 5 : i + 9]
        require(
            key not in data
            and len(chunk) == 4
            and all(kind == "BINFLOAT" for kind, _ in chunk)
            and ops[i + 9][0] == "APPENDS",
            "unexpected coefficient record",
        )
        data[key] = tuple(F(str(a)) for _, a in chunk)
    return data


def verify_archives(directory, records):
    for name in ("teimoorinia-arxiv-v1-src.tar", "Polynomial.zip"):
        pinned((directory / name).read_bytes(), name)
    with tarfile.open(directory / "teimoorinia-arxiv-v1-src.tar") as archive:
        source = pinned(archive.extractfile("main.tex").read(), "main.tex").decode()
    with zipfile.ZipFile(directory / "Polynomial.zip") as archive:
        blob = pinned(
            archive.read("Polynomial/models/coefficients.npy"), "coefficients.npy"
        )
    values = companion(blob)
    paper = [
        line.rstrip("\\ ").split("&")[2:]
        for line in source.splitlines()
        if line.startswith(r"$\rm{Z94}$ & $\rm8.4-9.3$")
    ]
    for row, text in zip(records, paper, strict=True):
        printed = tuple(F(row[k]) for k in ("lines", "printed_a", "b", "c", "d"))
        published = tuple(F(row[k]) for k in "abcd")
        require(printed == tuple(map(F, text)), "paper coefficients changed")
        require(published == values["C_" + row["id"] + "_Z94"], "companion changed")


def evaluate(coeff, x):
    a, b, c2, d = coeff
    return ((d * x + c2) * x + b) * x + a


def derivative(coeff):
    _, b, c2, d = coeff
    return tuple(
        b + c2 * (x + y) + 3 * d * x * y
        for x, y in ((LOW, LOW), (LOW, HIGH), (HIGH, HIGH))
    )


def polynomials(path=SOURCE, archives=None):
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    require(
        tuple(row["id"] for row in rows) == LABELS
        and [int(row["table"]) for row in rows] == list(range(4, 13)),
        "wrong diagnostic axes",
    )
    if archives is not None:
        verify_archives(archives, rows)
    coef = [tuple(F(row[k]) for k in "abcd") for row in rows]
    mean = tuple(sum(col) / 9 for col in zip(*coef, strict=True))
    p = coef[2]
    delta = tuple(u - v for u, v in zip(p, mean, strict=True))
    for j, row in enumerate(rows):
        expect = 3000 if j == 6 else 0
        require(F(row["printed_a"]) - coef[j][0] == expect, "changed intercept")
    require(evaluate(coef[6], F(9)) == F("8.6637"), "D16 control")
    require(
        min(derivative(mean)) > F(".327") and min(derivative(delta)) > F(".121"),
        "failed monotonicity",
    )
    eps = [
        tuple(F(1, 2 * 10 ** len(row[k].partition(".")[2])) for k in "abcd")
        for row in rows
    ]
    radius = tuple(sum(col) / 9 for col in zip(*eps, strict=True))
    require(
        max(derivative(radius)) < F(".036") and max(derivative(eps[2])) < F(".036"),
        "check printed precisions",
    )
    return mean, p


def order_test(r22, groups, metal, v):
    table = (
        mc.checked(r22 / "table2.tex", mc.R22_HASH["table2.tex"])
        .read_text()
        .splitlines()
    )
    ref, *indices = SAMPLE
    rows = [table[i + 8].split("&") for i in SAMPLE]
    require(tuple(int(row[3]) for row in rows) == STAR_IDS, "wrong stars")
    require(
        [row[0].strip() for row in rows] == ["M101"] + ["N7329"] * 3
        and len(set(groups[indices])) == 1
        and groups[ref] != groups[indices[0]],
        "wrong host",
    )
    printed = [F(row[9]) for row in rows[1:]]
    require(
        printed[0] + F(".01") < printed[1] < printed[2] - F(".01"), "ambiguous ranks"
    )
    require(tuple(metal[indices]) == CELLS, "wrong abundance order")
    edges = tuple(F(float(z)) for z in v[ref, indices])
    require(tuple(z * mc.EDGE for z in edges) == EDGES, "wrong reference covariance")
    a, b, d = edges
    gap = min(b - a, b - d) / 2
    require(F(".00011650047") < gap < F(".00011650049"), "wrong cell tolerance")
    return gap


def numerator(poly, x, scale):
    a, b, c2, d = poly
    return ((d * x + c2 * scale) * x + b * scale**2) * x + a * scale**3


def integer(poly, scale):
    require(all((x * scale).denominator == 1 for x in poly), "invalid grid")
    return tuple(int(x * scale) for x in poly)


def separators(mean, p, base, steps):
    total = integer(tuple(u + v for u, v in zip(mean, p, strict=True)), 9000000)
    pairs = []
    for a, k in zip(map(int, base), map(int, steps), strict=True):
        target = (2 * a + k) * 90 * UNIT**3
        lo, hi = int(LOW * UNIT), int(HIGH * UNIT)
        while lo < hi:
            mid = (lo + hi) // 2
            if numerator(total, mid, UNIT) < target:
                lo = mid + 1
            else:
                hi = mid
        x = F(lo, UNIT)
        m = evaluate(mean, x) - F(a, mc.GRID)
        q = F(a + k, mc.GRID) - evaluate(p, x)
        limit = GAP if len(pairs) == 383 else F("0.0040492")
        require(min(m, q) > limit, "insufficient separation")
        pairs.append(lo)
    x = F(pairs[383], UNIT)
    require(
        max(abs(evaluate(mean, x) - F("8.31434")), abs(evaluate(p, x) - F("8.26648")))
        < F(".0040470")
        and (base[383], steps[383]) == (831434, -4786),
        "upper witness",
    )
    return pairs


def alternative(base, steps):
    # Floating point only proposes a grid point. Check both residuals exactly below.
    from numpy.polynomial import Polynomial

    mean = base / mc.GRID
    pp = (base + steps) / mc.GRID
    p = Polynomial(list(map(float, PSTAR)))
    m = Polynomial(list(map(float, MSTAR)))
    x = pp - 8.69
    for _ in range(10):
        x -= (p(x) - pp) / p.deriv()(x)
    x -= (m(x) - mean) * np.sign(m.deriv()(x)) / (abs(m.deriv()(x)) + abs(p.deriv()(x)))
    ids = list(map(int, np.rint(x * XUNIT)))
    for i, number in enumerate(ids):
        t = F(number, XUNIT)
        require(F("-.5") < t < F(".66"), "latent domain")
        err = max(
            abs(evaluate(PSTAR, t) - F(int(base[i] + steps[i]), mc.GRID)),
            abs(evaluate(MSTAR, t) - F(int(base[i]), mc.GRID)),
        )
        require(err < F(".00000491"), "alternative misses a cell")
    return ids


def reconstruction(r22, archives=None):
    mean, p = polynomials(archives=archives)
    panel, g, metal, base, v = mc.raw_design(r22)
    payment = order_test(r22, g, metal, v)
    steps = mc.extract(v, g)
    mc.certify(v, g, metal, base, steps)
    x = separators(mean, p, base, steps)
    t = alternative(base, steps)
    print(f"Sharp three-cell uniform error {float(payment):.12f} mag^2")
    print(f"Closest pair r383 in {panel.rows[383][0]} at x={x[383] / UNIT:.8f}")
    return [
        [f"r{i}", i, 1 + int(g[i]), int(base[i]), int(steps[i]), x[i], t[i]]
        for i in range(mc.N)
    ]


def stage(work, rows, replay):
    name = "conversion.plumb"
    template = (HERE / (name + ".in")).read_bytes()
    data = work / "data"
    content = c.packed(HEADER, rows)
    if not replay:
        data.mkdir(parents=True)
        (work / name).write_bytes(template)
        c.axis(
            data,
            "conversions",
            [r[0] for r in rows],
            "conversion.cells",
            "Dimensionless",
        )
        c.axis(data, "diagnostics", LABELS, "conversion.transform", "Dimensionless")
        (data / "sample.csv").write_text(content)
        (data / "z94.csv").write_bytes(SOURCE.read_bytes())
    require((work / name).read_bytes() == template, "unreviewed conversion program")
    require((data / "sample.csv").read_text() == content, "changed sample")
    require(
        (data / "z94.csv").read_bytes() == SOURCE.read_bytes(), "changed diagnostics"
    )


def run(binary, root, r22, work, replay, archives=None):
    rows = reconstruction(r22, archives)
    stage(work, rows, replay)
    checks = c.verify_run(work, binary, root, "conversion", replay)
    require(len(checks) == 13, "unexpected conversion check count")
    print(f"Verified the order test, {mc.N} separators and {mc.N} alternative inputs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    parser.add_argument("--archives", type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    exe = shutil.which(args.plumb)
    if not exe:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(exe).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.work.resolve(),
        args.replay,
        args.archives,
    )
