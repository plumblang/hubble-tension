"""Worst transfer through signed stellar fits at every possible force level."""

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

from population import HERE, SECOND, THIRD, population
from influence import (
    GRID,
    NAMES,
    STARS,
    axis,
    certified,
    directions,
    stage_operator,
    system,
    verify_projection,
    verify_run,
)
from geometric import (
    ANCHORS,
    CONTROL,
    PANEL,
    ROUNDED,
    WIDTH,
    interval,
    read_fields,
    responders,
)
from colour import packed
from targets import DEFAULT_SOURCE


K = 10**14
U = sum(ROUNDED)
DEN = GRID * K * U
ERR = 2 * DEN // 10**12
R = 10**7
MODES = ("period", "common", "separate", "fresh")


def log10_bounds():
    # log 10 = 3 log 2 + log(5/4), via the positive atanh series.
    lo, hi = F(0), F(0)
    for count, b in ((3, 3), (1, 9)):
        part = sum(F(2 * count, (2 * j + 1) * b ** (2 * j + 1)) for j in range(40))
        lo += part
        hi += part + F(2 * count, 81 * b**81) / (1 - F(1, b * b))
    return lo, hi


def coefficients(periods):
    loglo, loghi = log10_bounds()
    unit = 10**30
    if F(3**46, math.factorial(46)) / (1 - F(3, 47)) * unit >= 1:
        raise ValueError("unverified exponential tail")
    for p in periods:
        y = (7705 + 2754 * F(float(p))) / 10000
        a, b = math.floor(loglo * y * unit), math.ceil(loghi * y * unit)
        if not 0 < a <= b <= 3 * unit:
            raise ValueError("invalid log mass")
        x = z = lo = hi = unit
        for j in range(1, 46):
            x = x * a // (j * unit)
            z = -(-z * b // (j * unit))
            lo += x
            hi += z
        hi += 1
        m = lo // unit
        if not 5 <= m < 13 or hi > (m + 1) * unit:
            raise ValueError("unresolved mass cell")
        values = []
        for table in (SECOND, THIRD):
            v = 65 + table[m - 5]
            slope = table[m - 4] - table[m - 5]
            endpoints = [(v * unit + slope * (s - m * unit)) * K for s in (lo, hi)]
            num = round(F(endpoints[0], 100 * unit))
            if max(abs(x - num * 100 * unit) for x in endpoints) > 100 * unit:
                raise ValueError("inexact crossing bound")
            values.append(num)
        yield tuple(values)


@dataclass(frozen=True)
class Layer:
    key: str
    forced: tuple
    optional: tuple

    def choose(self, values):
        return self.forced + tuple(j for j in self.optional if values[j] < 0)


def patterns(fields, hosts, width=WIDTH, anchors=ANCHORS):
    for rule, field in fields.items():
        edges = [interval(field[h], width) for h in hosts]
        cap = min(interval(field[h], width)[1] for h in anchors)
        for j, (m, _) in enumerate(edges):
            if m >= cap:
                continue
            # A responding host with largest lower endpoint m. The threshold
            # can sit immediately above m, even when upper endpoints tie it.
            fixed = tuple(i for i, (_, hi) in enumerate(edges) if i == j or hi <= m)
            free = tuple(
                i for i, (lo, hi) in enumerate(edges) if i != j and lo <= m < hi
            )
            yield Layer(rule + "_" + hosts[j], fixed, free)


def lowest(layers, v):
    return min(
        (sum(v[j] for j in layer.choose(v)), i) for i, layer in enumerate(layers)
    )


def totals(hosts, members, values):
    t = [0] * len(hosts)
    for j, value in zip(members, values, strict=True):
        t[j] += value
    return t


def parts(hosts, members, contrast, weight, slopes, mode, ratio):
    # For any trial ratio q, minimize numerator minus q times denominator.
    # Retain both sums for the realizing choice.
    if mode not in MODES:
        raise ValueError("missing transfer assumption")
    bounds = (
        slopes
        if mode == "period"
        else [(411 * K // 100, 517 * K // 100)] * len(members)
    )
    if mode in ("common", "period"):
        left = right = [
            a if (signal * R - ratio * w) * (a - b) < 0 else b
            for (a, b), signal, w in zip(bounds, contrast, weight, strict=True)
        ]
    else:
        left = [
            min(a, b) if signal >= 0 else max(a, b)
            for (a, b), signal in zip(bounds, contrast, strict=True)
        ]
        right = [
            max(a, b) if w >= 0 else min(a, b)
            for (a, b), w in zip(bounds, weight, strict=True)
        ]
    num = totals(
        hosts,
        members,
        (signal * u * U for signal, u in zip(contrast, left, strict=True)),
    )
    if mode == "fresh":
        t = dict(zip(PANEL, ROUNDED, strict=True))
        num = [t.get(h, 0) * 411 * (K // 100) * GRID for h in hosts]
    den = totals(
        hosts, members, (w * v * U for w, v in zip(weight, right, strict=True))
    )
    return num, den


def margin(a, b, q):
    return [signal * R - q * w for signal, w in zip(a, b, strict=True)]


def pick(layer, num, den, q):
    selected = layer.choose(margin(num, den, q))
    return sum(num[j] for j in selected), sum(den[j] for j in selected), selected


def certify(hosts, layers, members, contrast, weight, slopes, mode):
    def evaluate(q):
        return parts(hosts, members, contrast, weight, slopes, mode, q)

    def search(q):
        num, den = evaluate(q)
        val, k = lowest(layers, margin(num, den, q))
        a, b, selected = pick(layers[k], num, den, q)
        if a * R - b * q != val:
            raise ValueError("inconsistent optimum")
        return a, b, k, selected

    # Discrete fractional programming. A small integer grid is enough
    # because the two endpoint inequalities are verified independently.
    q = 0
    for _ in range(16):
        a, b, _, _ = search(q)
        updated = (a - ERR) * R // (b + ERR)
        if updated == q:
            break
        q = updated
    else:
        raise ValueError("ratio iteration did not converge")
    num, den = evaluate(q)
    records = []
    gap = margin(num, den, q)
    for layer in layers:
        active = layer.choose(gap)
        a, b = sum(num[j] for j in active), sum(den[j] for j in active)
        if (a - ERR) * R < q * (b + ERR) or q <= 0:
            raise ValueError("lower bound not established")
        records.append((a - ERR, b + ERR))
    a, b, k, selected = search(q + 1)
    if (a + ERR) * R >= (q + 1) * (b - ERR) or b - ERR <= DEN // 2:
        raise ValueError("no attainable nearby upper bound")
    return (
        q,
        records,
        (layers[k].key, tuple(hosts[j] for j in sorted(selected)), a + ERR, b - ERR),
    )


def value(n, div=DEN, up=False):
    a = 10**12
    t = -(-n * a // div) if up else n * a // div
    if t < 0:
        raise ValueError("unexpected sign on a positive scale")
    return f"{t // a}.{t % a:012d}"


def tables(hosts, fields, names, slopes, vectors):
    members = [hosts.index(h) for h in names]
    layers = list(patterns(fields, hosts))
    if (
        len(hosts),
        len(fields),
        len(members),
        len(slopes),
        len(layers),
        len(vectors),
    ) != (37, 15, STARS, STARS, 386, 6):
        raise ValueError("incorrect response family")
    if len(set(layer.key for layer in layers)) != len(layers):
        raise ValueError("duplicate layer")
    for layer in layers:
        if CONTROL & {hosts[j] for j in (*layer.forced, *layer.optional)}:
            raise ValueError("one of the controls can respond")
    if any(len(z) != STARS or sum(map(abs, z)) > 3 * GRID for z in vectors):
        raise ValueError("incomplete or unstable influence vector")
    if F(1, 10**12) + F(STARS * 517, 200 * GRID) + F(3, K) > F(ERR, DEN):
        raise ValueError("insufficient rounding allowance")
    summary, rows, upper = [], [], []
    for tag, cal in zip(NAMES, vectors[1:], strict=True):
        min_c = totals(
            hosts, members, (w * (411 if w >= 0 else 517) * (K // 100) * U for w in cal)
        )
        records = []
        for layer in layers:
            c = sum(min_c[j] for j in layer.choose(min_c)) - ERR
            records.append([tag + "_" + layer.key, int(tag != "positional"), value(c)])
        if tag == "q00":
            # The continuous-family minimum is attained with these host
            # weights. Use one fixed response level on all 32 eligible hosts.
            on = responders(fields["potential_0_4"], set(hosts))
            if len(on) != 32 or not set(PANEL) <= on or on & CONTROL:
                raise ValueError("the all-target layer is unavailable")
            end = sum(
                w * (517 if w >= 0 else 411) * (K // 100) * U
                for w, j in zip(cal, members, strict=True)
                if hosts[j] in on
            )
            if (
                not F("4.61591115")
                < F(end - ERR, DEN)
                < F(end + ERR, DEN)
                < F("4.61591116")
            ):
                raise ValueError("unverified saturation example")
        for mode in MODES:
            q, proof, (source, active, a, b) = certify(
                hosts, layers, members, vectors[0], cal, slopes, mode
            )
            for record, (signal, u) in zip(records, proof, strict=True):
                record.extend([value(q, R), value(signal), value(u, up=True)])
            key = tag + "_" + mode
            upper.append([key, value(q + 1, R), value(a, up=True), value(b)])
            summary.append(
                [key, value(q, R), value(q + 1, R), source, " ".join(active)]
            )
        rows.extend(records)
    return {
        "margins": packed(
            "id alternative c_min " + " ".join(f"{m}_q {m}_l {m}_c" for m in MODES),
            rows,
        ),
        "witnesses": packed("id q_hi l_hi c_lo", upper),
        "ratios": packed("model ratio_lo ratio_hi field_edge active_hosts", summary),
    }


def layer_data(r22, pp, root, x, v):
    names = population(r22)[0]
    hosts, dirs = directions(pp, root)
    if hosts != sorted(set(names)):
        raise ValueError("inconsistent host ordering")
    return tables(
        hosts,
        read_fields(pp),
        names,
        list(coefficients(x[:STARS, 41])),
        certified(x, v, dirs),
    )


def stage_layers(work, data, replay):
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        shutil.copyfile(HERE / "layers.plumb.in", work / "layers.plumb")
    if data["ratios"] != (HERE / "ratios.csv").read_text():
        raise ValueError("unreviewed optimal ratios or changing layer")
    for name in ("margins", "witnesses"):
        path = folder / (name + ".csv")
        if not replay:
            labels = [row.split(",")[0] for row in data[name].splitlines()[1:]]
            axis(folder, name, labels, "response." + name, "Dimensionless")
            path.write_text(data[name])
        if path.read_text() != data[name]:
            raise ValueError("wrong response bounds")


def run(binary, root, r22, pp, work, replay):
    x, v, keep = system(r22)
    if not replay:
        stage_operator(work / "fit", x, v, keep)
    verify_projection(verify_run(work / "fit", binary, root, "projection", replay))
    data = layer_data(r22, pp, root, x, v)
    stage_layers(work / "table", data, replay)
    found = verify_run(work / "table", binary, root, "layers", replay)
    if len(found) != 15:
        raise ValueError("missing native response obligations")
    print("Verified the 3,138-row fit, 20 ratio intervals and 7,720 layer minima.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("r22", type=Path)
    p.add_argument("pp", type=Path)
    p.add_argument("work", type=Path)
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
