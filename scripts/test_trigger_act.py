"""Check the Cold NEDE ACT receipt and the calibration bound independently."""

import csv
from fractions import Fraction as F
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

from triage import ROOT, read_json


CASE = Path("analyses/cold_nede")
SOURCE = CASE / "trigger_act.plumb"
PROFILES = ("base", "lens", "fine", "wide", "linear", "halofit")


def largest_projection(tt, te, ee):
    # The numerator is a quadratic in 1/P. Include any interior maximum.
    lo, hi = F(10, 11), F(10, 9)
    points = [lo, hi]
    if ee < 0 and lo < -te / (2 * ee) < hi:
        points.append(-te / (2 * ee))
    upper = max(tt + u * (te + u * ee) for u in points)
    return max(upper * 4, upper * F(4, 9))


class TriggerACTTest(unittest.TestCase):
    def test_locked_receipt(self):
        binary = shutil.which(os.environ.get("PLUMB_BIN", "plumb"))
        if binary is None and "PLUMB_BIN" not in os.environ:
            self.skipTest("set PLUMB_BIN to the Plumb executable")
        self.assertIsNotNone(binary)
        with TemporaryDirectory() as work:
            out = Path(work) / "check"
            subprocess.run(
                [str(Path(binary).resolve()), "check", SOURCE, "--locked", "--out", out],
                cwd=ROOT, check=True, stdout=subprocess.PIPE, timeout=180,
            )
            body = read_json(out / "receipt.json")["body"]
        pinned = read_json(ROOT / CASE / "controls/trigger_act/receipt.json")
        self.assertEqual(body, pinned["body"])
        findings = body["findings"]
        self.assertEqual(body["expectations"], dict.fromkeys(findings, True))
        self.assertEqual(len(findings), 16)
        self.assertEqual(findings["without_response"]["disposition"]["reason"],
                         "incompatible_conditioning")
        for model in ("recfast", "full"):
            for suffix, count in (("_calibrations", 4), ("_lensing_controls", 2)):
                f = findings[model + suffix]
                self.assertGreaterEqual(int(f["measures"]["enclosure.certified_boxes"]), count)
                self.assertEqual("regime.trigger_hmcode" in f["assumptions"]["assumptions"], count == 4)
        scores = {
            "cold_recfast": 172.65457410, "lcdm_recfast": 157.27870993,
            "cold_full": 170.92578652, "lcdm_full": 156.75654541,
            "simple_internal": 163.82591999, "simple_direct": 163.45156762,
        }
        for name, score in scores.items():
            f = findings[name]
            for key in ("chi2.lo", "chi2.hi"):
                self.assertAlmostEqual(float(F(f["measures"][key])), score, delta=5.1e-9)
            premises = f["assumptions"]["assumptions"]
            self.assertEqual("regime.trigger_matching" in premises, not name.startswith("lcdm_"))
            self.assertEqual("regime.trigger_simple" in premises, name.startswith("simple_"))
            self.assertEqual("regime.trigger_internal" in premises, name == "simple_internal")
            self.assertEqual("regime.trigger_direct" in premises,
                             name.endswith("_full") or name == "simple_direct")

    def test_exact_calibration_extrema(self):
        std = ROOT.with_name("plumb") / "std/data"
        if not std.is_dir():
            self.skipTest("the source comparison uses the sibling Plumb checkout")
        source = (ROOT / SOURCE).read_text()
        weights = re.search(r"def w =\s*\[([^]]+)\]", source)[1]
        w = [F(x.strip()) for x in weights.split(",") if x.strip()]
        self.assertEqual(len(w), 135)
        with (std / "act_dr6_cmbonly_bandpowers.csv").open() as stream:
            observed = list(csv.DictReader(stream))
        with (ROOT / CASE / "trigger_act.csv").open() as stream:
            table = csv.DictReader(stream)
            columns = [m + "_" + p for m in ("recfast", "full") for p in PROFILES]
            self.assertEqual(table.fieldnames, ["id", *columns, "simple_internal", "simple_direct",
                                                "full_internal", "lcdm_recfast", "lcdm_full"])
            bands = list(table)
        self.assertEqual([row["id"] for row in bands], [row["id"] for row in observed])
        wy = sum(v * F(row["power_uk2"]) for v, row in zip(w, observed, strict=True))
        with (std / "act_dr6_cmbonly_covariance.csv").open() as stream:
            variance = 10**24 * sum(
                vi * sum(vj * F(c) for vj, c in zip(w, row, strict=True))
                for vi, row in zip(w, csv.reader(stream), strict=True)
            )
        self.assertTrue(F("167.456") < variance < F("167.457"))
        for name in [*columns, "full_internal"]:
            power = [v * F(row[name]) for v, row in zip(w, bands, strict=True)]
            residual = wy - largest_projection(sum(power[:45]), sum(power[45:90]), sum(power[90:]))
            if name == "full_internal":
                self.assertGreater(residual, F("166.88"))
                self.assertGreater(residual**2 / variance, F("166.30"))
            else:
                self.assertGreater(residual, F("167.45"))
                self.assertGreater(residual**2 / variance, F("167.44"))
                self.assertGreater((residual - F("1.62"))**2 / variance, F("164.216"))


if __name__ == "__main__":
    unittest.main()
