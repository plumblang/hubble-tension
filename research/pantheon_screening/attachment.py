"""Recompute the aggregate shift for each family of Pantheon+ row assignments."""

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import json
from math import factorial, prod
import os
from pathlib import Path
import shutil
from string import Template

import numpy as np

from assignment import extrema, partitions, restrict
from calibrators import fit, inputs, order
from colour import packed
from geometric import PANEL, ROUNDED, layer_support
from quartet import PANEL as FOUR, WITNESS
from targets import (
    BUDGETS,
    CONTROL,
    DEFAULT_SOURCE,
    HERE,
    LADDER,
    MAXIMUM,
    axis,
    execute,
    outward,
    read_fields,
    reductions,
    responders,
    use_data,
    weight,
    weights,
)

IMPACT = HERE.parent / "pantheon_impact/results"
MAPPED_STD = "fa7d05a13d92b073669dc2a73a08788e5b7c5573ee8d43a9313e60d9409f46c6"
VARIANCE = "8.8519525365e-04"
# Each arm uses the minimum attainable mean, rounded to the source file precision.
POINTS = {"mapped": "0.04222", "survey": "0.0251", "continuous": "0.0146"}
LIMITS = {"mapped": "0.04187", "survey": "0.02473", "continuous": "0.01424"}
MAGNITUDE = "-19.3848"
FIXED = {**WITNESS, "M_B": "-19.38513 mag"}


@dataclass
class Assignment:
    name: str
    count: int
    minimum: F
    maximum: F
    slots: np.ndarray
    host_weights: dict
    calibration: np.ndarray
    covariance: np.ndarray
    hosts: np.ndarray

    @property
    def mean(self):
        return f"{float(self.minimum):.10f}"

    @property
    def shift(self):
        return F(POINTS[self.name])

    def residual(self, members):
        a = float(self.shift / weight(self.host_weights, members))
        ec = self.calibration - a * np.isin(self.hosts, list(members))
        ec -= float(FIXED["M_B"].split()[0])
        return float(ec @ np.linalg.solve(self.covariance, ec))


def attained(tag, groups, releases, idx, names, v, full):
    values = [
        F(releases.rows[i]["m_b_corr"]) - F(releases.rows[i]["CEPH_DIST"]) for i in idx
    ]
    n = len(idx)
    if sorted(i for g in groups for i in g) != list(range(n)):
        raise ValueError("the allowed subgroups do not partition the calibrators")
    low, high, _ = extrema(full.weight, values, groups, np.arange(n))
    _, dual, perm = extrema([-w for w in full.weight], values, groups, np.arange(n))
    if low != -dual:
        raise ValueError("opposite rearrangement did not attain the lower bound")
    # perm[j] identifies the observation in slot j. Invert it for table -> covariance.
    slots = np.array(order.candidate())[idx]
    rows = slots[np.argsort(perm)]
    if not np.array_equal(rows[perm], slots):
        raise ValueError("invalid permutation direction")
    w = weights(names[perm], full.weight)
    y = np.array(values, float)[perm]
    if abs(y @ np.array(full.weight, float) - float(low)) > 1e-12:
        raise ValueError("permuted observations do not attain the specified mean")
    return Assignment(
        tag,
        prod(factorial(len(g)) for g in groups),
        low,
        high,
        rows,
        w,
        y,
        v,
        names[perm],
    )


def assignments(raw, domains):
    y, v, names, idx, _, _, selection = inputs(raw, True)
    full = fit(y, v, selection["full"])
    if abs(full.variance - F(VARIANCE)) >= F("5e-15"):
        raise ValueError("wrong calibrator variance")
    release = order.load(raw)
    same, mixed = partitions(release, idx, names)
    a, b = restrict(domains, idx, names, same + mixed)
    groups = {
        "mapped": [[i] for i in range(len(idx))],
        "survey": a + b,
        "continuous": same + mixed,
    }
    result = {
        k: attained(k, g, release, idx, names, v, full) for k, g in groups.items()
    }
    if [r.count for r in result.values()] != [1, 73383542784, 507227047723008]:
        raise ValueError("unexpected number of admissible assignments")
    if result["mapped"].mean != "-19.2536665606":
        raise ValueError("wrong forward assignment")
    return idx, result


def examples(arm, fields):
    w = arm.host_weights
    targets = set(PANEL)
    maximal = responders(fields["potential_0_4"], w)
    hidden = responders(fields["curvature_0_4"], w, FOUR)
    if (
        len(maximal) != 32
        or not targets <= maximal
        or maximal & CONTROL
        or hidden != {"N0691", "N2608", "N3583"}
        or hidden & FOUR
    ):
        raise ValueError("unexpected response support")
    if max(weight(w, responders(f, w, FOUR)) for f in fields.values()) != weight(
        w, hidden
    ):
        raise ValueError("an unexamined field could hide a larger response")
    if arm.shift >= weight(w, maximal) * MAXIMUM[0]:
        raise ValueError("the imposed correction exceeds the stellar ceiling")
    if arm.name == "mapped":
        if weight(w, hidden) * MAXIMUM[1] >= F(LIMITS[arm.name]):
            raise ValueError("the bound does not force any quartet response")
    elif arm.shift >= weight(w, hidden) * MAXIMUM[0]:
        raise ValueError("the hidden signal exceeds the stellar ceiling")
    return maximal, hidden


def verify_floor(arm):
    # The calibration cut is one-sided on the entire excluded rectangle.
    for value in (arm.minimum, F(arm.mean)):
        delta = value - F(MAGNITUDE) - F(LIMITS[arm.name])
        if delta <= 0 or delta**2 <= 9 * F(VARIANCE):
            raise ValueError("insufficient scalar separation")
    delta = F(arm.mean) - F(FIXED["M_B"].split()[0]) - arm.shift
    if delta**2 >= 9 * F(VARIANCE):
        raise ValueError("the fixed example violates the calibrator cut")


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def write_json(path, table):
    path.write_text(json.dumps(table, indent=2) + "\n")


def write_mean(data, value):
    path = data / "pantheon_calibrator_mean.json"
    mean = json.loads(path.read_text())
    mean["rows"][0]["values"]["value"] = value
    write_json(path, mean)


def base_library(binary, root, work):
    # Rebuild the public sensitivity reduction from its 20 stored bins. The
    # resulting std lock must match the one used for all 82 mapped audits.
    use_data(root)
    std = work / "std"
    shutil.copytree(root / "std", std)
    write_mapped_data(std)
    execute(binary, work, "lock", "std")
    if digest(std / "lock.json") != MAPPED_STD:
        raise ValueError("mapped shape, calibration or cross block changed")
    return std


def write_mapped_data(std):
    data = std / "data"
    with (IMPACT / "bins.csv").open() as stream:
        bins = [r for r in csv.DictReader(stream) if r["arm"] == "mapped"]
    axes = data / "pantheon_disjoint_axes.json"
    table = data / "pantheon_disjoint_means.json"
    coordinates = json.loads(axes.read_text())
    means = json.loads(table.read_text())
    for b, a, row in zip(bins, coordinates["items"], means["rows"], strict=True):
        if b["label"] != a["id"] or b["label"] != row["label"]:
            raise ValueError("mismatched bin label")
        a["coordinate"] = "z=" + b["z"]
        row["values"] = {"value": b["mag"], "hoyt_value": b["hoyt_mag"]}
    write_json(axes, coordinates)
    means["axis_manifest_sha256"] = digest(axes)
    write_json(table, means)
    shutil.copyfile(IMPACT / "mapped_shape_cov.csv", data / "pantheon_disjoint_cov.csv")
    write_mean(data, "-19.2536665606")
    (data / "pantheon_calibrator_cov.csv").write_text(VARIANCE + "\n")
    (data / "pantheon_calibrator_shape_cross.csv").write_text(
        ",".join(b["cross_mag2"] for b in bins) + "\n"
    )


# Bound calibrated weight / target share under all possible non-positional
# host assignments, including mixed-host ties. The nine coefficients stay fixed.
RATIO = F(".88353887")
LABELS = {
    "mapped": "the forward tie permutation reconstructed from the builder",
    "survey": "the minimum over ties respecting the CSP and ZSHIFT restrictions",
    "continuous": "the minimum over equal-redshift ties with continuous plotting errors",
}


def layers(fields, cases):
    family = layer_support(
        fields, {k: v for k, v in cases.items() if k != "positional"}
    )
    if len(family) != 352:
        raise ValueError("unrecognized monotone support")
    rows = []
    fractions = {}
    for p in family.values():
        share = F(
            sum(v for v, bit in zip(ROUNDED, p.bits, strict=True) if bit), sum(ROUNDED)
        )
        high = outward(p.mass)[1]
        if F(high) >= RATIO * share:
            raise ValueError("an outward layer exceeds the signed bound")
        rows.append(["m" + p.label + "_" + p.field + "_" + p.order, *p.bits, high])
        fractions[p.label] = p.mass / share
    peak = family[max(fractions, key=fractions.get)]
    if not F(".88353886") < fractions[peak.label] < RATIO:
        raise ValueError("wrong limiting response")
    return packed("id a b c d e f g h i weight_hi", rows), peak


def precision(tag):
    signal = F(LIMITS[tag]) / RATIO
    independent = F(sum(v * v for v in ROUNDED), sum(ROUNDED) ** 2) + F(1, 2)
    gap = signal - F(".012")
    limits = []
    for variance in (independent, 4):
        scaled = (gap / F("3.85738088")) ** 2 / variance
        steps = int(float(scaled) ** 0.5 * 10**8)
        if gap <= 0 or not F(steps, 10**8) ** 2 < scaled <= F(steps + 1, 10**8) ** 2:
            raise ValueError("invalid lower endpoint for precision")
        limits.append(f"{steps / 1e8:.8f}")
    return signal, *limits


def summarize(arm, fields, peak):
    verify_floor(arm)
    maximal, hidden = examples(arm, fields)
    if not (
        weight(arm.host_weights, peak.members) == peak.mass
        and arm.shift < peak.mass * MAXIMUM[0]
    ):
        raise ValueError("limiting layer is not attainable at this assignment")
    share = F(
        sum(v for v, bit in zip(ROUNDED, peak.bits, strict=True) if bit), sum(ROUNDED)
    )
    step = arm.shift / peak.mass
    signal, diag, arb = precision(arm.name)
    if step * share <= signal:
        raise ValueError("counterexample to signed lower bound")
    three = arm.name != "mapped"
    return [
        arm.name,
        arm.count,
        arm.mean,
        f"{float(arm.maximum):.10f}",
        LIMITS[arm.name],
        POINTS[arm.name],
        f"{float(signal):.10f}",
        f"{float(step * share):.10f}",
        diag,
        arb,
        f"{float(arm.shift / weight(arm.host_weights, maximal)):.10f}",
        f"{float(arm.shift / weight(arm.host_weights, hidden)):.10f}" if three else "",
        f"{arm.residual(peak.members):.6f}",
        f"{arm.residual(hidden):.6f}" if three else "",
    ]


def inputs_for_study(raw, domains, root):
    idx, arms = assignments(raw, domains)
    fields = read_fields(raw)
    cases, _, _ = reductions(raw, root)
    for arm in arms.values():
        if arm.host_weights != cases["q00"]:
            raise ValueError("a mixed-host swap changed the minimum")
    table, peak = layers(fields, cases)
    if peak.label != "010101011" or peak.field != "curvature_5_1":
        raise ValueError("unexpected limiting layer")
    for h in peak.members:
        if h in CONTROL:
            raise ValueError("a geometric control responds")
    summary = packed(
        "arm count min_mag max_mag necessary_gt example_shift floor_mag example_signal sigma_independent sigma_arbitrary step_32 step_3 residual_peak residual_3",
        [summarize(a, fields, peak) for a in arms.values()],
    )
    slots = packed(
        "table_index mapped survey continuous",
        zip(idx, *(a.slots for a in arms.values()), strict=True),
    )
    return arms, table, summary, slots


def stage(binary, base, work, arm, content, replay):
    scope = work / arm.name
    std = scope / "std"
    study = scope / "study"
    data = study / "data"
    _, diag, arb = precision(arm.name)
    params = dict(
        arm=LABELS[arm.name],
        magnitude=MAGNITUDE,
        limit=LIMITS[arm.name],
        point=POINTS[arm.name],
        diag=diag,
        all=arb,
    )
    files = {data / "layers.csv": content}
    for name in "attachment", "attachment_point":
        files[study / (name + ".plumb")] = Template(
            (HERE / (name + ".plumb.in")).read_text()
        ).substitute(params)
    if arm.name == "mapped":
        files[study / "bound.plumb"] = (HERE / "attachment_bound.plumb.in").read_text()
    if not replay:
        data.mkdir(parents=True)
        shutil.copytree(base, std)
        write_mean(std / "data", arm.mean)
        execute(binary, scope, "lock", "std")
        for path, text in files.items():
            path.write_text(text)
        axis(
            data,
            "layers",
            [r.split(",")[0] for r in content.splitlines()[1:]],
            "design.layers",
            "Dimensionless",
        )
        execute(binary, study, "lock", ".", "--std", std)
    if any(path.read_text() != text for path, text in files.items()):
        raise ValueError("the reviewed proposal or layer data changed")
    old, new = (json.loads((d / "lock.json").read_text()) for d in (base, std))
    key = "data/pantheon_calibrator_mean.json"
    old["artifacts"][key] = new["artifacts"][key]
    if (
        old != new
        or json.loads((std / key).read_text())["rows"][0]["values"]["value"] != arm.mean
    ):
        raise ValueError("unrelated inputs changed or the wrong mean was staged")
    execute(binary, scope, "lock", "--check", "std")
    execute(binary, study, "lock", "--check", ".", "--std", std)
    return study, std


def check_point(item, tag):
    summary = item["body"]["audit_summary"]
    domain = summary["tested_domain"]
    if (
        item["envelope"]["target"] != "attachment_point.plumb"
        or item["envelope"]["audit"]["scope"] != "std.cosmology.expansion"
        or domain["theory"] != "aggregate"
        or domain["kind"] != "fixed_point"
        or domain["fixed"] != {**FIXED, "shift": POINTS[tag] + " mag"}
        or summary["coverage"] != "complete"
        or summary["empirical"] != "agreement"
        or summary["study_admission"]["status"] != "within_limits"
    ):
        raise ValueError("expected complete empirical agreement at the specified point")
    finding = item["body"]["findings"]["std.cosmology.expansion::global_joint"]
    if "regime.cand.attachment" not in finding["assumptions"]["assumptions"]:
        raise ValueError("missing conditional assignment")
    upper = {
        k.removesuffix(".chi2.hi"): F(v)
        for k, v in finding["measures"].items()
        if k.endswith(".chi2.hi")
    }
    if set(upper) != set(BUDGETS) or any(
        not 0 <= value <= BUDGETS[k] for k, value in upper.items()
    ):
        raise ValueError("missing or failed block budget")
    return (
        summary["status"],
        f"{float(upper[LADDER]):.9f}",
        f"{float(upper['pantheon_plus_disjoint_sn']):.9f}",
    )


def calculate(binary, root, raw, domains, work, replay):
    arms, content, summary, slots = inputs_for_study(raw, domains, root)
    work.mkdir(parents=True, exist_ok=replay)
    if replay:
        base = work / "std"
        if digest(base / "lock.json") != MAPPED_STD:
            raise ValueError("different base library")
    else:
        base = base_library(binary, root, work)
    hashes = []
    for arm in arms.values():
        folder, std = stage(binary, base, work, arm, content, replay)
        extras = ["--std", std]
        os.environ["PLUMB_STD_DATA_DIR"] = str(std)
        actions = [
            ("limits", "attachment", ["check"], 6),
            ("point", "attachment_point", ["audit", "--case", "possible"], 0),
        ]
        if arm.name == "mapped":
            actions.append(("shape", "bound", ["check"], 8))
        for name, target, action, count in actions:
            file = target + ".plumb"
            dest = folder / "runs" / name
            if replay:
                execute(binary, folder, "replay", dest, "--target", file, *extras)
            else:
                execute(
                    binary,
                    folder,
                    *action,
                    file,
                    "--locked",
                    *extras,
                    "--out",
                    dest,
                    "--json",
                )
            item = json.loads((dest / "receipt.json").read_text())
            if item["envelope"]["target"] != file:
                raise ValueError("wrong analysis")
            if count:
                expected = item["body"]["expectations"]
                if len(expected) != count or not all(
                    v is True for v in expected.values()
                ):
                    raise ValueError(
                        f"{arm.name} {name} has a missing or failed expectation: {expected}"
                    )
                scores = ["", "", ""]
            else:
                scores = check_point(item, arm.name)
            hashes.append(
                [
                    arm.name,
                    name,
                    *scores,
                    digest(std / "lock.json"),
                    digest(folder / "plumb.lock"),
                    item["envelope"]["body_sha256"],
                ]
            )
            print(arm.name, name, *scores, flush=True)
    evidence = packed(
        "arm check status ladder_upper shape_upper std_sha256 lock_sha256 body_sha256",
        hashes,
    )
    return {
        "attachment.csv": summary,
        "attachment_slots.csv": slots,
        "attachment_native.csv": evidence,
    }


def verify(work, outputs, replay):
    for name, value in outputs.items():
        if not replay:
            (work / name).write_text(value)
        if (work / name).read_text() != value or (HERE / name).read_text() != value:
            raise ValueError(f"{name} differs from the reviewed results")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path)
    p.add_argument("domains", type=Path)
    p.add_argument("workspace", type=Path)
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    outputs = calculate(
        Path(binary).resolve(),
        args.source.resolve(),
        args.inputs.resolve(),
        args.domains.resolve(),
        args.workspace.resolve(),
        args.replay,
    )
    verify(args.workspace, outputs, args.replay)
