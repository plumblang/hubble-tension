"""Conditional separation of stellar means under a common abundance offset per galaxy."""

import argparse
from collections import defaultdict
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

import coincidence as c
from abundance_errors import CHECKS, envelope as verify_layer
from colour import fixed
from geometric import CONTROL

require = c.require
UNIT = 1 << c.BITS
P, J, Q = F("2.17"), F("2.57"), F(13)
RADIUS = F("0.03")
SCREENED = tuple(sorted(CONTROL | set(c.EXTRA)))
PAIRS = ((3095, 3110, 3095, 3125), (3061, 3123, 3111, 3123))
K0 = F(1, 30)
CUTS = (125, 250, 500, 750, 1000, 1500, 2000, 3000, 5000, 10000)
POINTS = (
    ("pub_floor", ("positional",), F("0.0427")),
    ("map_floor", c.NAMES[1:], F("0.01424")),
    ("pub", ("positional",), F("0.048")),
    ("alt", ("q00",), F("0.0146")),
)


def anchor_rows(panel):
    def delta(i, j):
        a, b = panel.rows[i], panel.rows[j]
        require(a[0] == b[0] == "LMC" and a[3] == b[3], "unmatched screened pair")
        return F(a[1] - b[1], UNIT), F(a[2] - b[2], 100)

    for n, (a, b, d, e) in enumerate(PAIRS):
        v, w = delta(a, b), delta(d, e)
        det = abs(v[0] * w[1] - v[1] * w[0])
        require(
            det > 0 and 2 * (abs(v[1 - n]) + abs(w[1 - n])) < (P, J)[n] * det,
            "anchor slope",
        )
    x, y = (panel.rows[i] for i in (2444, 2523))
    require(
        x[0] == y[0] == "N4258"
        and (
            2 + P * abs(x[1] - y[1]) / UNIT + J * abs(x[2] - y[2]) / 100
            < Q * (F(abs(x[3] - y[3]), UNIT) - RADIUS)
        ),
        "anchor abundance slope",
    )


def gap(centres, shift=RADIUS):
    """Bound E|t-x| for bracketing centres, or twice the one-sided gap.

    Return both the effective radius and the one-sided endpoint term.
    All input centres are integer multiples of 2^-37 dex.
    """
    require(centres and shift >= 0, "need a nonempty cover")
    xs = sorted(set(centres))
    span = shift * UNIT
    left, right = math.floor(-span), math.ceil(span)
    end = max(F(0), xs[0] + span, span - xs[-1])
    # At t in [a,b], mix (b-t)/(b-a) on a and the rest on b.
    # The mean absolute gap 2(t-a)(b-t)/(b-a) is largest at the midpoint.
    top = max(
        (b - a for a, b in zip(xs, xs[1:]) if b >= left and a <= right), default=0
    )
    return max(2 * end, F(top, 2)) / UNIT, end / UNIT


def local_curves(rows, other):
    # Upper bounds on 2.17 |Delta p| + 2.57 |Delta k|, in thousandths.
    # Keep the cheapest period and colour match at each abundance difference.
    units = 10000 * UNIT
    supports = {}
    for p, k, z in rows:
        for q, j, w in other:
            price = 21700 * abs(p - q) + 257 * UNIT * abs(k - j)
            x = w - z
            if x not in supports or price < supports[x]:
                supports[x] = price
    last = max(supports.values())
    cuts = sorted({min(last, limit * units // 1000) for limit in CUTS} | {last})
    options = []
    previous = -1
    for budget in cuts:
        xs = [x for x, v in supports.items() if v <= budget]
        if len(xs) == previous or not xs:
            continue
        previous = len(xs)
        size, end = gap(xs)
        options.append((size, 2 + F(budget, units) + Q * end))
    return options


def envelope(options):
    # Discard coefficientwise dominated affine upper bounds.
    slopes = []
    for a, b in sorted(set(options)):
        if not slopes or b < slopes[-1][1]:
            slopes.append((a, b))
    require(slopes, "no measured upper bound")
    return slopes


def covers(panel):
    anchor_rows(panel)
    groups = defaultdict(list)
    for h, p, k, z in panel.rows.values():
        groups[h].append((p, k, z))
    require(set(SCREENED) <= set(groups), "missing control")
    require(len({z for _, _, z in groups["LMC"]}) == 1, "LMC must remain one atom")
    return {
        h: envelope(op for k in SCREENED for op in local_curves(data, groups[k]))
        for h, data in sorted(groups.items())
        if h not in SCREENED
    }


def ordered(panel, by_host, field, width):
    _, off, edges = c.field_order(panel.names, field, width)
    require(set(SCREENED) <= off, "lost an assumed control")
    result = {}
    for h in sorted(set(panel.names) - off):
        candidates = {h} | {j for i, j in edges if i == h}
        result[h] = envelope(
            op for j in sorted(candidates & set(by_host)) for op in by_host[j]
        )
    require(result, "no old response")
    return result


def coefficients(curves, weights, rho=F(0)):
    require(
        set(curves) <= set(weights) and min(weights.values()) > 0,
        "invalid old sensitivity",
    )
    mass = metal = slope = F(0)
    for h, options in curves.items():
        d, m = min(options, key=lambda pair: 2 * K0 * pair[0] + rho * pair[1])
        mass += weights[h]
        metal += weights[h] * d
        slope += weights[h] * m
    return (mass, metal, slope)


def summary(curves, weights, target):
    mass, metal, _ = coefficients(curves, weights)
    base = c.LOW * (target - c.ERROR) - 4 * c.BIAS * mass
    cap = c.ERROR + (4 * c.BIAS * mass + 2 * K0 * metal) / c.LOW
    require(base > 2 * K0 * metal and metal > 0, "no positive gap")
    necessary = base / (2 * metal)
    scatter = (base - 2 * K0 * metal) / (8 * K0 * mass)
    # Each choice supplies a rigorous inequality. Update until it is tight
    # for the same choice at the resulting lower bound.
    rho = F(0)
    for _ in range(100):
        _, d, m = coefficients(curves, weights, rho)
        lower = (base - 2 * K0 * d) / m
        if lower == rho:
            return cap, necessary, scatter, rho
        require(lower > rho, "inconsistent lower bound")
        rho = lower
    raise ValueError("unresolved comparison choice")


def ceil(value):
    return F(math.ceil(value * 10**10), 10**10)


def row(curves, weights, target):
    _, _, _, rho = summary(curves, weights, target)
    mass, metal, _ = coefficients(curves, weights)
    _, cost, price = coefficients(curves, weights, rho)
    # Round once, outwards. These coefficients also suffice for the native checks.
    m, z, d, r = map(ceil, (mass, metal, cost, price))
    base = c.LOW * (target - c.ERROR) - 4 * c.BIAS * m
    bounds = (
        c.ERROR + (4 * c.BIAS * m + 2 * K0 * z) / c.LOW,
        base / (2 * z),
        min(F(".015"), (base - 2 * K0 * z) / (8 * K0 * m)),
        (base - 2 * K0 * d) / r,
    )
    require(
        bounds[0] < target and 0 < bounds[3] <= rho and min(m, z, d, r) > 0 and d >= z,
        "empty or reversed bound",
    )
    return tuple(fixed(v, 10) for v in (m, z, d, r)), bounds


def design(panels, fields, coefs):
    small, large = (panels[n] for n in c.BOTH)
    verify_layer(large, fields, coefs)
    anchor_rows(small)
    require(all(large.rows[i] == v for i, v in small.rows.items()), "changed subdesign")
    all_covers = covers(large)
    require(
        all(
            all_covers[h][0][0] < F(".022") and all_covers[h][0][1] < 13
            for h in c.PANEL
        ),
        "lost uniform screen bound",
    )
    for _, target, lo, hi, _ in CHECKS:
        require(
            0 < c.LOW * target / hi - 4 * c.BIAS < c.LOW * target / lo - 4 * c.BIAS,
            "empty witness",
        )
    table = []
    results = []
    for n in c.BOTH:
        panel = panels[n]
        cover = {h: v for h, v in all_covers.items() if h in panel.extrema}
        for wide, width in enumerate((F(1), c.WIDTH)):
            orders = {
                f: ordered(panel, cover, fields[f], width) for f in sorted(fields)
            }
            for code, (label, tags, target) in enumerate(POINTS):
                bounds = []
                for name, curves in orders.items():
                    for tag in tags:
                        vals, limits = row(curves, coefs[tag], target)
                        table.append(
                            [
                                f"{label}_{tag}_{name}_{wide}_{n}",
                                n,
                                wide,
                                code,
                                fixed(target, 5),
                                *vals,
                            ]
                        )
                        bounds.append(limits)
                outer = [
                    fn(m)
                    for fn, m in zip((max, min, min, min), zip(*bounds), strict=True)
                ]
                results.append(
                    [
                        label,
                        n,
                        wide,
                        len(bounds),
                        fixed(target, 5),
                        fixed(ceil(outer[0]), 10),
                        *[fixed(-ceil(-v), 10) for v in outer[1:]],
                    ]
                )
    require(len(table) == 420 and len(results) == 16, "incomplete comparison")
    indices = sorted({i for pair in PAIRS for i in pair} | {2444, 2523})
    anchors = [[f"r{i}", i, *large.rows[i][1:]] for i in indices]
    return (
        anchors,
        table,
        c.packed(
            "case stars wide fields shift cap K_min scatter_min_capped rho_min", results
        ),
    )


def stage(work, anchors, table, replay):
    prog = "host_offsets.plumb"
    template = (c.HERE / (prog + ".in")).read_bytes()
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        (work / prog).write_bytes(template)
    require((work / prog).read_bytes() == template, "unreviewed template")
    for name, header, rows in (
        ("anchors", "id row logp colour metal", anchors),
        ("bounds", "id stars wide example target mass metal cost price", table),
    ):
        f = folder / (name + ".csv")
        content = c.packed(header, rows)
        if not replay:
            c.axis(
                folder,
                name + "_axis",
                [r[0] for r in rows],
                "offsets.design",
                "Dimensionless",
            )
            f.write_text(content)
        require(f.read_text() == content, "changed design input")


def run(binary, root, r22, pp, work, replay):
    x, v, keep = c.system(r22)
    if not replay:
        c.stage_operator(work / "fit", x, v, keep)
    c.verify_projection(c.verify_run(work / "fit", binary, root, "projection", replay))
    hosts, dirs = c.directions(pp, root)
    panels = {n: c.catalogue(r22, n) for n in c.BOTH}
    full = panels[2662]
    require(tuple(hosts) == full.names[:-2], "host ordering")
    coefs = c.weights(full.names, full.rows, c.certified(x, v, dirs))
    anchors, table, results = design(panels, c.read_fields(pp), coefs)
    require((c.HERE / "host_offsets.csv").read_text() == results, "different bounds")
    stage(work / "bounds", anchors, table, replay)
    checks = c.verify_run(work / "bounds", binary, root, "host_offsets", replay)
    require(len(checks) == 11, "wrong number of native checks")
    print(results, end="")
    print(
        "The two mean sets are disjoint at K=1/30 for shared host coordinates with no individual spread."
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
