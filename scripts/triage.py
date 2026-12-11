#!/usr/bin/env python3
"""Audit each idea on the same primary and companion scopes and replay its receipts."""
import argparse
import gzip
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from fractions import Fraction
from math import ceil, floor
from pathlib import Path
from queue import Empty, SimpleQueue
from statistics import median
from typing import NamedTuple

from fit_lineage import FITS, classify, conflict_sets, point_fit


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

# These point theories add responses that are only supported at the source point.
SPECIALIZED_POINTS = {
    "compensated_lambda_ltb", "late_w0wa", "quartic_early_modified_gravity", "sign_switching_vacuum",
}
BBN_CASES = {
    "cold_nede", "quartic_early_modified_gravity", "self_interacting_dark_radiation",
    "wess_zumino_dark_radiation",
}
EARLY_JOBS = [
    ("baseline", "primary_box"),
    ("sn_host_mass_step", "primary_witness"),
    ("sn_host_mass_step", "h0dn_at_claim"),
    ("sn_host_mass_step", "dovekie_at_claim"),
]


# Study latency targets: medians over supplied-point and box audits (ROADMAP §6).
MEDIAN_TARGETS = {"point": 1.0, "box": 10.0}
# A median above its target warns; above MEDIAN_SLACK times the target, or
# MEDIAN_FACTOR times its recorded value, it fails.
MEDIAN_SLACK = 1.5
MEDIAN_FACTOR = 2
# A case fails when it exceeds its recorded wall time by both margins.
REGRESSION_FACTOR = 3
REGRESSION_FLOOR = 3.0


class AuditCase(NamedTuple):
    name: str
    scope: str
    theory: str
    fix: str | None = None
    witness: str | None = None

    @property
    def kind(self):
        # Specialized `_at_claim` theories pin their coordinates in the theory itself.
        point = self.fix is not None or self.witness is not None or self.name.endswith("_at_claim")
        return "point" if point else "box"


EXTRA_CASES = {
    "early_dark_energy": [
        AuditCase("parthenope_at_claim", PRIMARY, "early_dark_energy_parthenope", "claim.json", "witness.json"),
        AuditCase("shoes_at_claim", PRIMARY, "early_dark_energy_shoes"),
        AuditCase("shoes_parthenope_at_claim", PRIMARY, "early_dark_energy_shoes_parthenope"),
    ],
    "varying_electron_mass": [
        AuditCase("parthenope_at_claim", PRIMARY, "varying_electron_mass_parthenope", "claim.json", "witness.json"),
    ],
    "extra_radiation": [
        AuditCase("positive_box", PRIMARY, "additional_radiation"),
    ],
    "late_w0wa": [
        AuditCase("historical_box", PRIMARY, "late_w0wa"),
        AuditCase("primary_dovekie_witness", PRIMARY, "late_w0wa_dovekie_at_claim",
                  witness="dovekie_witness.json"),
        AuditCase("dovekie_witness", COMPANIONS["dovekie"], "late_w0wa_dovekie_at_claim",
                  witness="dovekie_witness.json"),
    ],
    "cepheid_crowding": [
        AuditCase("fixed_pantheon_template", PRIMARY, "cepheid_crowding_fixed_pantheon_template", "claim.json", "witness.json"),
    ],
    "cold_nede": [
        AuditCase("parthenope_at_claim", PRIMARY, "cold_nede_parthenope", "claim.json", "witness.json"),
    ],
    "pmf_baryon_clumping": [
        AuditCase("parthenope_at_claim", PRIMARY, "pmf_baryon_clumping_parthenope", "claim.json", "witness.json"),
    ],
    "interacting_vacuum_h_rho_vac": [
        AuditCase("zero_coupling", PRIMARY, "interacting_vacuum_h_rho_vac", "zero_coupling_claim.json"),
        AuditCase("fluid_uncalibrated", PRIMARY, "interacting_fluid_uncalibrated"),
        AuditCase("fluid_calibrated", PRIMARY, "interacting_fluid_calibrated"),
    ],
}


def strict_json(text, source):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key} in {source}")
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=unique)


def read_json(path):
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            return strict_json(stream.read(), path)
    return strict_json(path.read_text(), path)


def stable(receipt):
    envelope = dict(receipt["envelope"])
    envelope.pop("timestamp_utc")
    envelope.pop("certificate_memo_hits", None)
    return {**receipt, "envelope": envelope}


def record_receipt(out, stored, receipt, check, *, compress=False):
    path = stored / ("receipt.json.gz" if compress else "receipt.json")
    if check:
        if stable(receipt) != stable(read_json(path)):
            raise ValueError(f"receipt mismatch: {stored}")
        if (stored / "report.md").read_bytes() != (out / "report.md").read_bytes():
            raise ValueError(f"report mismatch: {stored}")
    else:
        stored.mkdir(parents=True, exist_ok=True)
        if compress:
            path.write_bytes(gzip.compress((out / "receipt.json").read_bytes(), mtime=0))
        else:
            shutil.copyfile(out / "receipt.json", path)
        shutil.copyfile(out / "report.md", stored / "report.md")


def run_process(command, env=None):
    # os.wait4 attributes CPU time to this child even with concurrent audits.
    process = subprocess.Popen(command, cwd=ROOT, env=env, stdout=subprocess.DEVNULL,
                               stderr=subprocess.PIPE, text=True)
    with process.stderr:
        stderr = process.stderr.read()
    _, status, usage = os.wait4(process.pid, 0)
    process.returncode = os.waitstatus_to_exitcode(status)
    return process.returncode, stderr, usage.ru_utime + usage.ru_stime


def run_audit(command, out, label, env=None):
    returncode, stderr, cpu = run_process([*command, "--json", "--out", str(out)], env)
    if returncode == 0:
        return read_json(out / "receipt.json"), cpu
    raise audit_failure(label, returncode, out, stderr)


def audit_failure(label, returncode, out, fallback):
    path = out / "diagnostics.json"
    if path.is_file():
        report = read_json(path)
        details = []
        raw_diagnostics = report.get("diagnostics") if isinstance(report, dict) else None
        if isinstance(raw_diagnostics, list):
            for diagnostic in raw_diagnostics:
                if not isinstance(diagnostic, dict):
                    continue
                location = ":".join(str(diagnostic[key]) for key in ("file", "line", "column")
                                    if key in diagnostic)
                prefix = " ".join(part for part in (location, diagnostic.get("code")) if part)
                message = diagnostic.get("message")
                if message is None:
                    continue
                details.append(f"{prefix}: {message}" if prefix else str(message))
        message = report.get("message") if isinstance(report, dict) else None
        reason = "\n".join(details) or (str(message) if message else fallback.strip() or "malformed diagnostics.json")
    else:
        reason = fallback.strip() or "Plumb emitted no diagnostic"
    return ValueError(f"{label}: Plumb audit exited {returncode}\n{reason}")


def cli_runner(binary, env=None):
    def run(params, out, label):
        command = [binary, "audit", params["target"], "--theory", params["theory"], "--scope", params["scope"]]
        for key in ("fix", "witness"):
            if key in params:
                command.extend([f"--{key}", params[key]])
        return run_audit(command, out, label, env)
    return run


class ServeWorker:
    """One `plumb serve` process answering one JSON-lines request at a time."""

    def __init__(self, binary, env, log_path):
        self.log_path = log_path
        self.next_id = 0
        with log_path.open("w") as log:
            self.process = subprocess.Popen([binary, "serve"], cwd=ROOT, env=env, stdin=subprocess.PIPE,
                                            stdout=subprocess.PIPE, stderr=log, text=True, encoding="utf-8")

    def failure(self, message):
        try:
            tail = self.log_path.read_text().strip().splitlines()[-20:]
        except OSError:
            tail = []
        return ValueError("\n".join([f"plumb serve worker {self.process.pid}: {message}", *tail]))

    def request(self, method, params):
        self.next_id += 1
        try:
            self.process.stdin.write(json.dumps({"id": self.next_id, "method": method, "params": params}) + "\n")
            self.process.stdin.flush()
            line = self.process.stdout.readline()
        except (OSError, ValueError) as error:
            raise self.failure(f"request failed: {error}") from error
        if not line.endswith("\n"):
            raise self.failure("stopped before answering")
        try:
            response = strict_json(line, "plumb serve response")
        except ValueError as error:
            raise self.failure(f"malformed response: {error}") from error
        if not isinstance(response, dict) or response.get("id") != self.next_id:
            raise self.failure(f"response does not answer request {self.next_id}: {line.strip()}")
        if "error" in response:
            error = response["error"]
            if isinstance(error, dict):
                raise self.failure(f"{error.get('code')}: {error.get('message')}")
            raise self.failure(f"malformed error: {line.strip()}")
        exit_code = response.get("exit_code")
        if isinstance(exit_code, bool) or not isinstance(exit_code, int):
            raise self.failure(f"response has no exit code: {line.strip()}")
        return response

    def stop_input(self):
        try:
            self.process.stdin.close()
        except (OSError, ValueError):
            pass

    def close(self, *, force=False):
        # End of input stops an idle worker; force-killing unblocks any active read on abort.
        self.stop_input()
        if force:
            try:
                self.process.kill()
            except OSError:
                pass
        try:
            self.process.wait(timeout=5 if force else 30)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        try:
            self.process.stdout.close()
        except (OSError, ValueError):
            pass


class ServePool:
    """Persistent `plumb serve` workers, one per job, each holding one request at a time."""

    def __init__(self, binary, jobs, env, logs):
        logs.mkdir(parents=True, exist_ok=True)
        self.workers = []
        self.idle = SimpleQueue()
        self.closed = False
        self.lock = threading.Lock()
        self.modules = Counter()
        self.artifacts = Counter()
        try:
            for index in range(jobs):
                worker = ServeWorker(binary, env, logs / f"worker-{index}.log")
                self.workers.append(worker)
                self.idle.put(worker)
        except BaseException:
            self.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, exc_type, *_):
        self.close(force=exc_type is not None)

    def close(self, *, force=False):
        self.closed = True
        for worker in self.workers:
            worker.stop_input()
        for worker in self.workers:
            worker.close(force=force)

    def acquire(self):
        while not self.closed:
            try:
                return self.idle.get(timeout=1)
            except Empty:
                continue
        raise ValueError("plumb serve workers were closed")

    def __call__(self, params, out, label):
        worker = self.acquire()
        if self.closed:
            raise ValueError("plumb serve workers were closed")
        try:
            response = worker.request("audit", {**params, "out": str(out)})
        except BaseException:
            worker.close(force=True)
            raise
        if not self.closed:
            self.idle.put(worker)
        with self.lock:
            self.modules.update(response.get("modules", {}))
            self.artifacts.update(response.get("artifacts", {}))
        if response["exit_code"] != 0:
            raise audit_failure(label, response["exit_code"], out, response.get("message") or "")
        # A persistent worker reports no per-request CPU time.
        return read_json(out / "receipt.json"), None

    def summary(self):
        def fields(counter):
            return ", ".join(f"{key} {value}" for key, value in sorted(counter.items()))
        return f"serve reuse: modules ({fields(self.modules)}); artifacts ({fields(self.artifacts)})"


class DragPoint(NamedTuple):
    entry: str
    theory: str
    solver: str
    pin: str
    published_mpc: str


CLASS_POINTS = (
    DragPoint("early_dark_energy/scalar_point.plumb", "jhaveri_scalar", "class_ede",
              "1871d39f871a25efac720a27e55ae49eb6ca21d169ffddadd87d98369180e71b", "142.51"),
    DragPoint("varying_electron_mass/drag_point.plumb", "act_mass_ruler", "class",
              "c2bf7fb26f1426bc1e380fcdaa5142f280126ef2c4f04ac0f0e2336988bf247d", "146.06026"),
)
DESI_POINT_SCOPE = "baseline.conditional_desi"


def check_drag_point(receipt, case):
    body = receipt["body"]
    point = body["backend_point"]
    finding = body["findings"][f"{DESI_POINT_SCOPE}::bao_desi_dr2"]
    measures = finding["measures"]
    if (receipt["envelope"]["execution"]["state"] != "completed"
            or body["scope_id"] != DESI_POINT_SCOPE or "audit_summary" in body
            or len(body["findings"]) != 1 or point["theory"] != case.theory
            or point["backend"] != case.solver or point["executable_sha256"] != case.pin
            or measures.get("trust") != "backend_evaluated" or measures.get("tier") != "T3"
            or finding["disposition"].get("outcome", {}).get("outcome") != "compared"
            or Fraction(measures["chi2.hi"]) > 25):
        raise ValueError(f"{case.theory}: conditional backend comparison did not reproduce")
    ruler = point["quantities"]["ruler"]
    # Cover both rounding cells, without treating either as statistical noise.
    reference = Decimal(case.published_mpc)
    half_last_digit = Fraction(10) ** reference.as_tuple().exponent / 2
    distance = abs(Fraction(ruler["value"]) - Fraction(reference))
    if (ruler["quantity"] != f"{case.solver}.drag_horizon" or ruler["unit"] != "Mpc"
            or distance + half_last_digit + Fraction(ruler["print_error"])
            > Fraction(ruler["declared_error"])):
        raise ValueError(f"{case.theory}: drag allowance misses the published point")
    return finding


def boltzmann_points(binary, class_exe, ede_exe, tmp, check):
    executables = {"class": class_exe, "class_ede": ede_exe}
    for case in CLASS_POINTS:
        target = Path("analyses") / case.entry
        out = tmp / "boltzmann" / case.theory
        cmd = [binary, "audit", str(target), "--scope", DESI_POINT_SCOPE, "--theory", case.theory,
               "--locked", "--class", str(executables[case.solver].resolve()),
               "--class-sha256", case.pin]
        receipt, _ = run_audit(cmd, out, target)
        finding = check_drag_point(receipt, case)
        stored = ROOT / "research" / "boltzmann_points" / "receipts" / case.theory
        record_receipt(out, stored, receipt, check)
        print(f"{case.theory} conditional DESI χ² {chi2(finding)}", flush=True)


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


def audit_chi2(findings, joint, status):
    if status == "contradicted" and "conditional.chi2.lo" not in (joint or {}).get("measures", {}):
        bounds = []
        for key, finding in sorted(findings.items()):
            outcome = finding["disposition"].get("outcome", {})
            observed = finding.get("observed", [])
            if (key.endswith("::global_joint") or len(observed) != 1
                    or outcome.get("outcome") != "conflict" or outcome.get("kind") != "certified_enclosure"
                    or outcome.get("method") != "statistical_comparison"):
                continue
            measures = finding.get("measures", {})
            lower = measures.get("chi2_min.lo", measures.get("chi2.lo"))
            if lower is not None:
                bounds.append(f"{observed[0]['name']} ≥ {endpoint(lower, floor)}")
        if bounds:
            return ", ".join(bounds)
    return chi2(joint) if joint else "unavailable"


def summarize(receipt, stored, name, scope, model):
    body = receipt["body"]
    findings = body["findings"]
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
    summary = body["audit_summary"]
    accommodation = summary.get("accommodation", {})
    return {
        "case": name,
        "theory": model,
        "scope": scope,
        "status": summary["status"],
        "next_action": summary["next_action"],
        "chi2": audit_chi2(findings, joint, summary["status"]),
        "cores": cores,
        "conflicting_blocks": conflicts,
        "baseline_core": accommodation.get("conflict_core", []),
        "witness_budget_upper": {
            key.removesuffix(".chi2.hi"): endpoint(value, ceil)
            for key, value in (joint or {}).get("measures", {}).items()
            if key.endswith(".chi2.hi")
        },
        "blocked_blocks": blocked,
        "joint_excluded": [
            key.rsplit("::", 1)[-1] for key in body.get("coverage", {}).get("joint_excluded", [])
        ],
        "receipt": str((stored / "receipt.json").relative_to(ROOT)),
        "body_sha256": receipt["envelope"]["body_sha256"],
    }


def audit_cases(folder):
    control = folder.name == "baseline"
    theory = "baseline_lcdm" if control else folder.name
    box = "late_w0wa_prior" if theory == "late_w0wa" else theory
    has_claim = not control and theory != "screened_fifth_force"
    specialized = theory in SPECIALIZED_POINTS
    claim = f"{theory}_at_claim" if specialized else theory
    fix = "claim.json" if has_claim and not specialized else None
    cases = [AuditCase("primary_box", PRIMARY, box)]
    if (folder / "witness.json").is_file():
        cases.append(AuditCase("primary_witness", PRIMARY, claim, fix, "witness.json"))
    cases.extend(EXTRA_CASES.get(theory, []))
    for name, scope in COMPANIONS.items():
        suffix = ""
        if name == "dovekie" or (theory == "sn_host_mass_step" and name in {"growth", "h0dn"}):
            suffix = f"_{name}"
        model = "baseline_growth" if control and name == "growth" else box + suffix
        cases.append(AuditCase(name, scope, model))
        if has_claim:
            claim_model = claim + suffix
            if theory == "late_w0wa" and name == "dovekie":
                claim_model = "late_w0wa_dovekie"
            cases.append(AuditCase(f"{name}_at_claim", scope, claim_model, fix))
    if theory in BBN_CASES:
        cases.extend([
            AuditCase("bbn", "std.cosmology.bbn", box),
            AuditCase("bbn_at_claim", "std.cosmology.bbn", claim, fix),
        ])
    return cases


def audit(runner, folder, temporary, check, case):
    name, scope, model, fix, witness = case
    target = folder.relative_to(ROOT) / "candidate.plumb"
    out = temporary / target.parent / name
    out.parent.mkdir(parents=True, exist_ok=True)
    label = f"{target.parent} {name}"
    params = {"target": str(target), "theory": model, "scope": scope}
    fixed = {}
    if fix is not None:
        path = target.with_name(fix)
        fixed = read_json(ROOT / path)
        params["fix"] = str(path)
    if witness is not None:
        path = target.with_name(witness)
        if fixed:
            # The full witness is also used by point calculations outside triage.
            seed = read_json(ROOT / path)
            for key in sorted(fixed.keys() & seed.keys()):
                if seed.pop(key) != fixed[key]:
                    raise ValueError(f"{label}: {key} differs between {fix} and {witness}")
            path = out.with_suffix(".witness.json")
            path.write_text(json.dumps(seed, sort_keys=True) + "\n")
        params["witness"] = str(path)
    start = time.monotonic()
    receipt, cpu = runner(params, out, label)
    seconds = time.monotonic() - start
    body = receipt["body"]
    if receipt["envelope"]["execution"]["state"] != "completed" or body["scope_id"] != scope:
        raise ValueError(f"incomplete or mismatched audit: {label}")
    if body["audit_summary"].get("fixed_parameters", {}) != fixed:
        raise ValueError(f"fixed parameters differ from claim: {label}")
    stored = folder / "receipts" / name
    record_receipt(out, stored, receipt, check)
    row = summarize(receipt, stored, name, scope, model)
    print(f"{label}: {row['status']} ({seconds:.3f} s)", flush=True)
    timing = {"kind": case.kind, "wall_seconds": round(seconds, 3),
              "cpu_seconds": None if cpu is None else round(cpu, 3)}
    return row, body["findings"], timing


def audit_campaign(runner, analyses, tmp, check, jobs, only=None):
    folders = [ROOT / "baseline", *sorted(analyses)]
    cases_by_folder = {folder: audit_cases(folder) for folder in folders}
    if check:
        for folder, cases in cases_by_folder.items():
            expected = {case.name for case in cases}
            actual = {p.name for p in (folder / "receipts").iterdir()}
            if expected != actual:
                raise ValueError(f"{folder}: receipt folders differ: {sorted(expected ^ actual)}")
    if only is not None:
        cases_by_folder = {
            folder: selected for folder, cases in cases_by_folder.items()
            if (selected := [case for case in cases if f"{folder.name}/{case.name}" in only])
        }
    queue = [(folder, case) for folder, cases in cases_by_folder.items() for case in cases]
    priority = {key: index for index, key in enumerate(EARLY_JOBS)}
    queue.sort(key=lambda item: priority.get((item[0].name, item[1].name), len(priority)))
    executor = ThreadPoolExecutor(max_workers=jobs)
    try:
        pending = {
            (folder, case.name): executor.submit(audit, runner, folder, tmp, check, case)
            for folder, case in queue
        }
        reference_cores = []
        if (ROOT / "baseline", "primary_box") in pending:
            baseline_row, baseline_findings, _ = pending[ROOT / "baseline", "primary_box"].result()
            if baseline_row["status"] == "contradicted":
                reference_cores = list(conflict_sets(baseline_findings).values())
        rows = {}
        timings = {}
        for folder, cases in cases_by_folder.items():
            idea = folder.name
            rows[idea] = []
            for case in cases:
                row, findings, timings[f"{idea}/{case.name}"] = pending[folder, case.name].result()
                fit = point_fit(idea, row["case"])
                row["fit_source"] = FITS[fit][0] if fit else None
                row["fit_id"] = fit
                row["conflict_lineage"] = classify(findings, row["status"], fit, reference_cores)
                rows[idea].append(row)
    except BaseException:
        executor.shutdown(wait=False, cancel_futures=True)
        raise
    else:
        executor.shutdown(wait=True)
    latency = {
        "platform": f"{platform.system()} {platform.machine()}, {os.cpu_count()} CPUs",
        "jobs": jobs,
        "median_wall_seconds": medians(timings),
        "cases": timings,
    }
    return {"baseline": rows.pop("baseline", []), "analyses": rows, "latency": latency}


def medians(timings):
    walls = {kind: [t["wall_seconds"] for t in timings.values() if t["kind"] == kind] for kind in MEDIAN_TARGETS}
    return {kind: round(median(values), 3) for kind, values in walls.items() if values}


def recorded_latency(path):
    report = read_json(path)
    latency = report.get("latency")
    if not isinstance(latency, dict) or set(latency) != {"platform", "jobs", "median_wall_seconds", "cases"}:
        raise ValueError(f"{path}: missing or malformed latency record")
    for name, timing in latency["cases"].items():
        if (set(timing) != {"kind", "wall_seconds", "cpu_seconds"} or timing["kind"] not in MEDIAN_TARGETS
                or not all(isinstance(timing[k], (int, float)) and timing[k] >= 0
                           for k in ("wall_seconds", "cpu_seconds"))):
            raise ValueError(f"{path}: malformed latency record for {name}")
    return latency


def latency_failures(measured, recorded):
    failures, warnings = [], []
    if set(measured["cases"]) != set(recorded["cases"]):
        failures.append(f"latency cases differ: {sorted(set(measured['cases']) ^ set(recorded['cases']))}")
        return failures, warnings
    for kind, value in measured["median_wall_seconds"].items():
        target = MEDIAN_TARGETS[kind]
        previous = recorded["median_wall_seconds"][kind]
        if value > MEDIAN_SLACK * target:
            failures.append(f"{kind} median {value:.3f} s exceeds {MEDIAN_SLACK:g} times the {target:g} s target")
        elif value > target:
            warnings.append(f"{kind} median {value:.3f} s exceeds the {target:g} s target")
        if value > MEDIAN_FACTOR * previous:
            failures.append(f"{kind} median {value:.3f} s exceeds {MEDIAN_FACTOR:g} times "
                            f"the recorded {previous:.3f} s")
    for name, timing in sorted(measured["cases"].items()):
        budget = recorded["cases"][name]
        if timing["kind"] != budget["kind"]:
            failures.append(f"{name}: audit kind changed from {budget['kind']} to {timing['kind']}")
        limit = max(REGRESSION_FACTOR * budget["wall_seconds"], budget["wall_seconds"] + REGRESSION_FLOOR)
        if timing["wall_seconds"] > limit:
            failures.append(f"{name}: {timing['wall_seconds']:.3f} s exceeds {limit:.3f} s "
                            f"(recorded {budget['wall_seconds']:.3f} s)")
    return failures, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("-j", "--jobs", type=int, default=min(os.cpu_count() or 1, 8),
                        help="number of parallel audits (default: up to 8 available CPUs)")
    parser.add_argument("--check", action="store_true", help="replay every receipt and compare the generated index")
    parser.add_argument("--warm", action="store_true",
                        help="with --check, reuse the Plumb audit cache and skip the latency budgets")
    parser.add_argument("--latency-out", type=Path, help="also write the measured latencies to this file")
    parser.add_argument("--rebudget", action="store_true",
                        help="when regenerating, replace the committed latency budgets with this run")
    parser.add_argument("--class", dest="class_exe", type=Path, help="include the pinned CLASS point replay")
    parser.add_argument("--class-ede", type=Path, help="include the pinned CLASS_EDE point replay")
    parser.add_argument("--backend-only", action="store_true", help="run just the two external point comparisons")
    parser.add_argument("--serve", action="store_true",
                        help="send audits to one persistent `plumb serve` worker per job; "
                             "with --check it requires --warm, and it records no latencies")
    parser.add_argument("--only", action="append", metavar="IDEA/CASE",
                        help="audit just this case, e.g. baseline/primary_box (repeatable); "
                             "skips the index and the latency budgets")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be at least 1")
    if args.warm and not args.check:
        parser.error("--warm requires --check")
    if args.warm and args.latency_out:
        parser.error("--latency-out cannot be combined with --warm")
    if args.rebudget and args.check:
        parser.error("--rebudget cannot be combined with --check")
    if bool(args.class_exe) != bool(args.class_ede) or (args.backend_only and not args.class_exe):
        parser.error("the external point replay needs both --class and --class-ede")
    if args.serve and args.check and not args.warm:
        parser.error("--serve with --check requires --warm: a persistent worker has no cold per-audit latency")
    if (args.serve or args.only) and (args.latency_out or args.rebudget):
        parser.error("--serve and --only cannot record latencies")
    if args.only and args.backend_only:
        parser.error("--only cannot be combined with --backend-only")
    command = shutil.which(args.plumb)
    if command is None:
        parser.error(f"Plumb executable not found: {args.plumb}")
    binary = str(Path(command).resolve())
    analyses = [p for p in (ROOT / "analyses").glob("*") if p.is_dir()]
    only = None
    if args.only:
        only = set(args.only)
        known = {f"{folder.name}/{case.name}" for folder in [ROOT / "baseline", *analyses]
                 for case in audit_cases(folder)}
        if only - known:
            parser.error(f"unknown cases: {sorted(only - known)}")
    recorded = None
    if not (args.warm or args.rebudget or args.backend_only or only):
        recorded = recorded_latency(ROOT / "triage_report.json")
        expected = {f"{folder.name}/{case.name}" for folder in [ROOT / "baseline", *analyses]
                    for case in audit_cases(folder)}
        if expected != set(recorded["cases"]):
            parser.error(f"recorded latencies cover other cases: {sorted(expected ^ set(recorded['cases']))}; "
                         "regenerate with --rebudget")
    with tempfile.TemporaryDirectory() as workspace:
        tmp = Path(workspace)
        if args.class_exe:
            boltzmann_points(binary, args.class_exe, args.class_ede, tmp, args.check)
        if args.backend_only:
            return
        # Latencies are cold: one empty audit cache per campaign run.
        env = None if args.warm else {**os.environ, "PLUMB_CACHE_DIR": str(tmp / "plumb-cache")}
        if args.serve:
            with ServePool(binary, args.jobs, env, tmp / "serve-logs") as pool:
                report = audit_campaign(pool, analyses, tmp, args.check, args.jobs, only)
            print(pool.summary(), flush=True)
        else:
            report = audit_campaign(cli_runner(binary, env), analyses, tmp, args.check, args.jobs, only)
    failures = []
    if not (args.warm or args.serve or only):
        report_latency(report["latency"])
        if args.latency_out:
            args.latency_out.write_text(json.dumps(report["latency"], indent=2) + "\n")
    if recorded is not None and args.serve:
        report["latency"] = recorded
    elif recorded is not None:
        failures, warnings = latency_failures(report["latency"], recorded)
        if not args.check:
            # Only a replay judges latency; regeneration keeps the committed budgets.
            warnings, failures = warnings + failures, []
            report["latency"] = recorded
        for warning in warnings:
            print(f"latency warning: {warning}", flush=True)
    if only:
        print("--only: index not written or compared", flush=True)
    else:
        write_index(report, args.check)
    if failures:
        raise ValueError("latency regression:\n" + "\n".join(failures))


def report_latency(latency):
    medians = ", ".join(f"{kind} {value:.3f} s" for kind, value in latency["median_wall_seconds"].items())
    slowest = sorted(latency["cases"].items(), key=lambda item: -item[1]["wall_seconds"])[:5]
    print(f"median wall: {medians}; slowest: "
          + ", ".join(f"{name} {timing['wall_seconds']:.3f} s" for name, timing in slowest), flush=True)


def outside_conflicts(analyses):
    groups = {}
    for idea, rows in analyses.items():
        for row in rows:
            if row["status"] != "contradicted" or not row["fit_id"]:
                continue
            for record in row["conflict_lineage"]:
                if record["unrelated_to_fit_and_control"] is True:
                    key = (tuple(sorted(record["observations"])), row["fit_id"], row["fit_source"])
                    groups.setdefault(key, {})[row["receipt"]] = f"{idea}/{row['case']}"
    if not groups:
        return []
    lines = ["## Conflicts outside the fitted data and the control conflict", "",
             "Each row groups one published fit and one set of conflicting observations. "
             "Repeated audits of the same observations share evidence, including across different fits.", "",
             "| Observations | Published fit | Audits |", "|---|---|---|"]
    for (symbols, fit, source), cases in sorted(groups.items()):
        observations = ", ".join(f"`{symbol.rsplit('.', 1)[-1]}`" for symbol in symbols)
        links = ", ".join(f"[{label}]({path})" for path, label in sorted(cases.items()))
        lines.append(f"| {observations} | [{fit}]({source}) | {links} |")
    return [*lines, ""]


def write_index(report, check):
    md = ["# Hubble proposal audits", "", "Each scope can choose its own witness. Some companions reuse primary observations, so read their verdicts separately.", "",
          "Joint excluded lists blocks omitted from the joint evaluation because of overlapping data or absorbed shared nuisances.", "",
          "For each certified conflict, the last column compares its observations with the primary control’s certified conflict subsets and the fitted paper data. Outside-fit means the identified observations were absent from that fit. Shared calibration and unregistered covariance can still couple distinct datasets.", ""]
    analyses = report["analyses"]
    md.extend(outside_conflicts(analyses))
    groups = [
        ("Reference control", {"baseline": report["baseline"]}),
        ("Exploratory controls", {name: rows for name, rows in analyses.items() if name in EXPLORATORY}),
        ("Ranked corpus analyses", {name: rows for name, rows in analyses.items() if name not in EXPLORATORY}),
    ]
    for title, entries in groups:
        if not entries:
            continue
        md.extend([f"## {title}", "", "| Idea | Audit | Verdict | χ² certificate on evaluated observations | Blocked blocks | Joint excluded | Conflicting blocks | Conflict core | Conflict lineage |", "|---|---|---|---|---|---|---|---|---|"])
        for idea, rows in entries.items():
            for row in rows:
                core = ", ".join(row["cores"]) or ("baseline: " + ", ".join(row["baseline_core"]) if row["baseline_core"] else "—")
                blocked = ", ".join(row["blocked_blocks"]) or "—"
                joint_excluded = ", ".join(row["joint_excluded"]) or "—"
                conflicts = ", ".join(row["conflicting_blocks"]) or "—"
                labels = []
                for conflict in row["conflict_lineage"]:
                    label = conflict["control_relation"].replace("_", " ")
                    if row["fit_id"]:
                        label += ", " + conflict["fit_relation"].replace("_", " ")
                    labels.append(label)
                lineage = " / ".join(labels) or ("unlocalized" if row["status"] == "contradicted" else "—")
                md.append(f"| {idea} | {row['case']} | [{row['status']}]({row['receipt']}) | {row['chi2']} | {blocked} | {joint_excluded} | {conflicts} | {core} | {lineage} |")
        md.append("")
    for name, content in [("triage_report.json", json.dumps(report, indent=2) + "\n"), ("triage_report.md", "\n".join(md))]:
        path = ROOT / name
        if check:
            stored = path.read_text()
            if name.endswith(".json"):
                # Measured latencies vary between runs; latency_failures judges them.
                committed = read_json(path)
                stale = (stored != json.dumps(committed, indent=2) + "\n"
                         or {**committed, "latency": None} != {**report, "latency": None})
            else:
                stale = stored != content
            if stale:
                raise ValueError(f"stale index: {path}")
        else:
            path.write_text(content)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
