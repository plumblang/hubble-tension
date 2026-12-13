"""Calibrated linear contrasts on the ten paired hosts, before using their outcomes."""

import argparse
import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import io
from itertools import combinations, product
from pathlib import Path
import shutil

from targets import (
    ANCHORS,
    CONTROL,
    DEFAULT_SOURCE,
    HERE,
    LIMIT,
    MAXIMUM,
    TARGET,
    axis,
    collect,
    encode,
    execute,
    outward,
    receipt,
    responders,
    source,
    use_data,
    weight,
)
from power_bounds import normal

PAIRS = "c1c106c7d5988dde365fbc0f81b2c61f009e686a6cf0673f959661e22b4faf57"
TIPS = "928841f293b9147671157c36ce258e82154ee8c519c18b91515fb672d13d7380"
TRIO = ("N2442", "N4038", "N5643")
# Fixed certificates. All operators act in the order of the paired study.
COEF = (
    467567209,
    -1067254172,
    4177833574,
    -781034906,
    2891463808,
    -5447921506,
    -10467567209,
    -7166613430,
    7393526632,
    10000000000,
)
MIX = {
    "0000000001": 266396938,
    "0100000001": 60049310,
    "0101000001": 21257534,
    "1010101011": 542037515,
    "1101000001": 110258703,
}
AVERAGE = (-79466602, 98390989, 81943654)
SINGLE = (685706707, -478951842, -4465626)


def fixed(z, places):
    coeff = F(z) * 10**places
    if coeff.denominator != 1:
        raise ValueError("inexact decimal")
    lead, trail = divmod(abs(int(coeff)), 10**places)
    return ("-" if z < 0 else "") + f"{lead}.{trail:0{places}}"


def packed(labels, rows):
    stream = io.StringIO()
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(labels.split())
    out.writerows(rows)
    return stream.getvalue()


def hosts(names):
    directory = HERE.parent / "stellar_reductions"
    data = list(csv.DictReader(source(directory / "pairs.csv", PAIRS)))
    tips = list(csv.DictReader(source(directory / "tip_fields.csv", TIPS)))[:10]
    records = {}
    for h, row, edge, c in zip(names, data, tips, COEF, strict=True):
        if row["host"] != h or edge["field"] != h:
            raise ValueError("inconsistent observation order")
        if edge["LW"] not in ("F356W", "F444W"):
            raise ValueError("unrecognized filter")
        records[h] = {
            "c": F(c, 10**10),
            "k": F(edge["colour"]),
            "q": int(edge["LW"] == "F444W"),
            "z": F(row["C"]) - F(edge["m115"]),
            "d": F(row["d"]),
            "v": F(row["a"]) ** 2 + F(row["b"]) ** 2,
        }
    if {h for h, r in records.items() if r["q"]} != {"M101", "N4536", TARGET}:
        raise ValueError("wrong filter assignment")
    return records


def verify_order(fields):
    possible = []
    for key, f in fields.items():
        anchor = min(f[h][2] for h in ANCHORS)
        if any(f[h][0] < anchor for h in CONTROL):
            raise ValueError("missing screened control")
        if f["N4536"][0] < anchor:
            possible.append(key)
            if any(f[h][2] > f["N4536"][0] for h in TRIO):
                raise ValueError(
                    "the response at NGC 4536 need not imply the three others"
                )
    if possible != ["potential_0_4"]:
        raise ValueError("unexpected NGC 4536 rules")


def possible_masks(fields, cases, names):
    # For any mandatory set of nonresponders, all remaining eligible
    # galaxies can be put below the same threshold simultaneously.
    result = {}
    optional = [h for h in names if h not in CONTROL | {TARGET}]
    for bits in product((0, 1), repeat=len(optional)):
        on = {TARGET} | {h for h, b in zip(optional, bits, strict=True) if b}
        off = set(names) - on
        candidates = []
        for field, f in fields.items():
            active = responders(f, cases["positional"], off)
            if on <= active:
                for tag, w in cases.items():
                    candidates.append((weight(w, active), field, tag))
        if candidates:
            mask = "".join(str(int(h in on)) for h in names)
            entry = max(candidates)
            if entry[0] * MAXIMUM[0] <= LIMIT[1]:
                raise ValueError(
                    "pattern fails the ceiling, or lies too close to round"
                )
            result[mask] = entry
    if len(result) != 45 or not (MIX.keys() | {"1000000001"}) <= result.keys():
        raise ValueError("unexpected support")
    return result


def enclose(w):
    # Generate trial brackets only. The locked Plumb program checks both
    # endpoints against the original logarithms, powers and weight bounds.
    with localcontext() as ctx:
        ctx.prec = 55
        x = D("1.032") ** (D(w.denominator) / w.numerator) - 1
        a = D("11.25") * (1 + x).log10()
        t = D("2.5") * ((1 - D(".04663") * (1 + x) ** D("8.389")) / D(".95337")).log10()
        xm = F(round(x, 12))
        tm = F(round(a - t, 10))
    return xm - F(2, 10**12), xm + F(2, 10**12), tm - F(1, 10**10), tm + F(1, 10**10)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def contrast(records, coefficients):
    c = [coefficients.get(h, 0) for h in records]
    v = [r["v"] for r in records.values()]
    if sum(c) or any(dot(c, [r[col] for r in records.values()]) for col in ("k", "q")):
        raise ValueError("contrast retains a calibration term")
    var = dot(v, [u * u for u in c])
    if var <= 0:
        raise ValueError("nonpositive variance")
    z, d = [dot(c, [r[col] for r in records.values()]) for col in ("z", "d")]
    return c, z, d, var


def simple(records, patterns):
    k = {h: r["k"] for h, r in records.items()}
    effects = {mask: enclose(info[0])[2] for mask, info in patterns.items()}
    floors = {}
    for j, control in product(TRIO, sorted(CONTROL)):
        p, q = k["N4536"] - k[TARGET], k[j] - k[control]
        if not p - F(".001") > q + F(".001") or q <= F(".001"):
            raise ValueError("check colour rounding and weight sign")
        c, z, d, var = contrast(
            records, {TARGET: 1, "N4536": -1, j: p / q, control: -p / q}
        )
        if min(dot(c, map(int, m)) for m in patterns) != 1:
            raise ValueError("simple contrast loses the signal")
        # A half-digit on either colour gives a full digit on a difference.
        # The control never responds, so only the lower ratio matters.
        lo = (p - F(".001")) / (q + F(".001"))
        cl = {TARGET: 1, "N4536": -1, j: lo, control: -lo}
        index = list(records).index(control)
        if any(m[index] != "0" for m in patterns):
            raise ValueError("control may respond")
        floors[j, control] = tuple(
            min(dot(weights, map(int, m)) * s for m, s in effects.items())
            for weights in (c, [cl.get(h, 0) for h in records])
        )
        nominal, rounded = floors[j, control]
        if nominal <= F(".202132") or rounded <= F(".199123"):
            raise ValueError("unverified calibrated step")
        print(
            j,
            control,
            "lambda, raw, corrected, working SD, nominal and colour-box minima",
            *(
                f"{x:.6f}"
                for x in map(float, (p / q, z, d, float(var) ** 0.5, nominal, rounded))
            ),
        )
    return floors


def component(row, beta):
    return dot([1, row["k"], row["q"]], beta) / 10**9


def minimal(records, patterns):
    # A positive response on the singleton requires c_7250 > 0.
    # The only two-filter four-host candidate has NGC 4536 as the
    # other F444W host. Enumerate all remaining F356W pairs exactly.
    k = {h: r["k"] for h, r in records.items()}
    if not {"0000000001", "1000000001"} <= patterns.keys():
        raise ValueError("the two separating examples are missing")
    if not k[TARGET] < k["M101"] < k["N4536"]:
        raise ValueError("wrong long-wavelength colour order")
    pairs = [h for h, r in records.items() if not r["q"]]
    answer = {}
    for pair in combinations(pairs, 2):
        j, control = sorted(pair, key=k.get, reverse=True)
        ratio = (k["N4536"] - k[TARGET]) / (k[j] - k[control])
        c, _, _, _ = contrast(
            records, {TARGET: 1, "N4536": -1, j: ratio, control: -ratio}
        )
        worst = min(dot(c, map(int, m)) for m in patterns)
        if worst > 0:
            answer[j, control] = worst
    if set(answer) != set(product(TRIO, CONTROL | {"N3972"})) or {
        pair for pair, factor in answer.items() if factor >= 1
    } != set(product(TRIO, CONTROL)):
        raise ValueError("unexpected minimal support")
    return answer


def observed(records, bounds, mix, beta, solo):
    if min(mix.values()) < 0 or sum(mix.values()) != 10**9:
        raise ValueError("not a convex combination")
    if set(mix) - bounds.keys():
        raise ValueError("missing mixture pattern")
    lines = []
    upper, single = F(0), F(0)
    for i, (h, r) in enumerate(records.items()):
        avg = [
            sum(F(mix[m], 10**9) * int(m[i]) * bounds[m][j] for m in mix)
            for j in (2, 3)
        ]
        one = [int(h == TARGET) * bounds["0000000001"][j] for j in (2, 3)]
        upper += max((v - component(r, beta)) ** 2 for v in avg) / r["v"]
        single += max((v - component(r, solo)) ** 2 for v in one) / r["v"]
        lines.append(
            [
                h,
                fixed(r["c"], 10),
                fixed(r["k"], 3),
                r["q"],
                fixed(r["z"], 3),
                fixed(r["d"], 3),
                fixed(r["v"], 6),
                *[fixed(v, 19) for v in avg],
                *[fixed(v, 10) for v in one],
            ]
        )
    if upper >= F("1.2744061") ** 2 or single >= F("1.667956") ** 2:
        raise ValueError("unverified upper bound")
    return packed("id c k q z d v avg_lo avg_hi one_lo one_hi", lines)


def certificate(records, patterns):
    c, z, d, var = contrast(records, {h: r["c"] for h, r in records.items()})
    angles, bounds = [], {}
    for mask, (w, field, tag) in sorted(patterns.items()):
        f = dot(c, map(int, mask))
        x0, x1, t0, t1 = bounds[mask] = enclose(w)
        if f <= 0 or (t0 * f) ** 2 <= F("1.2744059") ** 2 * var:
            raise ValueError("unverified lower bound")
        angles.append(
            [
                f"m{mask}_{field}_{tag}",
                *outward(w),
                fixed(x0, 12),
                fixed(x1, 12),
                fixed(t0, 10),
                fixed(t1, 10),
                fixed(f, 10),
                MIX.get(mask, 0),
            ]
        )
    stars = observed(records, bounds, MIX, AVERAGE, SINGLE)
    print("working score, corrected, SD", float(z), float(d), float(var) ** 0.5)
    print("L1", float(sum(map(abs, c))), "variance", fixed(var, 26))
    return stars, packed("id w_lo w_hi x_lo x_hi t_lo t_hi response mix", angles)


def verify_power():
    # Bound size and one-sided Gaussian power by integration of rational
    # Taylor polynomials. normal() encloses the CDF at nonnegative arguments.
    z0, z1 = F("2.575829"), F("2.575830")
    lo, hi = F("1.2744059"), F("1.2744061")
    low = 1 - normal(z1 - lo)[1]
    high = 1 - normal(z0 - hi)[0]
    ceiling = 1 - normal(z0 - F("1.667956"))[0]
    if not (
        normal(z0)[1] < F(".995") < normal(z1)[0]
        and F(".096556") < low < high < F(".096558")
        and ceiling < F(".181974")
    ):
        raise ValueError("unverified power bound")
    print(
        "linear power lower and upper, general upper", *map(float, (low, high, ceiling))
    )


def prepare(directory, root):
    rows, _, fields, cases, names, _ = collect(directory, root)
    if encode(rows) != (HERE / "target_bounds.csv").read_text():
        raise ValueError("recheck the target before using its implications")
    verify_order(fields)
    patterns = possible_masks(fields, cases, names)
    records = hosts(names)
    simple(records, patterns)
    choices = minimal(records, patterns)
    print(
        "minimum four hosts, signed and full-step counts",
        len(choices),
        sum(value >= 1 for value in choices.values()),
    )
    verify_power()
    return certificate(records, patterns)


def stage(work, data, replay=False):
    if not replay:
        (work / "data").mkdir(parents=True)
    for name, value, role in zip(
        ("hosts", "masks"), data, ("colour.host", "colour.mask"), strict=True
    ):
        labels = [line.split(",", 1)[0] for line in value.splitlines()[1:]]
        path = work / "data" / f"{name}.csv"
        if not replay:
            axis(work / "data", name, labels, role, "Dimensionless")
            path.write_text(value)
        if path.read_text() != value:
            raise ValueError(f"{name} differs from regenerated table")
    src = HERE / "colour.plumb.in"
    if not replay:
        shutil.copyfile(src, work / "colour.plumb")
    if (work / "colour.plumb").read_bytes() != src.read_bytes():
        raise ValueError("the module differs from the reviewed source")


def run(binary, root, directory, work, replay):
    use_data(root)
    data = prepare(directory, root)
    if data[1] != (HERE / "colour_patterns.csv").read_text():
        raise ValueError("mask enumeration changed")
    stage(work, data, replay)
    reviewed = HERE / "colour.lock"
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed contrast lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/colour", "--target", "colour.plumb")
    else:
        execute(
            binary, work, "check", "--locked", "colour.plumb", "--out", "runs/colour"
        )
    findings = receipt(work, "colour")
    if len(findings) != 12:
        raise ValueError("missing contrast obligations")
    print("All", len(findings), "contrast checks passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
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
