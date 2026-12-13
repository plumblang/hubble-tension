"""A sharp comparison under affine calibration and uncertain host abundances."""

import argparse
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

import abundance_errors as a
import coincidence as c
from colour import fixed
from geometric import layer_support, quantile
import sharp_weights as sw

require = c.require
ALL = "1" * 9
STARS = "id row host sign period colour metal numerator denominator"
MAPPING = (("positional",), c.NAMES[1:])
# Conditional floors need not be attained at equality. The other shifts
# have numerical witnesses in the corresponding primary reductions.
SHIFTS = (F(".0427"), F(".01424"), F(".048"), F(".0146"))


def families(fields, coefs):
    subsets = {}
    for tag, v in coefs.items():
        total = sum(v.values())
        patterns = layer_support(fields, {tag: {j: w / total for j, w in v.items()}})
        require(
            len(patterns) == 352 and ALL in patterns, "unrecognized response patterns"
        )
        subsets[tag] = {
            s: (p.mass * total, p.field, p.members) for s, p in patterns.items()
        }
    return subsets


def strength(panel, fields, coefs):
    on, _ = a.envelope(panel, fields, coefs)
    groups = families(fields, coefs)
    rows = []
    for group, (tags, (key, _, lo, hi, _)) in enumerate(
        zip(MAPPING, a.CHECKS, strict=True)
    ):
        require(
            all(groups[k].keys() == groups[key].keys() for k in tags),
            "different patterns",
        )
        for pattern in sorted(groups[key]):
            bits = tuple(map(int, pattern))
            share = sum(x * y for x, y in zip(bits, sw.PERCENT[:9], strict=True))
            mass, rule, chosen, order = max((*groups[k][pattern], k) for k in tags)
            require(
                0 < share <= 100
                and len(chosen) > 0
                and all(
                    int(h in chosen) == j
                    for j, h in zip(bits, sw.GROUPS[:9], strict=True)
                ),
                "wrong layer",
            )
            if pattern == ALL:
                require(
                    rule == "potential_0_4"
                    and chosen == on
                    and order == key
                    and lo < mass - c.ERROR < mass + c.ERROR < hi,
                    "wrong attaining response",
                )
                # Verify the maximum independently over assignments and fields,
                # including ties between different rules with the same active set.
                for k in tags:
                    for data in fields.values():
                        available = a.responders(data, set(coefs[k]), width=c.WIDTH)
                        if not set(sw.GROUPS[:9]) <= available:
                            continue
                        if k == key and available == on:
                            continue
                        require(
                            sum(coefs[k][h] for h in available) + c.ERROR
                            < mass - c.ERROR,
                            "unresolved maximum",
                        )
            else:
                require(
                    mass + c.ERROR < lo * (F(share, 100) - F(".009")),
                    "inadequate layer margin",
                )
            upper = F(math.ceil((mass + c.ERROR) * 10**10), 10**10)
            rows.append(
                [
                    f"m{group}_{pattern}_{rule}_{order}",
                    group,
                    *bits,
                    share,
                    fixed(upper, 10),
                ]
            )
    return rows


def scales():
    x = quantile(F("2.57582930"), F("2.57582931"), F(".995"))
    y = quantile(F("1.28155156"), F("1.28155157"), F(".9"))
    zlo, zhi = x[0] + y[0], x[1] + y[1]
    result = []
    for j, corr in enumerate(SHIFTS):
        key, _, lo, hi, _ = a.CHECKS[j % 2]
        require(0 < corr / hi < corr / lo < F(".15"), "outside example domain")
        amin, amax = c.LOW * corr / hi, c.LOW * corr / lo
        gap0, gap1 = amin - 4 * c.BIAS, amax - 4 * c.BIAS
        require(gap0 > 0 and gap1 > gap0, "ambiguous direction")
        bounds = [
            (amin, amax),
            (gap0 / 2, gap1 / 2),
            (gap0 / F(".8"), gap1 / F(".8")),
            (gap0 / (2 * zhi), gap1 / (2 * zlo)),
        ]
        values = []
        for lower, upper in bounds:
            values.extend(
                (
                    fixed(F(math.floor(lower * 10**10), 10**10), 10),
                    fixed(F(math.ceil(upper * 10**10), 10**10), 10),
                )
            )
        result.append([key, fixed(corr, 5), *values])
    return c.packed(
        "order C signal_lo signal_hi distance_lo distance_hi abundance_lo abundance_hi sigma_lo sigma_hi",
        result,
    )


def stage(work, stars, rows, replay):
    prog = "affine.plumb"
    template = (c.HERE / (prog + ".in")).read_bytes()
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        (work / prog).write_bytes(template)
    require((work / prog).read_bytes() == template, "unreviewed affine template")
    for name, header, entries in (
        ("stars", STARS, stars),
        ("layers", "id mapped a b c d e f g h i share upper", rows),
    ):
        f = folder / (name + ".csv")
        content = c.packed(header, entries)
        if not replay:
            c.axis(
                folder,
                name + "_axis",
                [r[0] for r in entries],
                "affine.design",
                "Dimensionless",
            )
            f.write_text(content)
        require(f.read_text() == content, "changed affine input")


def run(binary, root, r22, pp, work, replay):
    x, v, keep = c.system(r22)
    if not replay:
        c.stage_operator(work / "fit", x, v, keep)
    c.verify_projection(c.verify_run(work / "fit", binary, root, "projection", replay))
    hosts, dirs = c.directions(pp, root)
    full = c.catalogue(r22, 2662)
    require(tuple(hosts) == full.names[:-2], "host ordering")
    coefs = c.weights(full.names, full.rows, c.certified(x, v, dirs))
    rows = strength(full, c.read_fields(pp), coefs)
    stars, _ = sw.design(full)
    require(
        c.packed(STARS, stars) == (c.HERE / "sharp_weights.csv").read_text(),
        "different stellar weights",
    )
    limits = scales()
    require(limits == (c.HERE / "affine.csv").read_text(), "different scales")
    stage(work / "bounds", stars, rows, replay)
    checks = c.verify_run(work / "bounds", binary, root, "affine", replay)
    require(len(checks) == 12, "wrong native check count")
    print(limits, end="")
    print(
        "Verified 515 positive weights and 704 upper bounds under the affine calibration assumptions."
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("pp", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=c.DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.work.resolve(),
        args.replay,
    )
