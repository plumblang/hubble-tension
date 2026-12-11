"""Reproduce the two fixed-rate D/H comparisons and their sample controls."""

import os
import shutil
import subprocess
import unittest
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from triage import ROOT, read_json


STUDY = Path("research/bbn_rates")


class AbsorberSamplesTest(unittest.TestCase):
    def test_locked_controls_and_seven_sightlines(self):
        binary = shutil.which(os.environ.get("PLUMB_BIN", "plumb"))
        if binary is None and "PLUMB_BIN" not in os.environ:
            self.skipTest("set PLUMB_BIN to the Plumb executable")
        self.assertIsNotNone(binary)
        with TemporaryDirectory() as folder:
            out = Path(folder) / "check"
            subprocess.run(
                [str(Path(binary).resolve()), "check", STUDY / "absorber_samples.plumb",
                 "--locked", "--out", out],
                cwd=ROOT, check=True, stdout=subprocess.PIPE, timeout=90,
            )
            body = read_json(out / "receipt.json")["body"]
        pinned = read_json(ROOT / STUDY / "receipts/absorber_samples/receipt.json")
        self.assertEqual(body, pinned["body"])
        findings = body["findings"]
        self.assertEqual(body["expectations"], dict.fromkeys(findings, True))
        self.assertEqual(len(findings), 16)
        self.assertEqual(findings["seven_reuse"]["disposition"]["reason"],
                         "unknown_dataset_dependence")
        for name, seven, single in (("poulin", 9.8508003, 0.3452533),
                                    ("cold", 14.6901820, 0.1081356)):
            self.assertEqual(findings[name + "_omissions"]["measures"]["enclosure.certified_boxes"], "7")
            for sample, score in (("seven_", seven), ("j1332_", single)):
                measures = findings[sample + name]["measures"]
                for key in ("chi2.lo", "chi2.hi"):
                    self.assertAlmostEqual(float(Fraction(measures[key])), score, delta=5e-8)
        varied = Fraction(findings["varied_rates_cold"]["measures"]["chi2"])
        self.assertEqual(varied, ((Fraction("0.02296635") - Fraction("0.02233")) / Fraction("0.00036"))**2)
        for claim in ("cold_all_correlations", "poulin_small_correlation", "poulin_large_correlation"):
            self.assertIn("stat.j1332_covariance_sensitivity", findings[claim]["assumptions"]["assumptions"])
            self.assertNotIn("stat.independent_j1332_profile", findings[claim]["assumptions"]["assumptions"])


if __name__ == "__main__":
    unittest.main()
