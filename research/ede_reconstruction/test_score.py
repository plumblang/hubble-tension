"""Signed-coordinate and covariance controls for the optional DR2 counterfactual."""

import os
import unittest
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import artifacts
import score as s


class ScoreControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = Path(
            os.environ.get(
                "PLUMB_EDE_RAW",
                str(s.ROOT / ".cache/spectra"),
            )
        )
        if not raw.is_dir():
            raise unittest.SkipTest("pinned DR2 release cache absent")
        cls.inputs = s.solvers.pinned_inputs(raw, s.ROOT.parent / "plumb/std")

    def test_signed_axes_and_covariance(self):
        zero = (Q(0),) * 13
        plus_m = list(zero)
        plus_m[3] = Q(1, 100)
        minus_m = list(zero)
        minus_m[3] = -Q(1, 100)
        plus_h = list(zero)
        plus_h[4] = Q(1, 100)
        rd = self.inputs[0].ends[0]
        scores = [
            s.score(self.inputs, vector, rd)
            for vector in (zero, plus_m, minus_m, plus_h)
        ]
        self.assertNotEqual(scores[1], scores[2])
        self.assertNotEqual(scores[1], scores[3])
        covariance = np.array(self.inputs[2], dtype=float)
        self.assertTrue(np.allclose(covariance, covariance.T))
        self.assertGreater(np.linalg.eigvalsh(covariance).min(), 0)
        case, rows, _, gl8, _ = self.inputs
        lo = s.locked.distances(rows, case.params, gl8, False)
        hi = s.locked.distances(rows, case.params, gl8, True)
        for vector, interval in zip(
            (zero, plus_m, minus_m, plus_h), scores, strict=True
        ):
            distance = np.array([(float(a) + float(b)) / 2 for a, b in zip(lo, hi)])
            residual = distance * (1 + np.array(vector, dtype=float)) / float(rd)
            residual -= np.array([float(row[2]) for row in rows])
            dense = residual @ np.linalg.solve(covariance, residual)
            self.assertLessEqual(float(interval.lo) - 1e-10, dense)
            self.assertLessEqual(dense, float(interval.hi) + 1e-10)

    def test_missing_lya_refused_and_wrong_corner_conflicts(self):
        with self.assertRaises(ValueError):
            s.score(self.inputs, (Q(0),) * 11, self.inputs[0].ends[0])
        for rd in self.inputs[0].ends:
            self.assertLess(s.score(self.inputs, (Q(0),) * 13, rd).hi, Q(25))
            self.assertGreater(
                s.score(self.inputs, (Q(1, 20),) * 11 + (Q(0), Q(0)), rd).lo, Q(25)
            )

    def test_explicit_zero_qso_sensitivity(self):
        nominal, assumptions = s.shifts(artifacts.DATA / "runs")
        zero_qso = nominal[:9] + (Q(0), Q(0)) + nominal[11:]
        self.assertIn("Ly-alpha H and M shifts set to zero", assumptions)
        self.assertEqual(zero_qso[:9], nominal[:9])
        self.assertEqual(zero_qso[11:], nominal[11:])
        for rd in self.inputs[0].ends:
            self.assertLess(
                s.score(self.inputs, zero_qso, rd).hi,
                s.score(self.inputs, nominal, rd).lo,
            )


if __name__ == "__main__":
    unittest.main()
