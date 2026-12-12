import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
from unittest.mock import patch

import triage


class ArchiveTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.old = Path(temporary.name) / "old"
        self.new = Path(temporary.name) / "new"
        self.old.mkdir()
        self.new.mkdir()
        self.original = self.old / "report.md"
        self.updated = self.new / "report.md"
        self.original.write_bytes(b"# Check\n- Attempt: `original`\nEvidence\n")
        self.updated.write_bytes(b"# Check\n- Attempt: `current`\nEvidence\n")
        self.receipt = {"envelope": {"attempt_id": "current"}}
        self.diff = {
            "old_attempt_id": "original", "new_attempt_id": "current",
            "same_body": True, "scientific": [], "policy": [],
            "provenance": [{"path": "/envelope/compiler_sha256"}],
            "packaging": [{"path": "/envelope/timestamp_utc"},
                          {"path": "/envelope/certificate_memo_hits"}],
        }

    def check(self):
        with patch.object(triage, "query", return_value=self.diff) as query:
            triage.record_receipt(self.new, self.old, self.receipt, True, binary="plumb")
            query.assert_called_once_with("plumb", "diff",
                                         self.old.resolve() / "receipt.json",
                                         self.new.resolve() / "receipt.json")

    def test_only_the_validated_binary_and_its_attempt_can_vary(self):
        self.check()
        for path in ["build_id", "inputs_sha256", "ir_sha256", "workspace_lock_sha256",
                     "body_sha256", "target", "predecessor_attempt_id"]:
            with self.subTest(path=path):
                self.diff["provenance"].append({"path": f"/envelope/{path}"})
                with self.assertRaisesRegex(ValueError, "receipt mismatch"):
                    self.check()
                self.diff["provenance"].pop()
        self.diff["provenance"].clear()
        with self.assertRaisesRegex(ValueError, "receipt mismatch"):
            self.check()

    def test_scientific_evidence_and_policy_must_match(self):
        for key in ["scientific", "policy"]:
            self.diff[key].append({"path": "/body/audit_summary"})
            with self.assertRaisesRegex(ValueError, "receipt mismatch"):
                self.check()
            self.diff[key].clear()
        self.diff["same_body"] = False
        with self.assertRaisesRegex(ValueError, "receipt mismatch"):
            self.check()

    def test_report_and_attempt_must_match_exactly(self):
        for data in [b"\n- Attempt: `original`\nEvidence\n",
                     b"# Check\n- Attempt: `forged`\nEvidence\n",
                     b"# Check\n- Attempt: `current`\nEvidence!\n",
                     b"# Check\n- Attempt: `current`\n- Attempt: `current`\nEvidence\n"]:
            self.updated.write_bytes(data)
            with self.assertRaisesRegex(ValueError, "report mismatch"):
                self.check()
        self.receipt["envelope"]["attempt_id"] = "stale"
        with self.assertRaisesRegex(ValueError, "receipt mismatch"):
            self.check()


class DragPointTest(unittest.TestCase):
    def receipt(self, case):
        folder = triage.ROOT / "research/boltzmann_points/receipts" / case.theory
        return triage.read_json(folder / "receipt.json")

    def test_published_drag_intervals_and_template_conditioning(self):
        for case in triage.CLASS_POINTS:
            with self.subTest(theory=case.theory):
                record = self.receipt(case)
                finding = triage.check_drag_point(record, case)
                self.assertIn("numeric.gl8_quadrature", finding["assumptions"]["assumptions"])
                self.assertIn("regime.template_near_fiducial", finding["assumptions"]["assumptions"])
                self.assertEqual(record["envelope"]["target"], f"analyses/{case.entry}")

    def test_published_rounding_cannot_exhaust_the_declared_allowance(self):
        case = triage.CLASS_POINTS[0]
        record = self.receipt(case)
        ruler = record["body"]["backend_point"]["quantities"]["ruler"]
        # The point centres fit inside 0.012 Mpc. The paper rounds to 0.01 Mpc.
        ruler["declared_error"] = "0.012"
        with self.assertRaisesRegex(ValueError, "drag allowance"):
            triage.check_drag_point(record, case)

    def test_wrong_solver_or_campaign_verdict_refused(self):
        case = triage.CLASS_POINTS[1]
        for extra in ({"backend": "class_ede"}, {"executable_sha256": "0" * 64}):
            record = self.receipt(case)
            record["body"]["backend_point"].update(extra)
            with self.assertRaises(ValueError):
                triage.check_drag_point(record, case)
        record = self.receipt(case)
        record["body"]["audit_summary"] = {"status": "consistent"}
        with self.assertRaises(ValueError):
            triage.check_drag_point(record, case)


class JointExclusionTest(unittest.TestCase):
    compared = {
        "disposition": {
            "disposition": "evaluated",
            "outcome": {"outcome": "compared", "record": {"metric": "chi2.hi", "value": "2"}},
        },
    }

    def build_index(self, coverage, status, findings):
        receipt = {
            "envelope": {"body_sha256": "fixture"},
            "body": {
                "audit_summary": {
                    "status": status, "next_action": "escalate_tier",
                    "empirical": "conflict" if status == "contradicted" else "undetermined",
                    "coverage": "incomplete" if coverage.get("incomplete") else "complete",
                    "tested_domain": {"kind": "declared_domain"},
                    "study_admission": {"status": "rejected", "limits": []},
                    "predictive_surplus": {"status": "not_assessed"},
                    "unused_parameters": [], "non_identifiable": {},
                },
                "axiom_summary": {"counts": {"open_premises": 2}},
                "coverage": coverage,
                "findings": {
                    f"{triage.PRIMARY}::{name}": finding for name, finding in findings.items()
                },
            },
        }
        with tempfile.TemporaryDirectory() as directory, patch.object(triage, "ROOT", Path(directory)):
            stored = triage.ROOT / "baseline" / "receipts" / "primary_box"
            row = triage.summarize(receipt, stored, "primary_box", triage.PRIMARY, "baseline_lcdm")
            row.update(fit_source=None, fit_id=None, conflict_lineage=[])
            report = {"baseline": [row], "analyses": {}}
            triage.write_index(report, check=False)
            triage.write_index(report, check=True)
            self.assertEqual(triage.read_json(triage.ROOT / "triage_report.json"), report)
            header, _, data = [
                line.strip("|").split("|")
                for line in (triage.ROOT / "triage_report.md").read_text().splitlines()
                if line.startswith("|")
            ]
            cells = {label.strip(): value.strip() for label, value in zip(header, data, strict=True)}
        return row, cells

    def test_receipt_without_joint_exclusions(self):
        row, cells = self.build_index(
            {"incomplete": 0}, "consistent", {"global_joint": self.compared},
        )

        self.assertEqual(row["joint_excluded"], [])
        self.assertEqual(cells["Joint excluded"], "—")

    def test_joint_exclusion_without_blocked_blocks(self):
        row, cells = self.build_index(
            {"incomplete": 0, "joint_excluded": [f"{triage.PRIMARY}::sn_shape"]},
            "incomplete",
            {
                "sn_shape": self.compared,
                "global_joint": {**self.compared, "measures": {"joint.excluded": "overlap"}},
            },
        )

        self.assertEqual(row["status"], "incomplete")
        self.assertEqual(row["joint_excluded"], ["sn_shape"])
        self.assertEqual(row["blocked_blocks"], [])
        self.assertEqual(cells["Joint excluded"], "sn_shape")
        self.assertEqual(cells["Blocked blocks"], "—")

    def test_blocked_excluded_and_conflicting_blocks(self):
        row, cells = self.build_index(
            {"incomplete": 1, "joint_excluded": [
                f"{triage.PRIMARY}::sn_shape", f"{triage.PRIMARY}::bao_desi_dr2",
            ]},
            "contradicted",
            {
                "shoes_mb": {"disposition": {"disposition": "blocked"}},
                "bao_desi_dr2": self.compared,
                "cmb": {"disposition": {"disposition": "evaluated", "outcome": {"outcome": "conflict"}}},
                "sn_shape": self.compared,
                "global_joint": self.compared,
            },
        )

        self.assertEqual(row["joint_excluded"], ["sn_shape", "bao_desi_dr2"])
        self.assertEqual(row["blocked_blocks"], ["shoes_mb"])
        self.assertEqual(row["conflicting_blocks"], ["cmb"])
        self.assertEqual(cells["Joint excluded"], "sn_shape, bao_desi_dr2")
        self.assertEqual(cells["Blocked blocks"], "shoes_mb")
        self.assertEqual(cells["Conflicting blocks"], "cmb")


    def test_singleton_lower_bounds_are_rounded_down_and_kept_separate(self):
        conflict = {
            "disposition": {"disposition": "evaluated", "outcome": {
                "outcome": "conflict", "kind": "certified_enclosure", "method": "statistical_comparison",
            }},
            "observed": [{"name": "bao"}],
            "measures": {"chi2_min": {"lo": "253229/10000", "hi": "100"}},
        }
        shape = {**conflict, "observed": [{"name": "sn"}], "measures": {"chi2": {"lo": "301/10", "hi": "40"}}}
        row, cells = self.build_index({}, "contradicted", {"shape": shape, "bao": conflict})
        self.assertEqual(row["chi2"], "bao ≥ 25.322, sn ≥ 30.100")
        self.assertEqual(cells["χ² certificate on evaluated observations"], row["chi2"])
        multi = {**conflict, "observed": conflict["observed"] + shape["observed"]}
        row, _ = self.build_index({}, "contradicted", {"bao": multi, "global_joint": conflict})
        self.assertEqual(row["chi2"], "conflict")
        joint = {**multi, "measures": {"conditional.observed": "sn", "conditional.chi2.lo": "101/3"}}
        row, _ = self.build_index({}, "contradicted", {"bao": conflict, "global_joint": joint})
        self.assertEqual(row["chi2"], "sn ≥ 33.666 (given the other core budgets)")

    def test_exact_outward_rounding_and_independent_admission(self):
        compared = {"disposition": {"disposition": "evaluated", "outcome": {
            "outcome": "compared", "record": {"metric": "chi2", "value": {"lo": "1/3", "hi": "2/3"}},
        }}}
        self.assertEqual(triage.chi2(compared), "[0.333, 0.667]")
        row, cells = self.build_index({"incomplete": 1}, "contradicted", {"control": compared})
        self.assertEqual(cells["Evidence / coverage"], "conflict / incomplete")
        self.assertEqual(cells["Admission"], "rejected")
        self.assertEqual(row["open_premises"], 2)

    def test_outside_conflicts_group_repeated_observations_only_within_the_same_fit(self):
        def case(name, fit, symbols, outside):
            return {"case": name, "status": "contradicted", "receipt": f"{name}/receipt.json",
                    "fit_id": fit, "fit_source": f"https://example.org/{fit}",
                    "conflict_lineage": [{"observations": symbols, "unrelated_to_fit_and_control": outside}]}

        one = case("primary", "one", ["x.a", "x.b"], True)
        repeat = case("swap", "one", ["x.b", "x.a"], True)
        other = case("second", "two", ["x.a", "x.b"], True)
        missing = case("unknown", "one", ["x.c"], None)
        shared = case("shared", "one", ["x.c"], False)
        self.assertEqual(triage.outside_conflicts({"model": [missing, shared]}), [])
        groups = triage.outside_conflicts({"model": [one, repeat, other, missing, shared]})
        self.assertEqual(groups, triage.outside_conflicts({"model": [other, repeat, one]}))
        lines = [line for line in groups if line.startswith("| `")]
        self.assertEqual(len(lines), 2)
        self.assertIn("[model/primary]", lines[0])
        self.assertIn("[model/swap]", lines[0])
        self.assertIn("[model/second]", lines[1])


class RunAuditTest(unittest.TestCase):
    def test_static_refusal_reports_code_and_source_position(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "diagnostics.json").write_text(json.dumps({
                "status": "error",
                "exit_code": 2,
                "message": "check failed",
                "diagnostics": [
                    {
                        "file": "analyses/example/candidate.plumb",
                        "line": 4,
                        "column": 9,
                        "code": "P0342",
                        "message": "forbidden candidate item",
                    },
                    {"message": "additional diagnostic without a source position"},
                ],
            }))
            cmd = ["plumb", "audit", "candidate.plumb"]
            with patch.object(triage, "run_process", return_value=(2, "", 0.0)) as run:
                with self.assertRaisesRegex(
                    ValueError,
                    "example primary_box: Plumb audit exited 2\\n"
                    "analyses/example/candidate.plumb:4:9 P0342: forbidden candidate item\\n"
                    "additional diagnostic without a source position",
                ):
                    triage.run_audit(cmd, out, "example primary_box")
            self.assertEqual(run.call_args.args[0], [*cmd, "--json", "--out", str(out)])

    def test_failure_without_structured_output_reports_stderr(self):
        with TemporaryDirectory() as tmp:
            cmd = ["plumb", "audit"]
            with patch.object(triage, "run_process", return_value=(3, "cannot write output\n", 0.0)):
                with self.assertRaisesRegex(ValueError, "example: Plumb audit exited 3\\ncannot write output"):
                    triage.run_audit(cmd, Path(tmp), "example")


FAKE_SERVE = """\
import json, os, sys
for number, line in enumerate(sys.stdin):
    request = json.loads(line)
    params = request["params"]
    target = params["target"]
    print(f"request {number}: {target}", file=sys.stderr, flush=True)
    if target == "crash":
        sys.exit(1)
    if target == "garbled":
        print("{not json", flush=True)
        continue
    if target == "wrong_id":
        print(json.dumps({"id": -1, "exit_code": 0}), flush=True)
        continue
    if target == "protocol":
        print(json.dumps({"id": request["id"], "error": {"code": "invalid_params", "message": "bad"}}), flush=True)
        continue
    os.makedirs(params["out"], exist_ok=True)
    code = 2 if target == "refused" else 0
    if code:
        with open(os.path.join(params["out"], "diagnostics.json"), "w") as stream:
            json.dump({"message": "refused here", "diagnostics": []}, stream)
    else:
        with open(os.path.join(params["out"], "receipt.json"), "w") as stream:
            json.dump({"target": target, "theory": params["theory"], "worker": os.getpid()}, stream)
    print(json.dumps({"id": request["id"], "exit_code": code, "modules": {"reused": number},
                      "artifacts": {"reused": 1}}), flush=True)
"""


class ServePoolTest(unittest.TestCase):
    def pool(self, tmp, jobs=1):
        binary = Path(tmp) / "plumb"
        binary.write_text(f"#!{sys.executable}\n{FAKE_SERVE}")
        binary.chmod(0o755)
        return triage.ServePool(str(binary), jobs, None, Path(tmp) / "logs")

    def test_requests_reuse_one_worker_and_count_reuse(self):
        with TemporaryDirectory() as tmp, self.pool(tmp) as pool:
            receipts = [pool({"target": f"t{i}", "theory": "m", "scope": "s"}, Path(tmp) / f"out{i}", "case")[0]
                        for i in range(3)]
            self.assertEqual(len({receipt["worker"] for receipt in receipts}), 1)
            self.assertEqual([receipt["target"] for receipt in receipts], ["t0", "t1", "t2"])
            self.assertEqual((pool.modules["reused"], pool.artifacts["reused"]), (3, 3))
        self.assertTrue(all(worker.process.returncode == 0 for worker in pool.workers))

    def test_refusal_reports_diagnostics(self):
        with TemporaryDirectory() as tmp, self.pool(tmp) as pool:
            with self.assertRaisesRegex(ValueError, "case: Plumb audit exited 2\nrefused here"):
                pool({"target": "refused", "theory": "m", "scope": "s"}, Path(tmp) / "out", "case")

    def test_broken_workers_fail_visibly_and_are_reaped(self):
        for target, message in [("crash", "stopped before answering[\\s\\S]*request 0: crash"),
                                ("garbled", "malformed response"),
                                ("wrong_id", "does not answer request 1"),
                                ("protocol", "invalid_params: bad")]:
            with self.subTest(target=target), TemporaryDirectory() as tmp:
                with self.pool(tmp, jobs=2) as pool:
                    with self.assertRaisesRegex(ValueError, message):
                        pool({"target": target, "theory": "m", "scope": "s"}, Path(tmp) / "out", "case")
                self.assertTrue(all(worker.process.poll() is not None for worker in pool.workers))
                with self.assertRaisesRegex(ValueError, "closed"):
                    pool({"target": "t", "theory": "m", "scope": "s"}, Path(tmp) / "out", "case")


class CampaignTest(unittest.TestCase):
    def test_parallel_completion_order_does_not_change_indexes_or_control_lineage(self):
        control = triage.AuditCase("primary_box", triage.PRIMARY, "baseline")
        first = triage.AuditCase("primary_box", triage.PRIMARY, "test")
        second = triage.AuditCase("primary_witness", triage.PRIMARY, "test")
        cases = {"baseline": [control], "early_dark_energy": [first, second], "extra_radiation": [first]}
        def stub_annotation(binary, row, case, run, control, study_digest):
            self.assertEqual(control.attempt, "baseline/primary_box")
            self.assertTrue(run.attempt.endswith(case.name))
            self.assertTrue(study_digest)
            row.update(fit_id="demo", fit_source="urn:demo", conflict_lineage=[{
                "observations": ["lab.cmb"], "unrelated_to_fit_and_control": False,
                "fit_relation": "shares_fit_inputs", "control_relation": "control_tension",
                "shared_families": ["planck"],
            }])

        release_control = Event()

        def stub_audit(runner, folder, temporary, check, case, binary):
            if folder.name == "early_dark_energy" and case == second:
                release_control.set()
            if folder.name == "baseline" and parallel:
                self.assertTrue(release_control.wait(timeout=5))
            return ({
                "case": case.name, "status": "contradicted", "cores": [],
                "empirical": "conflict", "coverage": "incomplete",
                "domain": "declared_domain",
                "study_admission": {"status": "not_applicable", "limits": []},
                "baseline_core": [], "blocked_blocks": [], "conflicting_blocks": [],
                "joint_excluded": ["overlapping_block"],
                "receipt": "receipt.json", "chi2": "≥ 10.000",
            }, triage.Run(temporary, f"{folder.name}/{case.name}"), {"kind": case.kind, "wall_seconds": 0.5, "cpu_seconds": 0.5})

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "study.plumb").write_text("study demo {}")
            registry = {root / name: entries for name, entries in cases.items()}
            with (
                patch.object(triage, "ROOT", root),
                patch.object(triage, "annotate", side_effect=stub_annotation),
                patch.object(triage, "audit", side_effect=stub_audit),
            ):
                parallel = False
                serial = triage.audit_campaign("plumb", registry, root, False, jobs=1, binary="plumb")
                triage.write_index(serial, check=False)
                release_control.clear()
                parallel = True
                concurrent = triage.audit_campaign("plumb", registry, root, False, jobs=2, binary="plumb")
                triage.write_index(concurrent, check=True)

        self.assertEqual(list(concurrent["analyses"]), ["early_dark_energy", "extra_radiation"])
        rows = concurrent["analyses"]["early_dark_energy"]
        self.assertEqual([row["case"] for row in rows], ["primary_box", "primary_witness"])
        lineage, = rows[1]["conflict_lineage"]
        self.assertEqual(lineage["control_relation"], "control_tension")
        self.assertEqual(lineage["fit_relation"], "shares_fit_inputs")


class LatencyTest(unittest.TestCase):
    def test_cold_campaign_keeps_prefetched_data_and_isolates_results(self):
        cache = {"PLUMB_CACHE_DIR": "/prefetched", "PLUMB_RESULT_CACHE_DIR": "/prior",
                 "PLUMB_OFFLINE": "1"}
        with patch.dict(os.environ, cache), TemporaryDirectory() as work:
            env = triage.campaign_environment(Path(work), warm=False)
            self.assertEqual(env["PLUMB_CACHE_DIR"], cache["PLUMB_CACHE_DIR"])
            self.assertEqual(env["PLUMB_OFFLINE"], "1")
            self.assertEqual(Path(env["PLUMB_RESULT_CACHE_DIR"]), Path(work) / "plumb-cache")
            self.assertIsNone(triage.campaign_environment(Path(work), warm=True))
            self.assertEqual(os.environ["PLUMB_RESULT_CACHE_DIR"], "/prior")

    def test_campaign_splits_point_and_box_audits(self):
        folders = [triage.ROOT / "baseline", *sorted(p for p in (triage.ROOT / "analyses").iterdir() if p.is_dir())]
        kinds = [case.kind for folder in folders for case in triage.audit_cases(folder)]
        self.assertEqual((kinds.count("point"), kinds.count("box")), (130, 134))

    @staticmethod
    def latency(cases):
        timings = {name: {"kind": kind, "wall_seconds": wall, "cpu_seconds": wall}
                   for name, (kind, wall) in cases.items()}
        return {"platform": "test", "jobs": 1, "median_wall_seconds": triage.medians(timings), "cases": timings}

    def test_recorded_tail_within_budget_passes(self):
        recorded = self.latency({"a/point": ("point", 0.4), "b/box": ("box", 2.0), "c/box": ("box", 2.0),
                                 "d/box": ("box", 2.0), "e/tail": ("box", 28.0)})
        measured = self.latency({"a/point": ("point", 0.7), "b/box": ("box", 5.9), "c/box": ("box", 2.0),
                                 "d/box": ("box", 2.0), "e/tail": ("box", 80.0)})
        self.assertEqual(triage.latency_failures(measured, recorded), ([], []))

    def test_gross_case_regression_fails(self):
        recorded = self.latency({"a/point": ("point", 0.4), "b/box": ("box", 2.0), "c/box": ("box", 28.0),
                                 "d/box": ("box", 1.0), "e/box": ("box", 1.0), "f/box": ("box", 1.0)})
        measured = self.latency({"a/point": ("point", 0.4), "b/box": ("box", 6.1), "c/box": ("box", 85.0),
                                 "d/box": ("box", 1.0), "e/box": ("box", 1.0), "f/box": ("box", 1.0)})
        failures, warnings = triage.latency_failures(measured, recorded)
        self.assertEqual(warnings, [])
        self.assertEqual(len(failures), 2)
        self.assertIn("b/box: 6.100 s exceeds 6.000 s", failures[0])
        self.assertIn("c/box: 85.000 s exceeds 84.000 s", failures[1])

    def test_median_over_target_warns_within_slack(self):
        recorded = self.latency({"a/point": ("point", 0.9), "b/point": ("point", 0.9), "c/box": ("box", 11.0)})
        measured = self.latency({"a/point": ("point", 1.2), "b/point": ("point", 1.2), "c/box": ("box", 11.0)})
        self.assertEqual(triage.latency_failures(measured, recorded), ([], [
            "point median 1.200 s exceeds the 1 s target", "box median 11.000 s exceeds the 10 s target",
        ]))

    def test_median_beyond_slack_fails(self):
        recorded = self.latency({"a/point": ("point", 1.4), "b/box": ("box", 1.0)})
        measured = self.latency({"a/point": ("point", 1.6), "b/box": ("box", 1.0)})
        self.assertEqual(triage.latency_failures(measured, recorded), (
            ["point median 1.600 s exceeds 1.5 times the 1 s target"], [],
        ))

    def test_uniform_slowdown_fails_on_relative_medians(self):
        cases = {f"{index}/box": ("box", 0.7) for index in range(5)}
        recorded = self.latency(cases)
        measured = self.latency({name: (kind, 2.9) for name, (kind, _) in cases.items()})
        self.assertEqual(triage.latency_failures(measured, recorded), (
            ["box median 2.900 s exceeds 2 times the recorded 0.700 s"], [],
        ))

    def test_changed_cases_fail(self):
        recorded = self.latency({"a/point": ("point", 0.4), "b/box": ("box", 1.0)})
        measured = self.latency({"a/point": ("point", 0.4), "d/box": ("box", 1.0)})
        self.assertEqual(triage.latency_failures(measured, recorded), (["latency cases differ: ['b/box', 'd/box']"], []))

    def test_recorded_latency_rejects_unknown_fields(self):
        report = {"baseline": [], "analyses": {}, "latency": self.latency({"a/point": ("point", 0.4)})}
        report["latency"]["cases"]["a/point"]["memory"] = 1
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "triage_report.json"
            path.write_text(json.dumps(report))
            with self.assertRaisesRegex(ValueError, "malformed latency record for a/point"):
                triage.recorded_latency(path)


class JobsTest(unittest.TestCase):
    def test_jobs_must_be_positive(self):
        for option in ("--jobs=0", "-j-1"):
            with self.subTest(option=option):
                result = subprocess.run(
                    [sys.executable, triage.__file__, option], capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertIn("--jobs must be at least 1", result.stderr)

    def test_serve_and_only_arguments(self):
        for options, message in [
            (["--serve", "--check"], "--serve with --check requires --warm"),
            (["--serve", "--rebudget"], "--serve and --only cannot record latencies"),
            (["--only", "baseline/primary_box", "--check", "--latency-out", "x"],
             "--serve and --only cannot record latencies"),
            (["--only", "baseline/nonexistent"], "unknown cases: ['baseline/nonexistent']"),
        ]:
            with self.subTest(options=options):
                result = subprocess.run(
                    [sys.executable, triage.__file__, "--plumb", os.environ.get("PLUMB_BIN", "plumb"), *options],
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertIn(message, result.stderr)


if __name__ == "__main__":
    unittest.main()
