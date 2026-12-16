"""Controls on the projection and the omission of 76 calibrator contrasts."""

import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import contrasts
from contrasts import joint
from direct import analyze, calibrate, fit
from project import table
from release import read


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "needs historical inputs"
)
class Contrasts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = Path(os.environ["PP_INPUTS"])
        cls.data = read(Path(os.environ["R22_INPUTS"]), raw)
        cls.calibration = calibrate(cls.data)
        cls.pair = analyze(cls.data, fit(cls.data), cls.calibration)["shifts"]
        rows, cal, keep, cov = joint.source(raw)
        cls.attachments, _, _ = joint.inputs(joint.HUBBLE, rows, cal)
        cls.index = contrasts.attachment(cls.data, cal, cls.attachments)
        cls.p = joint.project(rows, cal, keep, cov, np.arange(1701))

    def test_different_host_is_rejected(self):
        changed = [dict(row) for row in self.attachments]
        changed[0]["host"] = changed[2]["host"]
        with self.assertRaisesRegex(ValueError, "host key"):
            contrasts.attachment(self.data, self.data.indices, changed)

    def test_reversed_changes_are_rejected(self):
        w = self.calibration.weights
        mid = self.pair.mean(axis=0)
        step = (self.pair[1] - self.pair[0]) / 2
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "responses.csv"
            path.write_text(
                table(self.data.hosts, dict(weight=w, center=mid, change=-step))
            )
            with self.assertRaisesRegex(ValueError, "response mismatch"):
                contrasts.coefficients(path, self.data, w, self.pair)

    def test_contrasts_and_signed_cross_terms(self):
        p = self.p
        for a, expected in zip(self.pair, (55.75877152, 55.68088371), strict=True):
            offsets = a[self.index]
            result = contrasts.diagnostic(p, contrasts.FIXED, offsets)
            self.assertAlmostEqual(result["conditional"], expected, places=6)
            self.assertAlmostEqual(
                result["full"], result["conditional"] + result["compressed"], places=8
            )
            independent = contrasts.diagnostic(
                {**p, "cross": np.zeros_like(p["cross"])}, contrasts.FIXED, offsets
            )
            self.assertAlmostEqual(
                independent["conditional"], result["marginal_profile"], places=8
            )
            self.assertGreater(
                abs(result["conditional"] - result["marginal_profile"]), 1
            )
            reversed_sign = contrasts.diagnostic(
                {**p, "cross": -p["cross"]}, contrasts.FIXED, offsets
            )
            self.assertGreater(abs(reversed_sign["full"] - result["full"]), 0.1)

    def test_collapsing_shifts_preserves_the_scalar_only(self):
        for a in self.pair:
            fitted = contrasts.diagnostic(self.p, contrasts.FIXED, a[self.index])
            uniform = np.full(77, self.calibration.weights @ a)
            reduced = contrasts.diagnostic(self.p, contrasts.FIXED, uniform)
            self.assertAlmostEqual(
                reduced["compressed"], fitted["compressed"], places=10
            )
            self.assertGreater(
                abs(reduced["conditional"] - fitted["conditional"]), 0.01
            )


if __name__ == "__main__":
    unittest.main()
