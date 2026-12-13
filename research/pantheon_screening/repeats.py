"""Directional tests for all eligible binary colour patterns at fixed host membership."""

import argparse
import csv
from fractions import Fraction as F
from functools import lru_cache
import math
from pathlib import Path
import shutil

import colour
from colour import (
    DEFAULT_SOURCE,
    HERE,
    axis,
    execute,
    fixed,
    normal,
    packed,
    receipt,
    source,
)

SINGLE = "0000000001"
LARGEST = "1010101011"
INPUTS = "83ff693ca0c639bee96b1d94bf7287993753b7becaf2f759d6c46c09f89b4486"
PATTERNS = "fca5e772f89d8c0b7ccf582794473cba8c4e07fec610f401ef30d3151b1d3554"
# repeat count, common power quantile, least separated feasible example.
DESIGNS = {
    "current": (6, F("1.4477"), SINGLE),
    "within": (10, F("1.3075"), SINGLE),
    "cepheids_only": (5, F("1.6294"), SINGLE),
    "tips_only": (2, F("1.8110"), LARGEST),
}
SIZE = F(".005")
Z_LO, Z_HI = F("2.575829"), F("2.575830")


def millimags(x):
    y = F(x) * 1000
    if y.denominator != 1:
        raise ValueError("unexpected input precision")
    return int(y)


def pattern_table():
    return "\n".join(source(HERE / "colour_patterns.csv", PATTERNS)) + "\n"


def verify_inputs():
    parent = HERE.parent / "stellar_reductions"
    pairs = csv.DictReader(source(parent / "pairs.csv", colour.PAIRS))
    tips = list(csv.DictReader(source(parent / "tip_fields.csv", colour.TIPS)))[:10]
    extracted = []
    for pair, tip in zip(pairs, tips, strict=True):
        if pair["host"] != tip["field"]:
            raise ValueError("inconsistent design order")
        extracted.append([pair["host"], pair["a"], pair["b"], tip["colour"], tip["LW"]])
    if packed("host a b colour LW", extracted).splitlines() != source(
        HERE / "design_inputs.csv", INPUTS
    ):
        raise ValueError("design inputs differ from the stellar reductions")


def read_data():
    rows = list(csv.DictReader(source(HERE / "design_inputs.csv", INPUTS)))
    a = [millimags(r["a"]) for r in rows]
    b = [millimags(r["b"]) for r in rows]
    k = [millimags(r["colour"]) for r in rows]
    q = [("F356W", "F444W").index(r["LW"]) for r in rows]
    if min(a + b) <= 0:
        raise ValueError("missing host error")
    return (
        k,
        q,
        {
            "current": [i * i + j * j for i, j in zip(a, b, strict=True)],
            "within": [(i + j) ** 2 for i, j in zip(a, b, strict=True)],
            "cepheids_only": [i * i for i in a],
            "tips_only": [j * j for j in b],
        },
    )


def projection(mask, k, q, v):
    # Centre the mask and colours separately in each filter. Integer
    # moments use a common denominator for the inverse-variance weights.
    if len(mask) != 10 or set(mask) != {"0", "1"} or set(q) != {0, 1} or min(v) <= 0:
        raise ValueError("invalid design")
    den = math.lcm(*v)
    wt = [den // vi for vi in v]
    bits = list(map(int, mask))
    totals, flags, colours = ([0, 0] for _ in range(3))
    kk = ku = 0
    for bit, x, g, w in zip(bits, k, q, wt, strict=True):
        totals[g] += w
        flags[g] += bit * w
        colours[g] += x * w
        kk += x * x * w
        ku += x * bit * w
    colour_norm = kk - sum(F(t * t, w) for t, w in zip(colours, totals, strict=True))
    cross = ku - sum(
        F(t * r, w) for t, r, w in zip(colours, flags, totals, strict=True)
    )
    if colour_norm <= 0:
        raise ValueError("colour has no variation within either filter")
    slope = cross / colour_norm
    intercept = [
        F(r, w) - slope * F(t, w)
        for t, r, w in zip(colours, flags, totals, strict=True)
    ]
    residual = [
        bit - intercept[g] - slope * x for bit, x, g in zip(bits, k, q, strict=True)
    ]
    direction = [r * F(10**6, vi) for r, vi in zip(residual, v, strict=True)]
    if sum(direction) or colour.dot(direction, k) or colour.dot(direction, q):
        raise ValueError("direction still depends on calibration")
    info = colour.dot(direction, bits)
    if info <= 0 or info != colour.dot(residual, direction):
        raise ValueError("no separated direction")
    return [den, *totals, *flags, *colours, kk, ku], info, direction


def bracket(z):
    if z <= 0:
        raise ValueError("positive distance required")
    base = 10**7
    p = math.isqrt((z.numerator * base * base) // z.denominator)
    return F(p, base), F(p + 1, base)


def cases(text):
    rows = list(csv.DictReader(text.splitlines()))
    if len(rows) != 45:
        raise ValueError("wrong number of response patterns")
    k, q, noise = read_data()
    table = []
    designs = {}
    for tag, (n, _, example) in DESIGNS.items():
        group = designs[tag] = {}
        for row in rows:
            mask = row["id"].split("_")[0].removeprefix("m")
            moments, info, _ = projection(mask, k, q, noise[tag])
            lo, hi = F(row["t_lo"]), F(row["t_hi"])
            if mask in group or not 0 < lo < hi:
                raise ValueError("duplicate or invalid response")
            dl = bracket(lo * lo * info)[0]
            du = bracket(hi * hi * info)[1]
            group[mask] = (dl, du)
            table.append(
                [
                    tag + "_" + mask,
                    *moments,
                    row["t_lo"],
                    row["t_hi"],
                    fixed(dl, 7),
                    fixed(du, 7),
                    n,
                    int(mask == example),
                ]
            )
        if any(
            group[example][1] >= lo
            for mask, (lo, _) in group.items()
            if mask != example
        ):
            raise ValueError("least separated pattern changed")
    return designs, packed(
        "id den w0 w1 u0 u1 k0 k1 kk ku t_lo t_hi d_lo d_hi n hardest", table
    )


@lru_cache(maxsize=2048)
def cdf(z):
    if z < 0:
        lower, upper = cdf(-z)
        return 1 - upper, 1 - lower
    if z > 6:
        return cdf(F(6))[0], F(1)
    return normal(z)


def budget(group, effective, g):
    # For robustness to smaller variance we also need g positive at
    # the true pattern. The negative g is used only for known covariance.
    cutoffs = [bracket(effective * lo**2)[0] - g for lo, _ in group.values()]
    if min(cutoffs) <= 0:
        raise ValueError("nonpositive test threshold")
    return sum(cdf(-z)[1] for z in cutoffs), cdf(g)[0]


def tests(tag, effective, g):
    """Construct size-controlled tests for one bound noise model."""
    if (
        not isinstance(effective, (int, F))
        or effective <= 0
        or not isinstance(g, (int, F))
    ):
        raise ValueError(
            "need a positive rational information multiplier and rational margin"
        )
    if tag not in DESIGNS:
        raise ValueError("unknown design")
    if tag == "within" and g < 0:
        raise ValueError("the variance bound needs a nonnegative power margin")
    group = cases(pattern_table())[0][tag]
    if budget(group, effective, F(g))[0] > SIZE:
        raise ValueError("test exceeds the false-alarm budget")
    k, q, noise = read_data()
    return {
        mask: (direction, info, bracket(effective * lo**2)[0] - g)
        for mask, (lo, _) in group.items()
        for _, info, direction in [projection(mask, k, q, noise[tag])]
    }


def upper(d, effective):
    return cdf(bracket(effective * d**2)[1] - Z_LO)[1]


def verify(designs):
    if not (
        cdf(Z_LO)[1] < 1 - SIZE < cdf(Z_HI)[0]
        and cdf(F("1.281551"))[1] < F(".9") < cdf(F("1.281552"))[0]
    ):
        raise ValueError("invalid quantile")
    for tag, (n, g, key) in DESIGNS.items():
        group = designs[tag]
        d = group[key][1]
        size, power = budget(group, n, g)
        prior = upper(d, n - 1)
        if not (size < SIZE and prior < F(".9") < power):
            raise ValueError(f"{tag}: repeat bound failed")
        print(
            tag,
            n,
            key,
            *(f"{float(z):.10f}" for z in (d, size, power, prior, upper(d, 1))),
        )
    current = designs["current"]
    size, power = budget(current, 1, F("-1.1221"))
    if not size < SIZE or not power > F(".13090"):
        raise ValueError("one repetition under known covariance")
    print("known one", float(size), float(power))
    if not (
        upper(F("1.2744061"), 9) < F(".9")
        and cdf(bracket(10 * F("1.2744059") ** 2)[0] - Z_HI)[0] > F(".9")
    ):
        raise ValueError("linear comparison")
    d = current[SINGLE][1]
    limiting = upper(d, 1 / F(".187"))
    six_bad = upper(d, 6 / (1 + 5 * F(".025")))
    six_ok, power = budget(current, 6 / (1 + 5 * F(".016")), F("1.282"))
    if not (max(limiting, six_bad) < F(".9") and six_ok < SIZE and power > F(".9")):
        raise ValueError("correlated repeats")
    print(
        "six with rho=.016 size and power, .025 upper, .187 limiting upper",
        *map(float, (six_ok, power, six_bad, limiting)),
    )


def stage(work, text, replay):
    src = HERE / "repeats.plumb.in"
    if not replay:
        (work / "data").mkdir(parents=True)
        ids = [r.split(",", 1)[0] for r in text.splitlines()[1:]]
        axis(work / "data", "information", ids, "repeat.pattern", "Dimensionless")
        (work / "data/information.csv").write_text(text)
        shutil.copyfile(src, work / "repeats.plumb")
    if (work / "data/information.csv").read_text() != text or (
        work / "repeats.plumb"
    ).read_bytes() != src.read_bytes():
        raise ValueError("rebuild the reviewed repeated-design study")


def run(binary, root, directory, workspace, replay):
    # Recheck the field assignment bounds and every amplitude bracket
    # before using them to calibrate the tests.
    colour.run(binary, root, directory, workspace / "contrast", replay)
    work = workspace / "directions"
    verify_inputs()
    patterns = pattern_table()
    if patterns != (workspace / "contrast/data/masks.csv").read_text():
        raise ValueError("design differs from the verified pattern table")
    designs, text = cases(patterns)
    verify(designs)
    stage(work, text, replay)
    reviewed = HERE / "repeats.lock"
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if reviewed.read_bytes() != (work / "plumb.lock").read_bytes():
        raise ValueError("unapproved design lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/repeats", "--target", "repeats.plumb")
    else:
        execute(
            binary, work, "check", "--locked", "repeats.plumb", "--out", "runs/repeats"
        )
    findings = receipt(work, "repeats")
    if len(findings) != 6:
        raise ValueError("expected six directional design obligations")
    print("All", len(findings), "design checks passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument(
        "--design-only",
        action="store_true",
        help="use only the pinned design and response brackets",
    )
    p.add_argument("inputs", type=Path, nargs="?")
    p.add_argument("workspace", type=Path, nargs="?")
    args = p.parse_args()
    if args.design_only:
        if args.replay or args.inputs or args.workspace:
            p.error("run --design-only without a workspace, inputs or --replay")
        verify(cases(pattern_table())[0])
        raise SystemExit
    if not args.inputs or not args.workspace:
        p.error("supply inputs and a workspace or use --design-only")
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
