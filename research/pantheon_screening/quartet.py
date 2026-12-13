"""The smallest set of hosts guaranteed to respond throughout the primary domain."""

import argparse
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import shutil

from colour import packed
from targets import (
    ANCHORS,
    BUDGETS,
    DEFAULT_SOURCE,
    HERE,
    LADDER,
    MAXIMUM,
    axis,
    execute,
    interval,
    outward,
    read_fields,
    receipt,
    reductions,
    responders,
    use_data,
    weight,
)

PANEL = frozenset(("N5643", "N7250", "N7541", "N7678"))
BREAK = F(59195, 57798)
FLOOR = F(".0427")
POSSIBLE = F(".048")
# Ten attainable sets with only one common four-element transversal.
EXAMPLES = (
    ("potential_1_4", "N3021 N3254 N7250"),
    ("curvature_1_4", "N1559 N7250 U9391"),
    ("acceleration_50_0", "N1015 N1448 N7541"),
    ("potential_50_0", "N1309 N3147 N7541"),
    ("acceleration_0_4", "N3583 N5643"),
    ("curvature_0_4", "N0691 N2608 N5643"),
    ("curvature_0_4", "N0691 N5468 N7678"),
    ("curvature_0_4", "N3583 N5468 N7678"),
    ("curvature_0_4", "N0691 N2608 N3583 N7678"),
    ("curvature_0_4", "N5468 N5643 N7678"),
)
WITNESS = {
    "M_B": "-19.3843203 mag",
    "b": "0.022566180909",
    "bc": "0.138646568147",
    "delay": "0.25 Gyr",
    "little_h": "0.690259611819",
    "shift": "0.048 mag",
}


def sufficient_cases(hosts, examples):
    avoid = [set(names.split()) for _, names in examples]
    if not all(s and s <= hosts for s in avoid):
        raise ValueError("unrecognized host")
    return [
        frozenset(p)
        for p in itertools.combinations(sorted(hosts), 4)
        if all(not m.isdisjoint(p) for m in avoid)
    ]


def certificate(fields, weights):
    hosts = set(weights)
    if sufficient_cases(hosts, EXAMPLES) != [PANEL]:
        raise ValueError("counterexamples leave another four-host choice")
    rows = []
    for field, names in (*EXAMPLES, ("curvature_1_4", "N1015 N3583")):
        selected = set(names.split())
        width = F("1.025") if len(rows) == len(EXAMPLES) else F(1)
        intervals = {h: interval(fields[field][h], width) for h in hosts | set(ANCHORS)}
        low = max(intervals[h][0] for h in selected)
        high = min(edge[1] for h, edge in intervals.items() if h not in selected)
        w = weight(weights, selected)
        if low >= high or w * MAXIMUM[0] <= POSSIBLE:
            raise ValueError("infeasible mask or insufficient weight")
        if width != 1 and not selected.isdisjoint(PANEL):
            raise ValueError("width example does not hide the quartet")
        # Precision 1e-5 dex, with half-width multiplier 41/40 in the last row.
        edges = [v * 4000000 for v in (low, high)]
        if any(v.denominator != 1 for v in edges):
            raise ValueError("inexact field grid")
        rows.append(["_".join([field, *sorted(selected)]), *edges, outward(w)[0]])
    return packed("id active_low_max screened_high_min weight_lo", rows)


def bounds(fields, cases):
    hosts = set(cases["positional"])
    rows = []
    for name, f in fields.items():
        total = responders(f, hosts)
        hidden = responders(f, hosts, PANEL)
        critical = responders(f, hosts, PANEL, BREAK)
        past = responders(f, hosts, PANEL, BREAK, True)
        if not hidden <= critical <= past or not hidden < total:
            raise ValueError("non-nested thresholds")
        if name == "curvature_1_4" and (
            critical != {"N3583"}
            or past != {"N3583", "N1015"}
            or interval(f["N1015"], BREAK)[0] != interval(f["N7250"], BREAK)[1]
        ):
            raise ValueError("changed first field crossing")
        for key, w in cases.items():
            u, h, k, p = [
                weight(w, members) for members in (total, hidden, critical, past)
            ]
            if not (
                MAXIMUM[1] * k < FLOOR
                and MAXIMUM[1] * h + F(".00327718") * (u - h) < FLOOR
            ):
                raise ValueError("threshold no longer sufficient")
            if (
                name == "curvature_1_4"
                and key == "positional"
                and p * MAXIMUM[0] <= POSSIBLE
            ):
                raise ValueError("crossing weight cannot supply the witness")
            rows.append(
                [
                    name + "_" + key,
                    outward(u)[1],
                    outward(h)[1],
                    outward(k)[1],
                    outward(p)[0],
                ]
            )
    return packed("id total_hi hidden_hi critical_hi beyond_lo", rows)


def tables(directory, root):
    cases, _, _ = reductions(directory, root)
    fields = read_fields(directory)
    return dict(
        limits=bounds(fields, cases), masks=certificate(fields, cases["positional"])
    )


def stage(work, data, replay=False):
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
    for name, content in data.items():
        labels = [r.split(",")[0] for r in content.splitlines()[1:]]
        path = folder / (name + ".csv")
        if not replay:
            axis(folder, name, labels, "quartet." + name, "Dimensionless")
            path.write_text(content)
        if path.read_text() != content:
            raise ValueError("changed host tables")
    for name in ("aggregate", "quartet"):
        path = work / (name + ".plumb")
        template = HERE / (name + ".plumb.in")
        if not replay:
            shutil.copyfile(template, path)
        if path.read_bytes() != template.read_bytes():
            raise ValueError("changed equations")


def check_point(item):
    scope = "std.cosmology.expansion"
    body = item["body"]
    summary = body["audit_summary"]
    if (
        item["envelope"]["target"] != "aggregate.plumb"
        or item["envelope"]["audit"]["scope"] != scope
        or summary["tested_domain"]["theory"] != "aggregate"
        or summary["tested_domain"]["fixed"] != WITNESS
        or summary["tested_domain"]["kind"] != "fixed_point"
        or summary["status"] != "accommodation"
        or summary["coverage"] != "complete"
        or summary["empirical"] != "agreement"
        or summary["study_admission"]["status"] != "within_limits"
    ):
        raise ValueError("wrong aggregate point")
    finding = body["findings"][scope + "::global_joint"]
    if "regime.cand.fixed_host_shifts" not in finding["assumptions"]["assumptions"]:
        raise ValueError("missing host transfer")
    upper = {
        k.removesuffix(".chi2.hi"): F(v)
        for k, v in finding["measures"].items()
        if k.endswith(".chi2.hi")
    }
    if set(upper) != set(BUDGETS) or any(
        not 0 <= upper[k] <= v for k, v in BUDGETS.items()
    ):
        raise ValueError("missing or failed block budget")
    if not F("8.43491") < upper[LADDER] < F("8.43492"):
        raise ValueError("wrong calibration shift")


def run(binary, root, directory, work, replay):
    use_data(root)
    data = tables(directory, root)
    if data["limits"] != (HERE / "quartet.csv").read_text():
        raise ValueError("unreviewed capacity table")
    stage(work, data, replay)
    reviewed = HERE / "quartet.lock"
    if not replay:
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes():
        raise ValueError("changed quartet lock")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(binary, work, "replay", "runs/quartet", "--target", "quartet.plumb")
        execute(binary, work, "replay", "runs/possible", "--target", "aggregate.plumb")
    else:
        execute(
            binary, work, "check", "--locked", "quartet.plumb", "--out", "runs/quartet"
        )
        execute(
            binary,
            work,
            "audit",
            "--locked",
            "aggregate.plumb",
            "--case",
            "possible",
            "--out",
            "runs/possible",
        )
    findings = receipt(work, "quartet")
    if len(findings) != 12:
        raise ValueError("missing quartet checks")
    check_point(json.loads((work / "runs/possible/receipt.json").read_bytes()))
    print("All", len(findings), "quartet checks and eight primary budgets passed")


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
