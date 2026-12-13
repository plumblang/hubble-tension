"""Which host must respond to supply a specified calibration shift?"""

import argparse
import csv
from fractions import Fraction as F
import io
import itertools
import json
from pathlib import Path
import shutil

import numpy as np

from assignment import partitions
from calibrators import HERE, inputs, fit, order
from projection import ANCHORS, FIELDS, PROXIES, RADII, source
from run import DEFAULT_SOURCE, execute, receipt, use_data
from stage import axis, outward
from study import BACKGROUND, BUDGETS, LADDER, PINS, tables

TARGET = "N7250"
PAIR_LIMIT = F(79746, 69725)
SINGLE_LIMIT = F(59195, 57833)
CONTROL = {"N4424", "N4639"}
LIMIT = F("0.1538965945"), F("0.1538965946")
MAXIMUM = F("0.6828507039"), F("0.6828507040")


def weights(names, w):
    by_host = {
        str(h): sum(t for k, t in zip(names, w, strict=True) if k == h)
        for h in sorted(set(names))
    }
    if len(by_host) != 37 or sum(by_host.values()) != 1 or min(by_host.values()) <= 0:
        raise ValueError("the bound needs 37 positive host weights summing to one")
    return by_host


def reductions(directory, root):
    y, v, names, _, controls, _, selected = inputs(directory)
    full = fit(y, v, selected["full"])
    table = tables(root, controls, full)
    paired = json.loads(
        "\n".join(
            source(
                root / "std/data/cchp_r24_paired.table.json",
                PINS["cchp_r24_paired.table.json"],
            )
        )
    )["rows"]
    pairs = [row["label"] for row in paired]
    original = weights(names, full.weight)
    if (
        pairs[-2:] != ["N5643", TARGET]
        or sorted(controls["common"]) != sorted(CONTROL)
        or len(set(pairs)) != 10
        or not set(pairs) <= original.keys()
    ):
        raise ValueError("wrong paired sample or control fields")
    cases = {"positional": original}
    y, v, names, indices, _, _, selected = inputs(directory, True)
    _, mixed = partitions(order.load(directory), indices, names)
    full = fit(y, v, selected["full"])
    for bits in itertools.product((0, 1), repeat=len(mixed)):
        assigned = np.arange(len(names))
        for bit, group in zip(bits, mixed, strict=True):
            if bit:
                assigned[group] = group[::-1]
        cases["q" + "".join(map(str, bits))] = weights(names[assigned], full.weight)
    if len(cases) != 5:
        raise ValueError("unexpected mixed-host ties")
    return cases, pairs, table


def read_fields(directory):
    values = {}
    for line in source(directory / "Table_I.txt", FIELDS)[21:]:
        host, *fields, radius = line.split()
        if (host, radius) in values or len(fields) != 9:
            raise ValueError("malformed field table")
        values[host, radius] = list(map(F, fields))
    return {
        name + "_" + radius.replace(".", "_"): {
            h: col[j * 3 : j * 3 + 3] for (h, r), col in values.items() if r == radius
        }
        for j, name in enumerate(PROXIES)
        for radius in RADII
    }


def interval(field, width):
    low, mid, high = field
    if not low <= mid <= high or width < 0:
        raise ValueError("invalid field interval")
    return mid - width * (mid - low), mid + width * (high - mid)


def responders(fields, hosts, screened=(), width=F(1), after=False):
    # At a threshold crossing, equality leaves the host screened. Just to
    # its right, it can enter only if the two interval edges move apart.
    required = set(ANCHORS) | set(screened)
    high = {a: interval(fields[a], width)[1] for a in required}

    def below(h):
        low = interval(fields[h], width)[0]
        return all(
            low < upper
            or (
                after
                and low == upper
                and fields[h][0] < fields[h][1] + fields[a][2] - fields[a][1]
            )
            for a, upper in high.items()
        )

    return {h for h in hosts if h not in required and below(h)}


def weight(w, hosts):
    return sum((w[h] for h in hosts), start=F(0))


def scenarios(cases, pairs, fields):
    hosts = set(cases["positional"])
    if len(fields) != 15:
        raise ValueError("missing field choice")
    single = {TARGET}
    rows, masks = [], {}
    for key, f in fields.items():
        total = responders(f, hosts)
        lower = responders(f, hosts, single)
        before = responders(f, hosts, single, SINGLE_LIMIT)
        after = responders(f, hosts, single, SINGLE_LIMIT, True)
        wide = responders(f, hosts, single, PAIR_LIMIT)
        hidden = responders(f, hosts, pairs, PAIR_LIMIT)
        beyond = responders(f, hosts, pairs, PAIR_LIMIT, True)
        if not (
            lower <= before <= after <= wide
            and hidden <= wide
            and hidden <= beyond
            and lower < total
            and TARGET in total
            and not (total & CONTROL)
            and wide.intersection(pairs) <= {"N5643"}
        ):
            raise ValueError("unexpected target, ordering or paired response")
        # For a sharp monotone bound the target itself can be placed at
        # its upper limit, strictly below every screened anchor.
        if not all(f[TARGET][2] < f[a][2] for a in ANCHORS):
            raise ValueError("target cannot attain the proposed field corner")
        masks[key] = (total, lower, before, after, wide, hidden, beyond)
        for tag, w in cases.items():
            weights_here = [weight(w, s) for s in masks[key]]
            rows.append((key + "_" + tag, *weights_here))
    return rows, masks


def summarize(rows, cases, fields, masks):
    upper = max(rows, key=lambda row: row[2])
    if upper[0] != "curvature_0_4_positional":
        raise ValueError("unexpected limiting field")
    for _, u, b, pre, _, wide, zero, _ in rows:
        if not (
            b <= pre
            and MAXIMUM[1] * pre < LIMIT[0]
            and MAXIMUM[1] * zero < LIMIT[0]
            and wide < F("0.273029")
            and u > b
            and MAXIMUM[0] * u > LIMIT[1]
            and b * MAXIMUM[1] + (u - b) * F("0.036844") < LIMIT[0]
        ):
            raise ValueError("unverified conditional bound")
    if not (
        MAXIMUM[0] * upper[4] > LIMIT[1]
        and MAXIMUM[0] * upper[7] > LIMIT[1]
        and upper[2] * MAXIMUM[0] + (upper[1] - upper[2]) * F("0.036845") > LIMIT[1]
    ):
        raise ValueError("unverified endpoint or counterexample")
    # Repeat the ranking for every possible target. No outcomes enter it.
    w = cases["positional"]

    def by_host(h):
        return max(weight(w, responders(f, w, {h})) for f in fields.values())

    forced = {h for h in w if by_host(h) * MAXIMUM[0] <= LIMIT[1]}
    if forced != {TARGET}:
        raise ValueError("unexpected mandatory host")
    print("sole required target", TARGET, "controls", sorted(CONTROL))
    print(
        "max weight with target screened",
        float(upper[2]),
        "limiting hosts",
        sorted(masks["curvature_0_4"][1]),
    )
    print("first transitions", SINGLE_LIMIT, PAIR_LIMIT)
    print("max achievable shift with target screened", float(upper[2] * MAXIMUM[1]))
    print(
        "minimum monotone shift",
        float((LIMIT[0] - upper[2] * MAXIMUM[1]) / (upper[1] - upper[2])),
    )
    print("max responding weight", float(max(r[1] for r in rows)))


def encode(rows):
    stream = io.StringIO()
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(
        [
            "id",
            "active_hi",
            "below_hi",
            "pre_hi",
            "post_lo",
            "wide_hi",
            "zero_hi",
            "beyond_lo",
        ]
    )
    for key, u, b, pre, post, wide, zero, beyond in rows:
        out.writerow(
            [
                key,
                outward(u)[1],
                outward(b)[1],
                outward(pre)[1],
                outward(post)[0],
                outward(wide)[1],
                outward(zero)[1],
                outward(beyond)[0],
            ]
        )
    return stream.getvalue()


def collect(directory, root):
    cases, pairs, table = reductions(directory, root)
    fields = read_fields(directory)
    rows, masks = scenarios(cases, pairs, fields)
    summarize(rows, cases, fields, masks)
    return rows, masks, fields, cases, pairs, table


def flags(fields, masks, pairs, hosts):
    rows = []
    for key, f in fields.items():
        total, below, pre, post, wide, hidden, beyond = masks[key]
        cap = min(f[a][2] for a in ANCHORS)
        for width in [F(1), F("1.144")]:
            if any(
                interval(f[h], width)[1] <= interval(f[TARGET], width)[1]
                for h in (set(ANCHORS) | set(pairs)) - {TARGET}
            ):
                raise ValueError("the target ceases to be the limiting upper field")
        if hidden != wide - set(pairs) or beyond != (
            responders(f, hosts, {TARGET}, PAIR_LIMIT, True) - set(pairs)
        ):
            raise ValueError("mismatch in paired screening")
        for host in sorted(hosts):
            low, mid, _ = f[host]
            _, center, high = f[TARGET]
            scaled = [v * 100000 for v in (low, mid, cap, center, high)]
            if any(z.denominator != 1 for z in scaled):
                raise ValueError("unexpected field precision")
            group = 2 if host == TARGET else int(host in set(pairs) - {"N5643"})
            rows.append(
                [
                    key + "_" + host,
                    *map(int, scaled),
                    group,
                    *(int(host in mask) for mask in (total, below, pre, post, wide)),
                ]
            )
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(
        [
            "id",
            "low",
            "center",
            "cap",
            "base",
            "high",
            "group",
            "active",
            "below",
            "pre",
            "post",
            "wide",
        ]
    )
    writer.writerows(rows)
    return stream.getvalue()


def stage(work, data):
    rows, masks, fields, cases, pairs, _ = data
    work.mkdir(parents=True)
    folder = work / "data"
    folder.mkdir()
    for name, content, role in [
        (
            "orders",
            flags(fields, masks, pairs, set(cases["positional"])),
            "screen.order",
        ),
        ("bounds", encode(rows), "screen.limit"),
    ]:
        ids = [s.split(",")[0] for s in content.splitlines()[1:]]
        axis(folder, name, ids, role, "Dimensionless")
        (folder / f"{name}.csv").write_text(content)
    for name in ("target", "examples"):
        shutil.copyfile(HERE / f"{name}.plumb.in", work / f"{name}.plumb")


EXAMPLES = {
    # field, scaled half-width, all pairs screened, active weight, force fraction
    "weak": (
        "acceleration_50_0",
        "1",
        True,
        "0.15781930357333576",
        "0.09491082847878762",
    ),
    "first": (
        "curvature_0_4",
        "1.024",
        False,
        "0.22653247121888256",
        "0.14917814325088674",
    ),
    "wide": (
        "curvature_0_4",
        "1.144",
        True,
        "0.23626235052681355",
        "0.14261640133258036",
    ),
}


def predictions(data):
    _, masks, fields, cases, pairs, table = data
    mean, var, _, d, cov = table
    np.testing.assert_allclose(
        [d[-2], cov[-2, -2]], [-0.091, 0.009772], rtol=0, atol=4e-15
    )
    out = {}
    w = cases["positional"]
    for tag, (key, width, all_off, total, x) in EXAMPLES.items():
        off = set(pairs) if all_off else {TARGET}
        f = fields[key]
        active = responders(f, w, off, F(width))
        if (active & set(pairs)) != (set() if all_off else {"N5643"}):
            raise ValueError("unexpected responding pairs")
        expected = masks[key][{"weak": 1, "first": 3, "wide": 6}[tag]]
        if active != expected or abs(weight(w, active) - F(total)) > F("5e-17"):
            raise ValueError("field example does not produce the stated weight")
        a = 11.25 * np.log10(1 + float(x))
        tip = 2.5 * np.log10((1 - 0.04663 * (1 + float(x)) ** 8.389) / (1 - 0.04663))
        effective = float(total) * a
        target = 0.0699156792065511 if tag == "weak" else 11.25 * np.log10(1.032)
        if abs(effective - target) > 1e-14 or not 0 < float(x) < 0.15:
            raise ValueError("wrong matched shift")
        residual = d - np.asarray([h in active for h in pairs]) * (tip - a)
        out[tag] = (
            (-19.408 + effective - mean) ** 2 / var,
            float(residual @ np.linalg.solve(cov, residual)),
        )
        print(tag, "hosts", sorted(active), "calibrator and paired scores", out[tag])
    return out


def verify_audit(item, tag, primary, scores):
    body = item["body"]
    summary = body["audit_summary"]
    domain = summary["tested_domain"]
    scope = "std.cosmology.expansion" if primary else "std.cosmology.same_host"
    fixed = {"x": EXAMPLES[tag][-1]}
    if primary:
        fixed.update(BACKGROUND)
    failed = not primary and tag == "first"
    status = (
        "accommodation" if primary else ("contradicted" if failed else "unaffected")
    )
    if (
        item["envelope"]["target"] != "examples.plumb"
        or item["envelope"]["audit"]["scope"] != scope
        or domain["theory"] != tag + "_step"
        or domain["fixed"] != fixed
        or domain["kind"] != ("fixed_point" if primary else "fixed_slice")
        or summary["status"] != status
        or summary["coverage"] != "complete"
        or summary["empirical"] != ("conflict" if failed else "agreement")
        or summary["study_admission"]["status"] != "within_limits"
    ):
        raise ValueError(f"unverified {tag} in {scope}")
    key = "global_joint" if primary else "paired_hosts"
    finding = body["findings"][scope + "::" + key]
    conditions = {v for v in finding["assumptions"]["assumptions"] if ".cand." in v}
    if conditions != {f"ontology.cand.{tag}_fields", "regime.cand.fixed_indicator"}:
        raise ValueError("missing observational assumptions")
    measures = finding["measures"]
    if primary:
        upper = {
            k.removesuffix(".chi2.hi"): F(v)
            for k, v in measures.items()
            if k.endswith(".chi2.hi")
        }
        if set(upper) != set(BUDGETS) or any(
            not 0 <= upper[k] <= v for k, v in BUDGETS.items()
        ):
            raise ValueError("changed or failed primary budget")
        np.testing.assert_allclose(
            float(upper[LADDER]), scores[tag][0], atol=1e-10, rtol=0
        )
    else:
        lo, hi = [F(measures["chi2_min"][s]) for s in ("lo", "hi")]
        if not (0 <= lo <= hi and (lo > 18 if failed else hi <= 18)):
            raise ValueError("unexpected paired budget")
        np.testing.assert_allclose(
            [float(lo), float(hi)], scores[tag][1], atol=1e-10, rtol=0
        )


def run(binary, root, directory, work, replay):
    use_data(root)
    data = collect(directory, root)
    if encode(data[0]) != (HERE / "target_bounds.csv").read_text():
        raise ValueError("the reviewed assignment bounds changed")
    scores = predictions(data)
    reviewed = HERE / "targets.lock"
    if not replay:
        stage(work, data)
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("unreviewed target lock")
    rows, masks, fields, cases, pairs, _ = data
    for name, value in [
        ("bounds", encode(rows)),
        ("orders", flags(fields, masks, pairs, set(cases["positional"]))),
    ]:
        if (work / f"data/{name}.csv").read_text() != value:
            raise ValueError("staged data changed")
    for name in ("target", "examples"):
        if (work / f"{name}.plumb").read_bytes() != (
            HERE / f"{name}.plumb.in"
        ).read_bytes():
            raise ValueError("module differs from reviewed source")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/target", "--target", "target.plumb")
    else:
        execute(
            binary, work, "check", "--locked", "target.plumb", "--out", "runs/target"
        )
    if len(receipt(work, "target")) != 17:
        raise ValueError("expected all 17 target obligations")
    print("17 host expectations passed")
    for tag in EXAMPLES:
        for scope in ("primary", "paired"):
            label = f"{tag}_{scope}"
            path = f"runs/{label}"
            if replay:
                execute(binary, work, "replay", path, "--target", "examples.plumb")
            else:
                execute(
                    binary,
                    work,
                    "audit",
                    "--locked",
                    "examples.plumb",
                    "--case",
                    label,
                    "--out",
                    path,
                )
            item = json.loads((work / path / "receipt.json").read_bytes())
            verify_audit(item, tag, scope == "primary", scores)
    print("Six separate audits checked")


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
