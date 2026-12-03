import tempfile
import unittest
from pathlib import Path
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
