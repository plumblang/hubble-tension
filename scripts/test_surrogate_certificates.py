"""Check the surrogate certificates with --plumb or PLUMB_BIN."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import unittest
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATES = ROOT / "research/surrogate_errors"


class SurrogateCertificatesTest(unittest.TestCase):
    def test_native_expectations(self):
        binary = shutil.which(os.environ.get("PLUMB_BIN", "plumb"))
        if binary is None and "PLUMB_BIN" not in os.environ:
            self.skipTest("set PLUMB_BIN to the Plumb executable")
        self.assertIsNotNone(binary, "PLUMB_BIN does not name an executable")
        modules = sorted(CERTIFICATES.glob("*.plumb"))
        self.assertTrue(modules)
        for module in modules:
            with self.subTest(module=module.name):
                result = subprocess.run(
                    [str(Path(binary).resolve()), "check", "--json", str(module)],
                    cwd=ROOT, capture_output=True, text=True, timeout=900,
                )
                report = json.loads(result.stdout)
                failed = {
                    name: report["findings"][name]["disposition"]
                    for name, passed in report.get("expectations", {}).items() if not passed
                }
                self.assertEqual(result.returncode, 0, failed or report.get("diagnostics") or result.stderr)
                self.assertTrue(report["expectations"])
                self.assertFalse(failed)
                if module.name == "hoyt_range.plumb":
                    findings = report["findings"]
                    shift = "hoyt_with_angle_bound.shared.flat_theta_star_t1_error"
                    for name in ("edge_shifted", "three_way"):
                        self.assertEqual(findings[name]["active_biases"].count(shift), 1)
                    self.assertNotIn(shift, findings["edge_unshifted"]["active_biases"])
                    self.assertIn("witness.systematic.flat_theta_star_t1_error",
                                  findings["edge_shifted"]["measures"])

    def test_contrast_uses_published_rows(self):
        std = ROOT.with_name("plumb") / "std/data"
        if not std.is_dir():
            self.skipTest("the source comparison uses the sibling Plumb checkout")

        # These two marginal inputs supply the constants used in the ceiling
        # and magnitude-floor claims.
        marginal_pins = {
            "early_cmb.table.json": "2d19aece86de10817c123516785648b6d49a3f54eb6d2757c646abb1f13a18e1",
            "early_cmb.cov.json": "7ecd2222545ed32fa8244c1f9d6b957130bc971b25ea550058b27f534a1ed860",
            "pantheon_calibrator_mean.json": "4080c9fbcdd2ec927fc3d936ff706f72a40ae5a2ba74bd86716eaa30a20093be",
            "pantheon_calibrator_cov.csv": "696d9043d18ad454ba3f0a7bf5ba35b0d29705856754d8c2d1d9da22eaf5c974",
        }
        for name, expected in marginal_pins.items():
            self.assertEqual(sha256((std / name).read_bytes()).hexdigest(), expected, name)

        def read_json(path):
            return json.loads(path.read_text())

        contrast = read_json(CERTIFICATES / "data/pantheon_contrast.table.json")
        axes = read_json(std / "pantheon_disjoint_axes.json")["items"]
        means = read_json(std / "pantheon_disjoint_means.json")["rows"]
        for index, (row, axis, mean) in enumerate(zip(contrast["rows"], axes, means, strict=True)):
            with self.subTest(row=index):
                self.assertEqual(row["label"], axis["id"])
                self.assertEqual(row["label"], mean["label"])
                self.assertEqual(row["values"], {
                    "index": str(index),
                    "z": axis["coordinate"].removeprefix("z="),
                    "magnitude": mean["values"]["value"],
                    "hoyt_magnitude": mean["values"]["hoyt_value"],
                })

    def test_desi_contrast_uses_published_rows(self):
        std = ROOT.with_name("plumb") / "std/data"
        if not std.is_dir():
            self.skipTest("the source comparison uses the sibling Plumb checkout")

        contrast = json.loads((CERTIFICATES / "data/desi_contrast.table.json").read_text())
        axes = json.loads((std / "desi_dr2_bao.axes.json").read_text())["items"]
        means = json.loads((std / "desi_dr2_bao.table.json").read_text())["rows"]
        labels = json.loads((std / "desi_dr2_bao.cov.json").read_text())["labels"]
        kinds = {"bao.d_v_over_r_d": "0", "bao.d_m_over_r_d": "1", "bao.d_h_over_r_d": "2"}
        rows = zip(contrast["rows"], axes, means, labels, strict=True)
        for index, (row, axis, mean, label) in enumerate(rows):
            with self.subTest(row=index):
                self.assertEqual(row["label"], axis["id"])
                self.assertEqual(row["label"], mean["label"])
                self.assertEqual(row["label"], label)
                self.assertEqual(row["values"], {
                    "index": str(index),
                    "kind": kinds[axis["role"]],
                    "z": axis["coordinate"].removeprefix("z="),
                    "value": mean["values"]["value"],
                })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--plumb")
    args, remaining = parser.parse_known_args()
    if args.plumb:
        os.environ["PLUMB_BIN"] = args.plumb
    unittest.main(argv=[sys.argv[0], *remaining])
