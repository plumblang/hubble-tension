import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from subprocess import CompletedProcess
from tempfile import TemporaryDirectory
from threading import Event
from unittest.mock import patch

import triage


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
                "audit_summary": {"status": status, "next_action": "escalate_tier"},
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
            {"uncovered": 0}, "not_contradicted", {"global_joint": self.compared},
        )

        self.assertEqual(row["joint_excluded"], [])
        self.assertEqual(cells["Joint excluded"], "—")

    def test_joint_exclusion_without_blocked_blocks(self):
        row, cells = self.build_index(
            {"uncovered": 0, "joint_excluded": [f"{triage.PRIMARY}::sn_shape"]},
            "uncovered",
            {
                "sn_shape": self.compared,
                "global_joint": {**self.compared, "measures": {"joint.excluded": "overlap"}},
            },
        )

        self.assertEqual(row["status"], "uncovered")
        self.assertEqual(row["joint_excluded"], ["sn_shape"])
        self.assertEqual(row["blocked_blocks"], [])
        self.assertEqual(cells["Joint excluded"], "sn_shape")
        self.assertEqual(cells["Blocked blocks"], "—")

    def test_blocked_excluded_and_conflicting_blocks(self):
        row, cells = self.build_index(
            {"uncovered": 1, "joint_excluded": [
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
            with patch.object(triage.subprocess, "run", return_value=CompletedProcess(cmd, 2, stderr="")) as run:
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
            failure = CompletedProcess(cmd, 3, stderr="cannot write output\n")
            with patch.object(triage.subprocess, "run", return_value=failure):
                with self.assertRaisesRegex(ValueError, "example: Plumb audit exited 3\\ncannot write output"):
                    triage.run_audit(cmd, Path(tmp), "example")


class CampaignTest(unittest.TestCase):
    def test_parallel_completion_order_does_not_change_indexes_or_control_lineage(self):
        control = triage.AuditCase("primary_box", triage.PRIMARY, "baseline")
        first = triage.AuditCase("primary_box", triage.PRIMARY, "test")
        second = triage.AuditCase("primary_witness", triage.PRIMARY, "test")
        cases = {"baseline": [control], "early_dark_energy": [first, second], "extra_radiation": [first]}
        findings = {"scope::early": {
            "disposition": {"outcome": {"outcome": "conflict"}},
            "observed": [{
                "name": "cmb",
                "symbol": "std.cosmology.cmb.early_lcdm.planck_pr4_camspec_compressed",
                "lineage": {"tags": ["benchmark.planck_pr4_camspec_ttteee"]},
            }],
        }}
        release_control = Event()

        def stub_audit(binary, folder, temporary, check, case):
            if folder.name == "early_dark_energy" and case == second:
                release_control.set()
            if folder.name == "baseline" and parallel:
                self.assertTrue(release_control.wait(timeout=5))
            return ({
                "case": case.name, "status": "contradicted", "cores": [],
                "baseline_core": [], "blocked_blocks": [], "conflicting_blocks": [],
                "joint_excluded": ["overlapping_block"],
                "receipt": "receipt.json", "chi2": "≥ 10.000",
            }, findings)

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            analyses = [root / "extra_radiation", root / "early_dark_energy"]
            with (
                patch.object(triage, "ROOT", root),
                patch.object(triage, "audit_cases", side_effect=lambda folder: cases[folder.name]),
                patch.object(triage, "audit", side_effect=stub_audit),
            ):
                parallel = False
                serial = triage.audit_campaign("plumb", analyses, root, False, jobs=1)
                triage.write_index(serial, check=False)
                release_control.clear()
                parallel = True
                concurrent = triage.audit_campaign("plumb", analyses, root, False, jobs=2)
                triage.write_index(concurrent, check=True)

        self.assertEqual(list(concurrent["analyses"]), ["early_dark_energy", "extra_radiation"])
        rows = concurrent["analyses"]["early_dark_energy"]
        self.assertEqual([row["case"] for row in rows], ["primary_box", "primary_witness"])
        lineage, = rows[1]["conflict_lineage"]
        self.assertEqual(lineage["control_relation"], "control_tension")
        self.assertEqual(lineage["fit_relation"], "shares_fit_inputs")


class JobsTest(unittest.TestCase):
    def test_jobs_must_be_positive(self):
        for option in ("--jobs=0", "-j-1"):
            with self.subTest(option=option):
                result = subprocess.run(
                    [sys.executable, triage.__file__, option], capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 2)
                self.assertIn("--jobs must be at least 1", result.stderr)


if __name__ == "__main__":
    unittest.main()
