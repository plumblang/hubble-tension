#!/usr/bin/env python3
"""Audit each idea on the same primary and companion scopes and replay its receipts."""
import argparse
import json
from decimal import Decimal
from fractions import Fraction
from math import ceil, floor
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = "std.cosmology.expansion"
COMPANIONS = {
    "growth": "std.cosmology.growth",
    "dovekie": "std.cosmology.expansion.dovekie",
    "h0dn": "std.cosmology.expansion.h0dn",
    "same_host": "std.cosmology.same_host",
    "duality": "std.cosmology.duality",
}

# The selection protocol keeps the five earlier studies as exploratory controls.
EXPLORATORY = {
    "early_dark_energy", "extra_radiation", "varying_electron_mass", "late_w0wa", "screened_fifth_force",
}

# Additional comparisons keep their own model and point. A missing witness
# file here means the theory itself fixes the published coordinates.
EXTRA_CASES = {
    "early_dark_energy": [
        ("parthenope_at_claim", PRIMARY, "early_dark_energy_parthenope", "witness.json"),
        ("shoes_at_claim", PRIMARY, "early_dark_energy_shoes", None),
        ("shoes_parthenope_at_claim", PRIMARY, "early_dark_energy_shoes_parthenope", None),
    ],
    "varying_electron_mass": [
        ("parthenope_at_claim", PRIMARY, "varying_electron_mass_parthenope", "witness.json"),
    ],
    "extra_radiation": [
        ("positive_box", PRIMARY, "additional_radiation", None),
    ],
    "late_w0wa": [
        ("historical_box", PRIMARY, "late_w0wa", None),
        ("primary_dovekie_witness", PRIMARY, "late_w0wa_dovekie_at_claim", "dovekie_witness.json"),
        ("dovekie_witness", COMPANIONS["dovekie"], "late_w0wa_dovekie_at_claim", "dovekie_witness.json"),
    ],
    "cepheid_crowding": [
        ("fixed_pantheon_template", PRIMARY, "cepheid_crowding_at_claim_fixed_pantheon_template", "witness.json"),
    ],
    "cold_nede": [
        ("parthenope_at_claim", PRIMARY, "cold_nede_parthenope", "witness.json"),
    ],
}


def read_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key} in {path}")
            result[key] = value
        return result
    return json.loads(path.read_text(), object_pairs_hook=unique)


def stable(receipt):
    envelope = dict(receipt["envelope"])
    envelope.pop("timestamp_utc")
    envelope.pop("certificate_memo_hits", None)
    return {**receipt, "envelope": envelope}


def endpoint(value, round_integer):
    thousandths = round_integer(1000 * Fraction(value))
    return f"{Decimal(thousandths).scaleb(-3):.3f}"


def chi2(finding):
    disposition = finding["disposition"]
    outcome = disposition.get("outcome", {})
    measures = finding.get("measures", {})
    if "conditional.chi2.lo" in measures:
        return f"{measures['conditional.observed']} ≥ {endpoint(measures['conditional.chi2.lo'], floor)} (given the other core budgets)"
    if outcome.get("outcome") != "compared":
        return outcome.get("outcome", disposition["disposition"])
    record = outcome["record"]
    value = record["value"]
    if value.startswith("["):
        low, high = value.strip("[]").split(",")
        return f"[{endpoint(low.strip(), floor)}, {endpoint(high.strip(), ceil)}]"
    if record["metric"] == "chi2.hi":
        return "≤ " + endpoint(value, ceil)
    return f"≈ {float(Fraction(value)):.3f}"


def summarize(receipt, stored, name, scope, model):
    findings = receipt["body"]["findings"]
    joint = findings.get(f"{scope}::global_joint")
    if joint is None and len(findings) == 1:
        joint = next(iter(findings.values()))
    blocked = sorted(key.rsplit("::", 1)[-1] for key, finding in findings.items()
                     if finding["disposition"]["disposition"] == "blocked")
    conflicts = sorted(key.rsplit("::", 1)[-1] for key, finding in findings.items()
                       if finding["disposition"].get("outcome", {}).get("outcome") == "conflict")
    cores = sorted({
        core
        for finding in findings.values()
        if (core := finding.get("measures", {}).get("conflict_core"))
    })
    summary = receipt["body"]["audit_summary"]
    accommodation = summary.get("accommodation", {})
    return {
        "case": name,
        "theory": model,
        "scope": scope,
        "status": summary["status"],
        "next_action": summary["next_action"],
        "chi2": chi2(joint) if joint else "unavailable",
        "cores": cores,
        "conflicting_blocks": conflicts,
        "baseline_core": accommodation.get("conflict_core", []),
        "witness_budget_upper": {
            key.removesuffix(".chi2.hi"): endpoint(value, ceil)
            for key, value in (joint or {}).get("measures", {}).items()
            if key.endswith(".chi2.hi")
        },
        "blocked_blocks": blocked,
        "receipt": str((stored / "receipt.json").relative_to(ROOT)),
        "body_sha256": receipt["envelope"]["body_sha256"],
    }


def audit_cases(folder):
    control = folder.name == "baseline"
    theory = "baseline_lcdm" if control else folder.name
    box = "late_w0wa_prior" if theory == "late_w0wa" else theory
    pinned = theory if control or theory == "screened_fifth_force" else f"{theory}_at_claim"
    cases = [("primary_box", PRIMARY, box, None)]
    if (folder / "witness.json").is_file():
        cases.append(("primary_witness", PRIMARY, pinned, "witness.json"))
    cases.extend(EXTRA_CASES.get(theory, []))
    for name, scope in COMPANIONS.items():
        suffix = ""
        if name == "dovekie" or (theory == "sn_host_mass_step" and name in {"growth", "h0dn"}):
            suffix = f"_{name}"
        model = "baseline_growth" if control and name == "growth" else box + suffix
        cases.append((name, scope, model, None))
        if pinned != theory:
            cases.append((f"{name}_at_claim", scope, pinned + suffix, None))
    if theory == "cold_nede":
        cases.extend([
            ("bbn", "std.cosmology.bbn", box, None),
            ("bbn_at_claim", "std.cosmology.bbn", pinned, None),
        ])
    return cases


def record_receipt(out, stored, receipt, check):
    if check:
        if stable(receipt) != stable(read_json(stored / "receipt.json")):
            raise ValueError(f"receipt mismatch: {stored}")
        if (stored / "report.md").read_bytes() != (out / "report.md").read_bytes():
            raise ValueError(f"report mismatch: {stored}")
    else:
        stored.mkdir(parents=True, exist_ok=True)
        for filename in ("receipt.json", "report.md"):
            shutil.copyfile(out / filename, stored / filename)


def audit(binary, folder, temporary, check):
    target = folder.relative_to(ROOT) / "candidate.plumb"
    cases = audit_cases(folder)
    if check:
        expected = {name for name, _, _, _ in cases}
        actual = {p.name for p in (folder / "receipts").iterdir()}
        if expected != actual:
            raise ValueError(f"{target}: receipt folders differ: {expected ^ actual}")
    rows = []
    for name, scope, model, witness in cases:
        out = temporary / target.parent / name
        out.parent.mkdir(parents=True, exist_ok=True)
        command = [binary, "audit", str(target), "--theory", model, "--scope", scope, "--out", str(out)]
        if witness is not None:
            command.extend(["--witness", str(target.with_name(witness))])
        start = time.monotonic()
        subprocess.run(command, cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
        seconds = time.monotonic() - start
        receipt = read_json(out / "receipt.json")
        body = receipt["body"]
        if receipt["envelope"]["execution"]["state"] != "completed" or body["scope_id"] != scope:
            raise ValueError(f"incomplete or mismatched audit: {target} {name}")
        stored = folder / "receipts" / name
        record_receipt(out, stored, receipt, check)
        row = summarize(receipt, stored, name, scope, model)
        rows.append(row)
        print(f"{target.parent} {name}: {row['status']} ({seconds:.3f} s)", flush=True)
    if folder.name == "sn_host_mass_step":
        control = target.with_name("hoyt_control.plumb")
        out = temporary / target.parent / "hoyt_control"
        subprocess.run([binary, "check", str(control), "--out", str(out)], cwd=ROOT, check=True,
                       stdout=subprocess.DEVNULL)
        receipt = read_json(out / "receipt.json")
        record_receipt(out, folder / "controls" / "hoyt", receipt, check)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--check", action="store_true", help="replay every receipt and compare the generated index")
    args = parser.parse_args()
    command = shutil.which(args.plumb)
    if command is None:
        parser.error(f"Plumb executable not found: {args.plumb}")
    binary = str(Path(command).resolve())
    analyses = sorted(p for p in (ROOT / "analyses").glob("*") if p.is_dir())
    with tempfile.TemporaryDirectory() as workspace:
        tmp = Path(workspace)
        report = {"baseline": audit(binary, ROOT / "baseline", tmp, args.check),
                  "analyses": {p.name: audit(binary, p, tmp, args.check) for p in analyses}}
    write_index(report, args.check)


def write_index(report, check):
    md = ["# Hubble proposal audits", "", "Each scope can choose its own witness. Some companions reuse primary observations, so read their verdicts separately.", ""]
    analyses = report["analyses"]
    groups = [
        ("Reference control", {"baseline": report["baseline"]}),
        ("Exploratory controls", {name: rows for name, rows in analyses.items() if name in EXPLORATORY}),
        ("Ranked corpus analyses", {name: rows for name, rows in analyses.items() if name not in EXPLORATORY}),
    ]
    for title, entries in groups:
        if not entries:
            continue
        md.extend([f"## {title}", "", "| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Conflicting blocks | Conflict core |", "|---|---|---|---|---|---|---|"])
        for idea, rows in entries.items():
            for row in rows:
                core = ", ".join(row["cores"]) or ("baseline: " + ", ".join(row["baseline_core"]) if row["baseline_core"] else "—")
                blocked = ", ".join(row["blocked_blocks"]) or "—"
                conflicts = ", ".join(row["conflicting_blocks"]) or "—"
                md.append(f"| {idea} | {row['case']} | [{row['status']}]({row['receipt']}) | {row['chi2']} | {blocked} | {conflicts} | {core} |")
        md.append("")
    for name, content in [("triage_report.json", json.dumps(report, indent=2) + "\n"), ("triage_report.md", "\n".join(md))]:
        path = ROOT / name
        if check:
            if path.read_text() != content:
                raise ValueError(f"stale index: {path}")
        else:
            path.write_text(content)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
