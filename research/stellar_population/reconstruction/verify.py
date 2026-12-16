"""Replay the missing response, all-row projections and conditional Plumb audits."""

import argparse
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from blocks import FIXED, LIMITS, STD_LOCK, Inputs, load, scores, unique
from direct import analyze, calibrate, check, fit, report
import equations
import project
from release import HERE, read, require

LOCK = "f193cbbfb36462c2cec9e1780d989a281b3635a81224c32127986e628bf6eeb6"
PRIMARY = HERE.parent / "transfer"
PRIMARY_LOCK = "6677cc7ed86671ca94d284368206102c40dbe13df4e04c0db7931ea7478daa1a"
TARGET = "std.astronomy.supernovae.pantheon_plus::pantheon_plus_calibrator_mb"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def disposition(finding):
    d = finding["disposition"]
    return d["outcome"]["outcome"] if d["disposition"] == "evaluated" else d["reason"]


def interval(measures):
    entry = measures["chi2"] if "chi2" in measures else measures["chi2.hi"]
    if isinstance(entry, dict):
        return tuple(float(Fraction(entry[key])) for key in ("lo", "hi"))
    return (float(Fraction(entry)),) * 2


class Replay:
    def __init__(self, cli, work, replay, *, inputs=None):
        self.cli = cli
        self.digest = sha(cli)
        self.std_lock = inputs.pin if inputs else STD_LOCK
        self.flags = ["--std", inputs.std] if inputs else []
        self.work = work
        self.replay = replay

    def run(self, root, *args):
        result = subprocess.run(
            [self.cli, "--offline", *args, *self.flags],
            text=True,
            capture_output=True,
            cwd=root,
            timeout=300,
        )
        if result.returncode:
            raise RuntimeError(f"{args}: {result.stderr or result.stdout[-1600:]}")
        return result.stdout

    def receipt(self, root, label, cmd, target, *args):
        folder = self.work / label
        if self.replay:
            self.run(root, "replay", folder, "--target", target)
        else:
            self.run(
                root, cmd, target, *args, "--locked", "--no-cache", "--out", folder
            )
        obj = load(folder / "receipt.json")
        env = obj["envelope"]
        require(
            env["compiler_sha256"] == self.digest
            and env["std_lock_sha256"] == self.std_lock
            and env["execution"]["state"] == "completed"
            and env["workspace_lock_sha256"] == sha(root / "plumb.lock")
            and env["target"] == target,
            f"different receipt inputs: {label}",
        )
        return obj["body"]

    def local(self, theory, scope):
        target = (
            "injection.plumb" if theory in ("force", "brighter") else "operators.plumb"
        )
        body = self.receipt(
            HERE,
            f"{scope}-{theory}",
            "audit",
            target,
            "--scope",
            scope,
            "--theory",
            theory,
        )
        require(
            body["audit_summary"]["tested_domain"]["theory"] == theory
            and body["scope_id"] == scope,
            "different experiment",
        )
        return body


def discovery(run):
    for theory in ("force", "brighter"):
        raw = run.run(
            HERE,
            "discover",
            "injection.plumb",
            "--include-workspace",
            "--scope",
            "response",
            "--theory",
            theory,
            "--json",
        )
        data = json.loads(raw, object_pairs_hook=unique)
        require(
            data["evaluated"] is False and data["std_lock_sha256"] == STD_LOCK,
            "different search",
        )
        (entry,) = data["theories"]
        (target,) = entry["candidates"]
        (route,) = target["routes"]
        expected = {"ladder::ladder.correction": "response::distance_fit"}
        if theory == "force":
            expected["ladder::stellar.gain"] = "response::stellar_law"
        require(
            target["id"] == TARGET and route["define_responses"] == expected,
            "different route",
        )
        body = run.local(theory, "response")
        require(
            body["audit_summary"]["status"] == "incomplete"
            and disposition(body["findings"]["response::calibrator"])
            == "missing_bridge",
            "scored without a transfer",
        )
        missing = {
            g["role"]: g["resolution_paths"][0]["response_kind"]
            for g in body["open_goals"]
            if g["kind"] == "missing_response"
        }
        require(
            missing == {"stellar.gain": "physical", "ladder.correction": "measurement"},
            "missing open question",
        )
        print(theory, "incomplete, route requires", ", ".join(expected.values()))
    body = run.local("brighter", "numerical")
    require(
        disposition(body["findings"]["numerical::calibrator"]) == "missing_bridge",
        "missing model control",
    )


def verify_claims(body, expected):
    found = {k: disposition(v) for k, v in body["findings"].items()}
    require(found == expected, f"unexpected claim results {found}")


def changed_equation(run, root):
    with tempfile.TemporaryDirectory() as tmp:
        scratch = shutil.copytree(root, Path(tmp) / "changed")
        rows = scratch / "rows.csv"
        lines = rows.read_text().splitlines(keepends=True)
        row = lines[1].split(",")
        require(row[0] == "r0" and lines[0].split(",")[4] == "y", "first equation")
        row[4] = str(Decimal(row[4]) + Decimal("0.001"))
        lines[1] = ",".join(row)
        rows.write_text("".join(lines))
        try:
            run.run(scratch, "lock", "--check", ".")
        except RuntimeError as error:
            require("does not match its lockfile pin" in str(error), str(error))
        else:
            raise ValueError("accepted a changed magnitude")
        run.run(scratch, "lock", ".")
        out = Path(tmp) / "control"
        run.run(
            scratch, "check", "projected.plumb", "--locked", "--no-cache", "--out", out
        )
        body = load(out / "receipt.json")["body"]
        verify_claims(
            body,
            {
                "same_zero": "conflict",
                "same_variance": "conditional_result",
                "retained": "conditional_result",
                "orthogonal_injection": "conditional_result",
                "period_injection": "conditional_result",
            },
        )


def verify_rows(run, data, f, cal):
    root = run.work / "equations"
    if run.replay:
        with tempfile.TemporaryDirectory() as tmp:
            other = Path(tmp) / "independent"
            equations.stage(other, data, f, cal)
            for file in other.iterdir():
                require(
                    file.read_bytes() == (root / file.name).read_bytes(),
                    f"different row input {file.name}",
                )
    else:
        equations.stage(root, data, f, cal)
        run.run(root, "lock")
    body = run.receipt(root, "directions", "check", "projected.plumb")
    verify_claims(
        body,
        dict.fromkeys(
            [
                "retained",
                "same_zero",
                "same_variance",
                "period_injection",
                "orthogonal_injection",
            ],
            "conditional_result",
        ),
    )
    print(
        "Plumb checked 3,138 rows, the 1,555-star pattern and both projected directions"
    )
    changed_equation(run, root)
    print(
        "A 1 mmag change to one row broke its pin and, after relocking, only the zero check"
    )


def verify_projections(run, cal, z):
    checks = run.receipt(HERE, "checks", "check", "checks.plumb")
    expected = dict.fromkeys(
        [
            "matched_projection",
            "separation",
            "printed_errors",
            "inside_printed_errors",
            "capped_separation",
        ],
        "conditional_result",
    )
    verify_claims(
        checks,
        {
            **expected,
            "original_with_printed_errors": "conflict",
            "outside_envelope": "domain_violation",
        },
    )
    require(
        checks["findings"]["original_with_printed_errors"]["measures"]["value"]
        == dict(lo="25", hi="25"),
        "cap count",
    )
    for key, prefix in [
        ("shifts", ""),
        ("restricted", "capped_"),
        ("positive", "positive_"),
    ]:
        for name, shift in zip(("lower", "upper"), z[key] @ cal.weights, strict=True):
            case = prefix + name
            body = run.local(case, "numerical")
            finding = body["findings"]["numerical::calibrator"]
            status = "contradicted" if case == "lower" else "consistent"
            require(
                body["audit_summary"]["status"] == status
                and body["audit_summary"]["coverage"] == "complete",
                f"wrong result {case}",
            )
            require(
                disposition(finding) == ("conflict" if case == "lower" else "compared"),
                "wrong disposition",
            )
            lo, hi = interval(finding["measures"])
            check(case, lo, cal.score(shift), 1e-8)
            check(case, hi, cal.score(shift), 1e-8)
            print(case, status, f"{lo:.8f}")
    open_case = run.local("upper", "response")
    require(
        open_case["audit_summary"]["status"] == "incomplete"
        and disposition(open_case["findings"]["response::calibrator"]) == "compared"
        and disposition(open_case["findings"]["distance_fit"]) == "open_obligation",
        "production response was closed",
    )


def verify_primary(run, inputs, cal, z):
    other = {}
    for name, eta, correction in zip(
        ("lower", "upper"), ("-0.95", "0.95"), z["shifts"] @ cal.weights, strict=True
    ):
        body = run.receipt(
            PRIMARY, "primary-" + name, "audit", "response.plumb", "--case", name
        )
        summary = body["audit_summary"]
        require(
            summary["tested_domain"]["fixed"] == {**FIXED, "eta": eta}
            and summary["status"]
            == ("contradicted" if name == "lower" else "accommodation")
            and summary["coverage"] == "complete",
            "different primary audit",
        )
        full = scores(inputs, correction)
        profiled = scores(inputs, correction, profile_age=True)
        original = scores(inputs, correction, integrate=True)
        require(
            profiled["age"] == 0 and original["sn_shape"] < 40,
            "age or shape control changed",
        )
        require(
            set(body["findings"]) == {"std.cosmology.expansion::" + k for k in full},
            "different scope",
        )
        for key, value in full.items():
            finding = body["findings"]["std.cosmology.expansion::" + key]
            measures = finding["measures"]
            low, high = interval(measures)
            fail = name == "lower" and key in ("ladder", "global_joint")
            require(
                disposition(finding) == ("conflict" if fail else "compared"),
                "different block decision",
            )
            if key == "global_joint" and fail:
                require(
                    low - 1e-8 <= profiled[key] <= value <= high + 1e-8,
                    "joint enclosure",
                )
            else:
                check(key, low, value, 1e-8)
                check(key, high, value, 1e-8)
            if key != "global_joint":
                require((value > LIMITS[key]) == fail, f"{key} budget")
            if key not in ("ladder", "global_joint"):
                same = {k: v for k, v in measures.items() if k.startswith("chi2")}
                require(
                    same and (value, same) == other.setdefault(key, (value, same)),
                    f"{key} changed",
                )
        print(
            f"{name} eight cuts, joint diagnostic {full['global_joint']:.9f} at zero age shift"
        )
    require(len(other) == 7, "missing unchanged block")
    print("Unchanged", ", ".join(f"{k} {v:.9f}" for k, (v, _) in sorted(other.items())))
    print(
        f"Adaptive late-distance integration at this point gives shape {original['sn_shape']:.9f}"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("plumb", "std", "r22", "pp", "work"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    inputs = Inputs(args.std.resolve())
    run = Replay(args.plumb.resolve(), args.work.resolve(), args.replay, inputs=inputs)
    if not args.replay:
        run.work.mkdir(parents=True, exist_ok=False)
    for root, pin in [(HERE, LOCK), (PRIMARY, PRIMARY_LOCK)]:
        require(sha(root / "plumb.lock") == pin, "changed study lock")
        run.run(root, "lock", "--check", ".")
    discovery(run)
    data = read(args.r22, args.pp)
    f = fit(data)
    cal = calibrate(data)
    z = analyze(data, f, cal)
    project.check_input(data, f, cal, z)
    report(data, f, cal, z)
    verify_rows(run, data, f, cal)
    verify_projections(run, cal, z)
    verify_primary(run, inputs, cal, z)


if __name__ == "__main__":
    main()
