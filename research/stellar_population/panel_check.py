"""Reconstruct, verify and replay a retrospective 515-star design. No outcomes accepted."""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess

import central_check as old
from panel_forecasts import verify_predictions, verify_study
from panel_information import information
from panel_rows import build, require
from panel_selection import SHARES, example, sensitivity

HERE = Path(__file__).resolve().parent
PANEL = HERE / "panel"
LOCK = "ecb6af0f4117c7dd897ec3cb2cb13cd07950600fad891c8334135bf5b0be6f4d"
CHECKS = {
    "checks": (
        {"membership", "common_cancels", "field_response", "fixed_signal"},
        "step_separates_at_three_mmag",
        "empty_host",
    ),
    "masks": (
        {
            "nominal_membership",
            "entering_star",
            "printed_margin",
            "same_ids",
            "nominal_loading",
            "matched_loading",
        },
        "count_identifies_gravity",
        "unidentified_limit",
    ),
}
STUDIES = {
    "study": ("field_shift", "0", "0.010", "precision_shortfall"),
    "calibration": ("field_shift", "0.003", "0.010", "indistinguishable_pair"),
    "uniform": ("common_shift", "0.003", "0.010", "sufficient"),
    "precision": ("field_shift", "0", "0.0003", "sufficient"),
}


def sources(data):
    for name in ("central.plumb", "law.plumb"):
        yield name, (old.WORKSPACE / name).read_bytes()
    for path in sorted(PANEL.glob("*.plumb.in")):
        if path.name != "study.plumb.in":
            yield path.stem, path.read_bytes()
    template = (PANEL / "study.plumb.in").read_text()
    for name, (rival, bias, sigma, _) in STUDIES.items():
        text = template.replace("null field_shift", "null " + rival)
        text = text.replace("    bias 0\n", f"    bias {bias}\n")
        text = text.replace("sigma 0.010 repeats", f"sigma {sigma} repeats")
        yield name + ".plumb", text.encode()
    for name, content in data.raw():
        yield "data/" + name, content


def output(path, content, replay):
    if not replay:
        with path.open("xb") as stream:
            stream.write(content)
    require(path.read_bytes() == content, f"changed bytes in {path}")


def stage(work, data, replay):
    if not replay:
        (work / "data").mkdir(parents=True)
    old.inj.checked(PANEL / "reviewed.lock", LOCK)
    output(work / "plumb.lock", (PANEL / "reviewed.lock").read_bytes(), replay)
    for name, content in sources(data):
        output(work / name, content, replay)


def claims(name, body):
    good, conflict, refused = CHECKS[name]
    expected = good | {conflict, refused}
    require(
        body["expectations"] == dict.fromkeys(expected, True)
        and set(body["findings"]) == expected,
        f"wrong checks in {name}",
    )
    for key, item in body["findings"].items():
        result = item["disposition"]
        if key == refused:
            require(
                result["disposition"] == "blocked"
                and result["reason"] == "domain_violation",
                f"expected domain refusal in {key}",
            )
        else:
            outcome = result["outcome"]
            if key == conflict:
                require(
                    outcome["outcome"] == "conflict"
                    and outcome["kind"] == "certified_enclosure",
                    f"missing certified conflict in {key}",
                )
            else:
                require(outcome["outcome"] == "conditional_result", f"failed {key}")


class Run:
    def __init__(self, binary, std, work, replay, *, lock=LOCK):
        self.lock = lock
        self.binary, self.std, self.work, self.replay = binary, std, work, replay
        self.source = work / "source"
        self.compiler = old.digest(binary)
        self.standard = old.digest(std / "lock.json")

    def execute(self, *args, local_std=True):
        cmd = [self.binary, "--offline", *args]
        if local_std:
            cmd.extend(["--std", self.std])
        result = subprocess.run(cmd, cwd=self.source, capture_output=True, timeout=300)
        if result.returncode:
            raise RuntimeError((result.stderr or result.stdout)[:2000].decode())
        return result.stdout

    def receipt(self, folder, target):
        if self.replay:
            self.execute("replay", folder, "--target", target)
        receipt = old.read(folder / "receipt.json")
        env = receipt["envelope"]
        require(
            env["execution"]["state"] == "completed"
            and env["target"] == target
            and env["compiler_sha256"] == self.compiler
            and env["workspace_lock_sha256"] == self.lock
            and env["std_lock_sha256"] == self.standard,
            "wrong build, lock or receipt target",
        )
        return receipt["body"]

    def check(self, name):
        folder, target = self.work / name, name + ".plumb"
        if not self.replay:
            self.execute("check", target, "--no-cache", "--locked", "--out", folder)
        body = self.receipt(folder, target)
        require(all(body["expectations"].values()), f"failed {name}")
        if name in CHECKS:
            claims(name, body)
        return body["findings"]

    def forecast(self, name):
        path = self.work / name
        args = [
            "forecast",
            "models.plumb",
            "--study",
            name + ".plumb",
            "--locked",
            "--no-cache",
            "--json",
        ]
        if self.replay:
            args.extend(["--verify", (path / "commitment.sha256").read_text().strip()])
        else:
            args.extend(["--out", path])
        computed = json.loads(self.execute(*args), object_pairs_hook=old.unique)
        stored = old.read(path / "forecast.json")
        require(
            not stored["verified"]
            and computed == {**stored, "verified": self.replay}
            and stored["commitment_sha256"]
            == (path / "commitment.sha256").read_text().strip(),
            "changed forecast",
        )
        sources = path / "sources"
        for module in self.source.glob("*.plumb"):
            label = "candidate" if module.stem == "models" else "library." + module.stem
            output(sources / (label + ".plumb.txt"), module.read_bytes(), True)
        output(
            sources / "study.plumb.txt",
            (self.source / (name + ".plumb")).read_bytes(),
            True,
        )
        for role in ("null", "alternative"):
            name_in_plan = stored["design"]["forecast"][role]
            body = self.receipt(path / role, "models.plumb")
            theory = stored["coverage"]["theories"][name_in_plan]
            require(
                all(v == theory[k] for k, v in body.items()),
                "saved forecast receipt mismatch",
            )
        return stored

    def report(self, name, *args):
        raw = self.execute(*args, "--locked", "--no-cache", "--json")
        output(self.work / (name + ".json"), raw, self.replay)
        return json.loads(raw, object_pairs_hook=old.unique)

    def missing(self):
        goals = self.report(
            "goals",
            "goals",
            "models.plumb",
            "--scope",
            "missing_selection",
            "--theory",
            "physical",
        )
        require(
            goals["status"] == "incomplete" and len(goals["open_goals"]) == 1,
            "unknown selection must be incomplete",
        )
        g = goals["open_goals"][0]
        require(
            g["kind"] == "missing_response"
            and g["role"] == "prospective.unknown"
            and g["expected_unit"] == "mag"
            and g["resolution_paths"][0]["response_kind"] == "measurement"
            and g["resolution_paths"][0]["inputs"]
            == ["panel.star", "panel.discovery_magnitude", "panel.depth"],
            "missing estimator question",
        )
        f = self.report(
            "unknown",
            "coverage",
            "models.plumb",
            "--scope",
            "followup",
            "--theory",
            "physical",
            "--theory",
            "field_shift",
            "--forecast",
            "prospective.unknown",
        )["forecast"]
        require(
            f["comparison"]["result"] == "unresolved"
            and not f["predictions"]
            and set(f["unavailable"]) == {"physical", "field_shift"}
            and all("no prediction" in s for s in f["unavailable"].values()),
            "invented selection",
        )

    def detections(self, trial, history):
        for rival, offset, mask in (
            ("same_depth", trial.calibration, trial.before),
            ("deeper", trial.matched, trial.after),
        ):
            for role, expected in (
                (
                    "detected",
                    {
                        "brightening": float(SHARES @ trial.physical),
                        rival: float(SHARES @ offset),
                    },
                ),
                (
                    "count",
                    {
                        "brightening": F(int(trial.after.sum())),
                        rival: F(int(mask.sum())),
                    },
                ),
            ):
                coverage = self.report(
                    rival + "_" + role,
                    "coverage",
                    "detection.plumb",
                    "--scope",
                    "followup",
                    "--theory",
                    "brightening",
                    "--theory",
                    rival,
                    "--forecast",
                    "prospective." + role,
                )
                comparison = verify_predictions(coverage, history, role, expected)
                gap = expected["brightening"] - expected[rival]
                if gap == 0:
                    require(
                        comparison["result"] == "overlap"
                        and comparison["value"] == "512",
                        "common count not found",
                    )
                else:
                    require(
                        comparison["result"] == "separated"
                        and comparison["higher"]
                        == ("brightening" if gap > 0 else rival)
                        and abs(float(F(comparison["gap_lower"])) - abs(gap)) < 1e-13,
                        "selected gap",
                    )
                print(f"{rival} {role}: physical minus calibration {float(gap):.12g}")


def run(binary, r22, pp, std, work, replay):
    require(
        __debug__, "use Python without optimization to retain upstream input checks"
    )
    if not replay:
        work.mkdir(parents=True)
    experiment = Run(binary, std, work, replay)
    data = build(r22, pp)
    stage(experiment.source, data, replay)
    experiment.execute("lock", "--check", ".")
    experiment.execute("validate", ".", local_std=False)
    print("Historical development checks")
    old.run(binary, r22, pp, std, work / "history", replay)
    history = {
        name: old.read(work / "history" / (name + "_primary") / "receipt.json")["body"]
        for name in ("stellar", "step_calibration", "uniform")
    }
    print("Retrospective eleven-host design")
    for name in CHECKS:
        experiment.check(name)
    for name, scenario in STUDIES.items():
        verify_study(experiment.forecast(name), history, data, scenario)
    trial = example(data)
    experiment.detections(trial, history)
    experiment.missing()
    info = information(data, trial, experiment.check("information"))
    output(work / "host_offsets.csv", info.encode(), replay)
    output(work / "depth_scan.csv", sensitivity(data).encode(), replay)
    print("Development replay complete. No independent outcomes supplied.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    parser.add_argument(
        "work",
        type=Path,
        help="New output directory, or the existing run with --replay",
    )
    parser.add_argument("--plumb", type=Path, required=True)
    parser.add_argument("--std", type=Path, default=HERE.parents[2] / "plumb/std")
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    run(
        args.plumb.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.std.resolve(),
        args.work.resolve(),
        args.replay,
    )
