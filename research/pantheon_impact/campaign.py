"""Run the registered primary domains and separate, strictly fixed witnesses."""

from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import hashlib
import os


PRIMARY = "std.cosmology.expansion"
BLOCKS = ("ladder", "sn_shape", "bao", "early", "deuterium", "helium", "clocks", "age", "global_joint")
CAL = "pantheon_plus_calibrator_mb"
SHAPE = "pantheon_plus_disjoint_sn"
CMB = "planck_pr4_camspec_compressed"


def endpoint(value, *, upper=False):
    if value is None:
        return ""
    scaled = Fraction(value) * 10**6
    ticks = -(-scaled // 1) if upper else scaled // 1
    sign = "-" if ticks < 0 else ""
    return f"{sign}{abs(ticks) // 10**6}.{abs(ticks) % 10**6:06}"


def interval(measures):
    if "chi2" not in measures:
        return ""
    value = measures["chi2"]
    return endpoint(value["lo"]) + ".." + endpoint(value["hi"], upper=True)


def verdict(finding):
    if not finding:
        return "absent"
    disposition = finding["disposition"]
    if disposition["disposition"] == "evaluated":
        return disposition["outcome"]["outcome"]
    return "/".join(disposition[key] for key in ("disposition", "reason") if key in disposition)


def describe(body, experiment, mode, arm):
    summary = body["audit_summary"]
    domain = summary["tested_domain"]
    findings = {key.removeprefix(PRIMARY + "::"): f for key, f in body["findings"].items()}
    if not set(BLOCKS[:-1]) <= findings.keys() <= set(BLOCKS):
        raise ValueError(f"Unexpected primary block list in {experiment}")
    joint = findings.get("global_joint", {}).get("measures", {})
    included = joint.get("joint.blocks", "").split(",")
    paired = all(f"{PRIMARY}::{b}" in included for b in ("ladder", "sn_shape"))
    assumptions = findings.get("global_joint", {}).get("assumptions", {}).get("assumptions", {})
    if paired != ("stat.pantheon_calibrator_shape" in assumptions):
        raise ValueError(f"Inconsistent cross-covariance ledger in {experiment}")
    return dict(
        experiment=experiment, mode=mode, arm=arm, domain=domain["kind"],
        profiled=" ".join(sorted(domain["profiled"])), unprobed=" ".join(domain["unprobed"]),
        status=summary["status"], secondary=" ".join(summary.get("secondary_statuses", [])),
        empirical=summary["empirical"], coverage=summary["coverage"],
        admission=summary["study_admission"]["status"], surplus=summary["predictive_surplus"]["status"],
        **{key: verdict(findings.get(key)) for key in BLOCKS},
        ladder_chi2=interval(findings["ladder"].get("measures", {})),
        shape_chi2=interval(findings["sn_shape"].get("measures", {})),
        joint_chi2=interval(joint), includes_sn_pair=int(paired),
        joint_ladder_upper=endpoint(joint.get(CAL + ".chi2.hi"), upper=True),
        joint_shape_upper=endpoint(joint.get(SHAPE + ".chi2.hi"), upper=True),
        conditional_on_other_cuts=joint.get("conditional.observed", ""),
        conditional_lower=endpoint(joint.get("conditional.chi2.lo")),
        cores=joint.get("conflict_cores", ""), minimal=joint.get("conflict_core.minimal", ""),
    )


def compare(before, after):
    fields = ("status", "secondary", "empirical", "coverage", "admission", "surplus", "cores", "minimal")
    changes = {key: int(before[key] != after[key]) for key in fields}
    changes["blocks"] = sum(before[key] != after[key] for key in BLOCKS)
    return changes


def compare_evidence(before, after):
    a, b = before["findings"], after["findings"]

    def different(key):
        name = f"{PRIMARY}::{key}"
        return int(a.get(name, {}).get("measures") != b.get(name, {}).get("measures"))

    return dict(
        audit_summary=int(before["audit_summary"] != after["audit_summary"]),
        goals=int(before["open_goals"] != after["open_goals"]),
        other_findings=sum(a.get(k) != b.get(k) for k in a.keys() | b.keys()
                           if k.split("::")[-1] not in ("ladder", "sn_shape", "global_joint")),
        ladder_measures=different("ladder"), shape_measures=different("sn_shape"),
        joint_measures=different("global_joint"),
    )


def check_domain(archive, receipt, mode, std_hash, build=None):
    before = archive["envelope"]
    env = receipt["envelope"]
    body = receipt["body"]
    summary = body["audit_summary"]
    domain = summary["tested_domain"]
    prior = archive["body"]["audit_summary"]
    if (env["execution"]["state"] != "completed" or body["scope_id"] != PRIMARY
            or env["std_lock_sha256"] != std_hash
            or env["build_id"] != (build or before["build_id"])
            or any(env[key] != before[key] for key in ("target", "workspace_lock_sha256"))
            or domain["theory"] != prior["experiment"]["theory"]):
        raise ValueError(f"Wrong audit inputs for {before['target']}")
    if mode == "fixed":
        if (domain["kind"] != "fixed_point" or domain["profiled"] or domain["whole_box"]
                or domain["unprobed"] or env["audit"]["fix_sha256"] != prior["experiment"]["witness_sha256"]):
            raise ValueError("Supplied witness was not fully fixed")
    else:
        original = prior["tested_domain"]
        if (summary["experiment"] != prior["experiment"]
                or any(domain[key] != original[key] for key in
                       ("kind", "fixed", "singletons", "profiled", "whole_box", "unprobed", "constraints"))):
            raise ValueError("Changed registered experiment or domain")


def cases(study):
    import triage

    index = triage.read_json(study / "triage_report.json")
    rows = [r for group in [index["baseline"], *index["analyses"].values()]
            for r in group if r["scope"] == PRIMARY]
    indexed = {r["receipt"]: r["body_sha256"] for r in rows}
    jobs = []
    for folder in [study / "baseline", *sorted((study / "analyses").iterdir())]:
        if not (folder / "candidate.plumb").is_file():
            continue
        for case in triage.audit_cases(folder):
            if case.scope != PRIMARY:
                continue
            path = folder / "receipts" / case.name / "receipt.json"
            archive = triage.read_json(path)
            if archive["envelope"]["body_sha256"] != indexed.pop(str(path.relative_to(study))):
                raise ValueError(f"Campaign index disagrees with {path}")
            jobs.append((folder, case, path, archive, "registered"))
            if case.witness:
                jobs.append((folder, case, path, archive, "fixed"))
    if indexed or len(rows) != 55 or len(jobs) != 82:
        raise ValueError("Incomplete primary campaign or witness list")
    return jobs


def audit(study, out, run, arm, std, std_hash, job, build=None):
    import triage

    folder, case, path, archive, mode = job
    target = folder.relative_to(study) / "candidate.plumb"
    experiment = f"{folder.name}/{case.name}"
    dest = out / arm / mode / experiment
    dest.parent.mkdir(parents=True, exist_ok=True)
    if mode == "registered":
        selection = ["--case", case.name]
    else:
        selection = ["--theory", case.theory, "--scope", PRIMARY, "--fix", target.parent / case.witness]
    receipt = run(study, "audit", target, *selection, "--std", std, "--locked", out=dest)
    check_domain(archive, receipt, mode, std_hash, build)
    if arm == "positional" and mode == "registered" and build is None:
        triage.check_receipt(os.environ["PLUMB_BIN"], dest, path.parent, path, receipt)
    if arm == "positional":
        reference = receipt
    elif mode == "registered" and build is None:
        reference = archive
    else:
        reference = triage.read_json(out / "positional" / mode / experiment / "receipt.json")
    return (describe(receipt["body"], experiment, mode, arm),
            compare_evidence(reference["body"], receipt["body"]), receipt["envelope"]["body_sha256"])


def controls(study, out, arm, std, run):
    checks = run(study, "check", "baseline/core_controls.plumb", "--locked", "--std", std,
                 out=out / arm / "core_controls")["body"]
    pairs = {"early_and_ladder", "early_and_shape", "ladder_and_shape"}
    if set(checks["findings"]) != pairs or checks["expectations"] != dict.fromkeys(pairs, True):
        raise ValueError("Missing or failed baseline omission control")
    for name, f in checks["findings"].items():
        m = f["measures"]
        yield dict(arm=arm, control=name, verdict=verdict(f),
                   ladder_upper=endpoint(m.get(CAL + ".chi2.hi"), upper=True),
                   shape_upper=endpoint(m.get(SHAPE + ".chi2.hi"), upper=True),
                   early_upper=endpoint(m.get(CMB + ".chi2.hi"), upper=True), joint_chi2=interval(m))


def campaign(study, libraries, out, run, jobs, *, build=None):
    todo = cases(study)
    records, checks, summary, replay = [], [], [], []
    reference = {}
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for arm, std in libraries.items():
            std_hash = hashlib.sha256((std / "lock.json").read_bytes()).hexdigest()
            print(f"{arm}: replaying primary audits and fixed points", flush=True)
            checks.extend(controls(study, out, arm, std, run))
            rows = list(pool.map(lambda job: audit(study, out, run, arm, std, std_hash, job, build), todo))
            records.extend(r for r, _, _ in rows)
            for mode in ("registered", "fixed"):
                selected = sorted((item for item in rows if item[0]["mode"] == mode),
                                  key=lambda item: item[0]["experiment"])
                changes = Counter()
                counts = Counter()
                bodies = hashlib.sha256()
                for r, differences, body_hash in selected:
                    bodies.update(f"{r['experiment']} {body_hash}\n".encode())
                    key = (r["experiment"], mode)
                    if arm == "positional":
                        reference[key] = r
                    changes.update(compare(reference[key], r))
                    changes.update(differences)
                    counts.update([r["empirical"], r["admission"]])
                replay.append(dict(arm=arm, mode=mode, std_sha256=std_hash, bodies_sha256=bodies.hexdigest()))
                summary.append(dict(arm=arm, mode=mode, cases=len(selected),
                                    joint_sn_pairs=sum(r["includes_sn_pair"] for r, _, _ in selected),
                                    **{k: counts[k] for k in ("agreement", "conflict", "undetermined",
                                                               "within_limits", "rejected")},
                                    **{"changed_" + k: v for k, v in changes.items()}))
                print(f"{mode}: {dict(counts)}, changes {dict(changes)}", flush=True)
    records.sort(key=lambda r: (r["experiment"], r["mode"], list(libraries).index(r["arm"])))
    return dict(audits=records, controls=checks, summary=summary, replay=replay)
