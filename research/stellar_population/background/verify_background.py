"""Check both support certificates and construct near-boundary eight-cut witnesses."""

import argparse
import csv
from fractions import Fraction as F
import os
from pathlib import Path
import shutil
from string import Template
import sys

HERE = Path(__file__).resolve().parent
SCREEN = HERE.parents[1] / "pantheon_screening"
sys.path.insert(0, str(SCREEN))
import attachment as at  # noqa: E402

sys.path.insert(0, str(HERE.parent))
from central_check import digest, read, require  # noqa: E402

sys.path.append(str(HERE.parents[1] / "pantheon_impact"))
from input_identity import CURRENT, same_inputs  # noqa: E402

LOCK = "a0fb07014cbe2afb076dbd1d8c3bc6aa712dd980e5011f733ea102366223d8c8"
TEMPLATE = "0881d84debc45885185980673c1dd263cb0e700cbfb15b57a809e74ec61f9ebb"
DOMAINS = "3f7b870e42cbabe7cff132e57b7d1ef3259f0897fa35c7e5e9195188531a8d53"
NATIVE = "aa1eb7450b5068cc5f26b4aedce5c82d1006319e4e7d78c9a9697d96fa46e104"
ARMS = {"positional": "the published positional convention", **at.LABELS}
# Staged calibrator mean, lower endpoint, explicit feasible shift.
VALUES = {
    "positional": ("-19.2488845401", "0.04511842", "0.0451184949"),
    "mapped": ("-19.2536665606", "0.04219305", "0.0421931262"),
    "survey": ("-19.2708121139", "0.02504750", "0.0250475729"),
    "continuous": ("-19.2812951800", "0.01456443", "0.0145645068"),
}
CLAIMS = {
    "support": {"projected_domain", "curvature", "missing_variance"},
    "positional": {
        "required_shift",
        "lower_operator_can_pass",
        "cross_host_operator_can_pass",
    },
    "mapped": {"required_shifts", "tiny_shift_can_pass"},
}
for group in ("positional", "mapped"):
    CLAIMS[group].update(
        ("admissible_plane", "plane_value", "h_slope", "bc_slope", "magnitude_limit")
    )


def point(name):
    if name == "positional":
        h, b, bc, mb = (
            "0.69025967659151",
            "0.02256618368218",
            "0.13864655788849",
            "-19.38432009",
        )
    else:
        h, b, bc, mb = (
            "0.69025903395463",
            "0.02256643593513",
            "0.13864791444222",
            "-19.38511636",
        )
    return dict(h=h, b=b, bc=bc, mb=mb, shift=VALUES[name][2])


def binds(path, sha):
    require(digest(path) == sha, f"different source: {path.name}")
    return path


def rows(path):
    with path.open(newline="") as s:
        table = csv.DictReader(s)
        require(len(table.fieldnames) == len(set(table.fieldnames)), "ambiguous CSV")
        return list(table)


def verify_inputs(pp, domains):
    template = binds(HERE / "point.plumb.in", TEMPLATE)
    binds(HERE / "plumb.lock", LOCK)
    binds(domains, DOMAINS)
    table = rows(binds(SCREEN / "attachment_native.csv", NATIVE))
    sha = {r["arm"]: r["std_sha256"] for r in table if r["check"] == "point"}
    _, alternatives = at.assignments(pp, domains)
    for keyed in (False, True):
        y, v, _, _, _, _, selection = at.inputs(pp, keyed)
        fit = at.fit(y, v, selection["full"])
        for name in alternatives if keyed else ["positional"]:
            mu = alternatives[name].minimum if keyed else fit.mean
            variance = F(at.VARIANCE if keyed else ".00090635267135")
            mean, floor, witness = map(F, VALUES[name])
            limit = F("-19.38511631" if keyed else "-19.38432004")
            require(
                abs(mu - mean) < F("5e-11")
                and abs(fit.variance - variance) < F("5e-15"),
                "bad minimum",
            )
            for m in (mu, mean):
                for v0 in (fit.variance, variance):
                    gap = m - limit - floor
                    require(gap > 0 and gap**2 > 9 * v0, "bound lost after rounding")
                    require(
                        (m - F(point(name)["mb"]) - witness) ** 2 < 9 * v0,
                        "witness fails at full precision",
                    )
            require(0 < witness - floor < F("8e-8"), "wide bracket")
    return sha, Template(template.read_text())


def verify_bins(std, tag):
    data = std / "data"
    axes = read(data / "pantheon_disjoint_axes.json")["items"]
    values = read(data / "pantheon_disjoint_means.json")["rows"]
    local = HERE / "data"
    table = rows(local / (tag + "_bins.csv"))
    require(len(axes) == len(values) == len(table) == 20, "bad shape size")
    for i, (axis, entry, row) in enumerate(zip(axes, values, table, strict=True)):
        require(
            axis["id"] == entry["label"] == row["id"] and row["i"] == str(i),
            "wrong shape axis",
        )
        require(
            F(axis["coordinate"].removeprefix("z=")) == F(row["z"])
            and F(entry["values"]["value"]) == F(row["mag"]),
            "wrong shape values",
        )
    if tag == "mapped":
        require(
            axes == read(local / "mapped_axes.json")["items"], "mismatched mapped axes"
        )
        require(
            (data / "pantheon_disjoint_cov.csv").read_bytes()
            == (local / "mapped.csv").read_bytes(),
            "different mapped covariance",
        )


def inspect_receipt(path, plumb, std, source, target, case):
    obj = read(path / "receipt.json")
    env = obj["envelope"]
    require(
        env["compiler_sha256"] == digest(plumb)
        and env["target"] == target
        and env["workspace_lock_sha256"] == digest(source / "plumb.lock")
        and env["std_lock_sha256"] == digest(std / "lock.json")
        and env["execution"]["state"] == "completed",
        "wrong receipt identity",
    )
    body = obj["body"]
    if case in CLAIMS:
        require(
            body["expectations"] == dict.fromkeys(CLAIMS[case], True),
            "missing analytic check",
        )
        print(case, len(CLAIMS[case]), env["body_sha256"])
        return
    case = case.removesuffix("-point")
    p = point(case)
    a = body["audit_summary"]
    expected = {
        "little_h": p["h"],
        "b": p["b"],
        "bc": p["bc"],
        "M_B": p["mb"] + " mag",
        "delay": "0.25 Gyr",
        "shift": p["shift"] + " mag",
    }
    require(
        a["tested_domain"]["fixed"] == expected
        and a["experiment"]
        == dict(name="possible", theory="aggregate", free_parameters=[]),
        "different witness",
    )
    require(
        a["coverage"] == "complete"
        and a["empirical"] == "agreement"
        and a["study_admission"]["status"] == "within_limits",
        "failed witness",
    )
    status = "unresolved" if case in ("survey", "continuous") else "accommodation"
    require(a["status"] == status, "different baseline result")
    joint = body["findings"]["std.cosmology.expansion::global_joint"]
    require(
        "regime.cand.transfer" in joint["assumptions"]["assumptions"],
        "missing transfer premise",
    )
    scores = {
        key.removesuffix(".chi2.hi"): F(value)
        for key, value in joint["measures"].items()
        if key.endswith(".chi2.hi")
    }
    require(
        scores.keys() == at.BUDGETS.keys()
        and all(0 <= v <= at.BUDGETS[k] for k, v in scores.items()),
        "missing or failed block",
    )
    print(
        case,
        status,
        " ".join(
            f"{float(scores[k]):.9f}"
            for k in (
                "pantheon_plus_calibrator_mb",
                "pantheon_plus_disjoint_sn",
                "planck_pr4_camspec_compressed",
            )
        ),
        env["body_sha256"],
    )


def verify_native(plumb, std, source, work, case, replay):
    os.environ["PLUMB_STD_DATA_DIR"] = str(std)
    flags = ("--std", std)
    analytic = case in CLAIMS
    target = (case if analytic else "point") + ".plumb"
    at.execute(plumb, source, "lock", "--check", ".", *flags)
    if replay:
        at.execute(plumb, source, "replay", work, "--target", target, *flags)
    else:
        action = (
            ("check", target) if analytic else ("audit", target, "--case", "possible")
        )
        at.execute(
            plumb, source, *action, "--no-cache", "--locked", "--out", work, *flags
        )
    inspect_receipt(work, plumb, std, source, target, case)


def verify(plumb, root, pp, domains, work, replay):
    digests, template = verify_inputs(pp, domains)
    work.mkdir(parents=True, exist_ok=replay)
    std = root / "std"
    indexed = digest(std / "lock.json") == CURRENT
    same_inputs(std / "lock.json", indexed=indexed)
    os.environ["PLUMB_STD_DATA_DIR"] = str(std)
    at.execute(plumb, root, "lock", "--check", "std")
    verify_bins(std, "positional")
    at.execute(plumb, HERE, "validate", ".")
    for tag in CLAIMS:
        verify_native(plumb, std, HERE, work / ("support-" + tag), tag, replay)
    base = work / "std"
    if not replay:
        shutil.copytree(std, base)
        at.write_mapped_data(base)
        at.execute(plumb, work, "lock", "std")
    same_inputs(base / "lock.json", at.MAPPED_STD, indexed=indexed)
    at.execute(plumb, work, "lock", "--check", "std")
    verify_bins(base, "mapped")
    for name, label in ARMS.items():
        dest = work / name
        source = dest / "study"
        content = template.substitute(arm=label, **point(name))
        lib = std if name == "positional" else dest / "std"
        if not replay:
            source.mkdir(parents=True)
            if lib != std:
                shutil.copytree(base, lib)
                at.write_mean(lib / "data", VALUES[name][0])
                at.execute(plumb, dest, "lock", "std")
            (source / "point.plumb").write_text(content)
            at.execute(plumb, source, "lock", ".", "--std", lib)
        if lib != std:
            same_inputs(lib / "lock.json", digests[name], indexed=indexed)
            at.execute(plumb, dest, "lock", "--check", "std")
        require(
            (source / "point.plumb").read_text() == content, "different witness module"
        )
        verify_native(plumb, lib, source, dest / "result", name + "-point", replay)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plumb", "source", "pantheon", "domains", "work"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    verify(
        args.plumb.resolve(),
        args.source.resolve(),
        args.pantheon.resolve(),
        args.domains.resolve(),
        args.work.resolve(),
        args.replay,
    )


if __name__ == "__main__":
    main()
