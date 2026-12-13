"""Independent repeats when filter slopes and within-vector covariance are uncertain."""

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
import math
from pathlib import Path
import shutil
from typing import NamedTuple

import repeats as rep
from colour import (
    DEFAULT_SOURCE,
    HERE,
    axis,
    dot,
    execute,
    fixed,
    packed,
    receipt,
    use_data,
)

SLOPES = ("fixed", "common", "separate")
NOISE = ("diagonal", "paired", "arbitrary")
MARGIN = F("1.282")
GOAL = F(".9")
# The integers are proposed designs. Verification requires independent
# certificates of attainability and impossibility with one fewer.
COUNTS = ((5, 8, 28), (6, 10, 41), (50, 97, 254))


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** j * v * det([r[:j] + r[j + 1 :] for r in rows[1:]])
        for j, v in enumerate(rows[0])
    )


def solve(a, b):
    d = det(a)
    if d <= 0:
        raise ValueError("singular nuisance design")
    return [
        F(det([r[:j] + [v] + r[j + 1 :] for r, v in zip(a, b, strict=True)]), d)
        for j in range(len(b))
    ]


def integers(h):
    den = math.lcm(*(x.denominator for x in h))
    result = [int(x * den) for x in h]
    divisor = math.gcd(*result)
    if not divisor:
        raise ValueError("zero direction")
    return tuple(i // divisor for i in result)


def fixed_slope_input(z, beta):
    """Return z + beta*k in magnitudes, in the locked ten-host order."""
    k, _, _ = rep.read_data()
    return [v + beta * F(c, 1000) for v, c in zip(z, k, strict=True)]


def basis(order, k, q):
    if order not in SLOPES:
        raise ValueError("unknown calibration")
    ones = [1] * 10
    return [ones, q, k, [x * g for x, g in zip(k, q, strict=True)]][
        : 2 + SLOPES.index(order)
    ]


def circuits(x):
    # Signed minors cancel all nuisance columns. Duplicate directions
    # occur when a minor vanishes and a smaller support suffices.
    result = set()
    for ix in combinations(range(10), len(x) + 1):
        a = [[c[i] for i in ix] for c in x]
        h = [0] * 10
        for j, i in enumerate(ix):
            h[i] = (-1) ** j * det([r[:j] + r[j + 1 :] for r in a])
        if any(h):
            c = integers(h)
            if any(dot(b, c) for b in x):
                raise ValueError("failed signed minor")
            result.update((c, tuple(-v for v in c)))
    return sorted(result)


def gls(x, v, u):
    def inner(a, b):
        return sum(F(i * j, s) for i, j, s in zip(a, b, v, strict=True))

    beta = solve([[inner(a, b) for a in x] for b in x], [inner(b, u) for b in x])
    r = [z - dot(t, beta) for z, t in zip(u, zip(*x, strict=True), strict=True)]
    return integers([i / j for i, j in zip(r, v, strict=True)]), beta


@dataclass(frozen=True)
class Direction:
    h: tuple
    variance: int
    distance2: F
    cut: F


class Proof(NamedTuple):
    rules: dict
    cuts: dict
    count: int
    hardest: str
    size: F
    distance2: F
    share: F
    ceiling: F
    coefficients: list


def direction(n, x, u, step, h, variance):
    if variance <= 0 or step <= 0 or any(dot(b, h) for b in x) or dot(u, h) <= 0:
        raise ValueError("invalid signal or cancellation")
    d2 = (1000 * step * dot(u, h)) ** 2 / variance
    cut = rep.bracket(n * d2)[0] - MARGIN
    if cut <= 0 or (cut + MARGIN) ** 2 > n * d2:
        raise ValueError("unverified cutoff")
    return Direction(h, variance, d2, cut)


def distances(order, metric, records):
    k, q, noise = rep.read_data()
    x = basis(order, k, q)
    n = COUNTS[SLOPES.index(order)][NOISE.index(metric)]
    marginal = [math.isqrt(i) for i in noise["within"]]
    if [v * v for v in marginal] != noise["within"]:
        raise ValueError("invalid marginal scales")
    corr = metric == "arbitrary"
    v = noise["current" if metric == "diagonal" else "within"]
    if corr:
        pool = [(dot(map(abs, c), marginal), c) for c in circuits(x)]
    tests = {}
    coefs = {}
    for mask, (step, _) in records.items():
        u = tuple(map(int, mask))
        if corr:
            _, h, scale = max((F(dot(u, c), s), c, s) for s, c in pool)
            variance = scale**2
        else:
            h, coefs[mask] = gls(x, v, u)
            variance = dot([j * j for j in h], v)
        tests[mask] = direction(n, x, u, step, h, variance)
    return tests, n, x, v, marginal, coefs


def grouped(tests):
    cut = {}
    for rule in tests.values():
        cut[rule.h] = min(cut.get(rule.h, rule.cut), rule.cut)
    return cut


def size_bound(order, metric, cuts, marginal):
    tails = {h: rep.cdf(-cut)[1] for h, cut in cuts.items()}
    cost = sum(tails.values())
    if (order, metric) != ("common", "arbitrary"):
        return cost
    # The same covariance cannot maximize both leading variances.
    # Split by the unknown covariance of two scaled host differences.
    bounds = []
    for j, h in enumerate(sorted(cuts, key=cuts.get)[:2]):
        den = dot(map(abs, h), marginal)
        p, q = (F(h[i] * marginal[i], den) for i in (1, 3))
        if not (p * q < 0 if j == 0 else p * q > 0):
            raise ValueError("expected opposite and matching signs")
        hi = rep.bracket(p * p + q * q - 2 * p * q * F(".9"))[1]
        sd = 1 - abs(p) - abs(q) + hi
        if not (0 < sd < 1):
            raise ValueError("invalid variance bound")
        z = cuts[h] / sd
        # Round toward zero before bounding the tail by a Taylor sum.
        z = F(math.floor(z * 10**7), 10**7)
        bounds.append(cost - tails[h] + rep.cdf(-z)[1])
    if len(bounds) != 2 or not (cost > rep.SIZE > max(bounds)):
        raise ValueError("covariance split did not certify the cutoffs")
    return max(bounds)


def rival(order, metric, n, x, v, marginal, mask, rule, hi, coefs):
    """Supply feasible nuisance and Gaussian error laws to hide one shift."""
    u = tuple(map(int, mask))
    if metric == "arbitrary":
        t = F(1000 * dot(u, rule.h), dot(map(abs, rule.h), marginal))
        # Column order 1, filter, colour in mmag, filter times colour in mmag.
        beta = {
            "fixed": [F(25, 51), F(26, 51)],
            "common": [F(i, 78757) for i in (399403, 5371, -286)],
            "separate": [0, t * (F(".092") + F(1359, 130)), 0, -t / 130],
        }[order]
    else:
        beta = coefs[mask]
    r = [z - dot(row, beta) for z, row in zip(u, zip(*x, strict=True), strict=True)]
    if metric == "arbitrary":
        metric2 = max(
            F((1000 * z) ** 2, s * s) for z, s in zip(r, marginal, strict=True)
        )
        if metric2 != t * t:
            raise ValueError("infeasible common latent shift")
    else:
        metric2 = sum(F((1000 * z) ** 2, s) for z, s in zip(r, v, strict=True))
    # For unknown covariance include a strictly positive independent
    # component of every indicator variance, preserving all marginals.
    share = F(1) if metric == "diagonal" else F(".999")
    d2 = hi * hi * metric2
    z = rep.bracket((n - 1) * d2 / share)[1] - rep.Z_LO
    ceiling = rep.cdf(z)[1]
    if not (rule.distance2 < d2 and ceiling < GOAL):
        raise ValueError("one fewer may suffice")
    return d2, share, ceiling, beta


def signals():
    table = list(csv.DictReader(rep.pattern_table().splitlines()))
    result = {r["id"][1:11]: (F(r["t_lo"]), F(r["t_hi"])) for r in table}
    if len(result) != 45 or not all(0 < a < b for a, b in result.values()):
        raise ValueError("incomplete signal brackets")
    return result


def verify(order, metric, records):
    tests, n, x, v, marginal, coefs = distances(order, metric, records)
    cuts = grouped(tests)
    cost = size_bound(order, metric, cuts, marginal)
    if not (cost < rep.SIZE and rep.cdf(MARGIN)[0] > GOAL):
        raise ValueError("failed size or power")
    hardest = min(tests, key=lambda mask: tests[mask].distance2)
    d2, share, ceiling, beta = rival(
        order,
        metric,
        n,
        x,
        v,
        marginal,
        hardest,
        tests[hardest],
        records[hardest][1],
        coefs,
    )
    print(
        order,
        metric,
        n,
        len(cuts),
        hardest,
        *(f"{float(z):.10f}" for z in (cost, d2**0.5, ceiling)),
    )
    return Proof(tests, cuts, n, hardest, cost, d2, share, ceiling, beta)


def tables():
    records = signals()
    if not (rep.cdf(rep.Z_LO)[1] < 1 - rep.SIZE and rep.cdf(F("1.281551"))[1] < GOAL):
        raise ValueError("unverified Gaussian quantiles")
    k, q, noise = rep.read_data()
    matrix = [
        [1] * 10,
        q,
        k,
        [v * w for v, w in zip(k, q, strict=True)],
        noise["current"],
        noise["within"],
        [math.isqrt(i) for i in noise["within"]],
    ]
    certificate, examples, summary = [], [], []
    for i, order in enumerate(SLOPES):
        for j, metric in enumerate(NOISE):
            rules, cuts, n, hardest, cost, d2, share, ceiling, beta = verify(
                order, metric, records
            )
            name = f"{order}_{metric}"
            for mask, rule in rules.items():
                lo = records[mask][0]
                certificate.append(
                    [
                        f"{name}_{mask}",
                        i,
                        j,
                        n,
                        fixed(lo, 10),
                        fixed(cuts[rule.h], 7),
                        *rule.h,
                        *map(int, mask),
                    ]
                )
            hi = records[hardest][1]
            den = math.lcm(*(x.denominator for x in beta))
            nums = [int(x * den) for x in beta] + [0] * (4 - len(beta))
            m = d2 / hi**2
            examples.append(
                [
                    name,
                    i,
                    j,
                    n,
                    fixed(hi, 10),
                    fixed(share, 3),
                    *nums,
                    den,
                    m.numerator,
                    m.denominator,
                    *map(int, hardest),
                ]
            )
            summary.append(
                [
                    order,
                    metric,
                    n,
                    len(cuts),
                    hardest,
                    fixed(rep.bracket(d2)[1], 7),
                    fixed(F(math.ceil(cost * 10**8), 10**8), 8),
                    fixed(F(math.ceil(ceiling * 10**6), 10**6), 6),
                ]
            )
    flags = " ".join(f"u{i}" for i in range(10))
    weights = " ".join(f"h{i}" for i in range(10))
    return dict(
        directions=packed(f"id slope noise n step cut {weights} {flags}", certificate),
        limits=packed(
            f"id slope noise n step share b0 bq bk bqk den top base {flags}", examples
        ),
        model="".join(",".join(map(str, row)) + "\n" for row in matrix),
        summary=packed(
            "slopes noise vectors tests hardest distance_hi size_hi prior_hi", summary
        ),
    )


def stage(work, data, replay=False):
    folder = work / "data"
    template = HERE / "robust.plumb.in"
    if not replay:
        folder.mkdir(parents=True)
        for tag in ("directions", "limits"):
            labels = [row["id"] for row in csv.DictReader(data[tag].splitlines())]
            axis(folder, tag, labels, "precision." + tag, "Dimensionless")
        axis(
            folder,
            "fields",
            ["one", "q", "k", "kq", "diagonal", "paired", "sd"],
            "precision.field",
            "Dimensionless",
        )
        hosts = [
            row["host"]
            for row in csv.DictReader(
                rep.source(HERE / "design_inputs.csv", rep.INPUTS)
            )
        ]
        axis(folder, "galaxies", hosts, "precision.galaxy", "Dimensionless")
        for tag in ("directions", "limits", "model"):
            (folder / f"{tag}.csv").write_text(data[tag])
        shutil.copyfile(template, work / "robust.plumb")
    for tag in ("directions", "limits", "model"):
        if (folder / f"{tag}.csv").read_text() != data[tag]:
            raise ValueError(f"{tag}: changed design data")
    if template.read_bytes() != (work / "robust.plumb").read_bytes():
        raise ValueError("changed design equations")


def run(binary, root, work, replay):
    use_data(root)
    data = tables()
    if data["summary"] != (HERE / "robust.csv").read_text():
        raise ValueError("review the design summary")
    stage(work, data, replay)
    reviewed = HERE / "robust.lock"
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed design lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/robust", "--target", "robust.plumb")
    else:
        execute(
            binary, work, "check", "--locked", "robust.plumb", "--out", "runs/robust"
        )
    findings = receipt(work, "robust")
    if len(findings) != 5:
        raise ValueError("missing robust design obligations")
    print("All", len(findings), "robust design checks passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
