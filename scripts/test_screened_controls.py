"""Cross-check the screened control against the ten released paired hosts."""

import json
import math
import os
import shutil
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from triage import ROOT, read_json, run_audit


ANALYSIS = Path("analyses/screened_fifth_force")


def host_score(rows, rho, x):
    # Independent least-squares reduction. The two anchor zero points add a
    # rank-one mode. A freely fitted common shift absorbs it entirely.
    values = []
    for row in rows:
        a = float(row["sigma_ceph_h0dn_host"])
        b = float(row["sigma_trgb_host"])
        variance = a * a + b * b - 2 * rho * a * b
        observed = float(row["mu_ceph_r24_printed"]) - 0.001 - float(row["mu_trgb_f115w"])
        values.append((observed, 1 / variance))
    precision = sum(w for _, w in values)
    mean = sum(y * w for y, w in values) / precision
    scatter = sum(w * (y - mean) ** 2 for y, w in values)
    if x is None:
        return scatter
    cepheid = 11.25 * math.log10(1 + x)
    tip = 2.5 * math.log10((1 - 0.04663 * (1 + x) ** 8.389) / (1 - 0.04663))
    return scatter + (mean - (tip - cepheid)) ** 2 / (1 / precision + 2 * 0.025**2)


class ScreenedControlsTest(unittest.TestCase):
    def setUp(self):
        binary = shutil.which(os.environ.get("PLUMB_BIN", "plumb"))
        if binary is None and "PLUMB_BIN" not in os.environ:
            self.skipTest("set PLUMB_BIN to the Plumb executable")
        self.assertIsNotNone(binary, "PLUMB_BIN does not name an executable")
        self.binary = str(Path(binary).resolve())
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)

    def check(self, module):
        target = ANALYSIS / module
        receipt, _ = run_audit([self.binary, "check", str(target), "--locked"],
                               self.tmp / target.stem, target)
        body = receipt["body"]
        self.assertEqual(body["expectations"], dict.fromkeys(body["findings"], True))
        return body["findings"]

    def test_primary_omissions_and_parameter_reads(self):
        self.check("controls.plumb")
        subprocess.run(
            [sys.executable, str(ANALYSIS / "verify_controls.py"),
             str(self.tmp / "controls/receipt.json")],
            check=True, cwd=ROOT, stdout=subprocess.DEVNULL,
        )

    def paired_hosts(self):
        table = ROOT.with_name("plumb") / "std/data/cchp_r24_paired.table.json"
        if not table.is_file():
            self.skipTest("the independent calculation uses the sibling Plumb checkout")
        rows = [r["values"] for r in read_json(table)["rows"]]
        self.assertEqual(len(rows), 10)
        return rows

    def test_same_host_control_and_candidate_have_separate_passing_witnesses(self):
        rows = self.paired_hosts()
        for folder in (Path("baseline"), ANALYSIS):
            with self.subTest(folder=folder):
                body = read_json(ROOT / folder / "receipts/same_host/receipt.json")["body"]
                self.assertEqual(body["audit_summary"]["status"], "consistent")
                host = body["findings"]["std.cosmology.same_host::paired_hosts"]["measures"]
                x = 0 if folder != ANALYSIS else float(Fraction(host["witness.x"]))
                upper = float(Fraction(host["chi2.hi"]))
                self.assertLessEqual(upper, 18)
                self.assertAlmostEqual(upper, host_score(rows, 0, x), delta=1e-9)

    def test_unjustified_h0dn_transfer_counts_against_the_companion_price(self):
        body = read_json(ROOT / ANALYSIS / "receipts/h0dn/receipt.json")["body"]
        summary = body["audit_summary"]
        self.assertEqual(summary["status"], "incomplete")
        self.assertEqual(summary["complexity"]["price"], 13)
        self.assertEqual(summary["study_admission"]["status"], "rejected")
        self.assertIn(("price", 12, 13), {
            (limit["metric"], limit["maximum"], limit["actual"])
            for limit in summary["study_admission"]["limits"]
        })
        missing, = (g["missing_premises"] for g in body["open_goals"] if g["kind"] == "broken_premise")
        self.assertCountEqual(missing, ["regime.h0dn_flow_cosmography", "stat.h0dn_gls", "stat.h0dn_range_projection"])

    def test_correlation_sensitivity(self):
        findings = self.check("host_covariance.plumb")
        rows = self.paired_hosts()
        submitted = float(read_json(ROOT / ANALYSIS / "witness.json")["x"])
        controls = {
            "published_independence": (0, submitted),
            "alternative_half": (0.5, 0.020),
            "offset_at_limit": (0.77558, None),
            "no_common_offset": (0.77559, None),
        }
        for suffix, rho in (("below", 0.40719), ("above", 0.40720), ("half", 0.5)):
            controls[f"null_{suffix}"] = (rho, 0)
            controls[f"screened_{suffix}"] = (rho, submitted)
        self.assertEqual(set(findings), set(controls) | {"common_offset_range"})
        for name, (rho, x) in controls.items():
            with self.subTest(control=name):
                score = host_score(rows, rho, x)
                for key in ("lo", "hi"):
                    bound = Fraction(findings[name]["measures"]["chi2_min"][key])
                    self.assertAlmostEqual(float(bound), score, delta=1e-9)

    def test_alternate_primary_changes_only_enhancement(self):
        point = read_json(ROOT / ANALYSIS / "witness.json")
        point["x"] = "0.020"
        fixed = self.tmp / "fixed.json"
        fixed.write_text(json.dumps(point))
        scope = "std.cosmology.expansion"
        command = [self.binary, "audit", str(ANALYSIS / "candidate.plumb"), "--locked",
                   "--theory", "screened_fifth_force", "--scope", scope, "--fix", str(fixed)]
        receipt, _ = run_audit(command, self.tmp / "alternate", ANALYSIS)
        body = receipt["body"]
        self.assertEqual(body["audit_summary"]["tested_domain"]["fixed"], point)
        self.assertEqual(body["audit_summary"]["status"], "accommodation")
        joint = body["findings"][f"{scope}::global_joint"]
        self.assertEqual(joint["disposition"]["outcome"]["outcome"], "compared")
        self.assertEqual(Fraction(joint["measures"]["witness.x"]), Fraction(1, 50))
        self.assertEqual(len(body["findings"]), 9)
