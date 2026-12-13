"""Focused calibration checks for the archived-multipole fit sensitivity."""

import unittest

import numpy as np

import control


class FitControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.arrays = control.get_arrays()
        experiment, _ = control.template(5)
        rows = control.selected(5, "wide")
        chol = control.empirical_covariance(cls.arrays, "cv", 5, "post", rows)
        cls.profile = control.Profile(experiment, rows, chol, 1080)

    def test_exact_known_dilation(self):
        signal = self.profile.exp.template_vector(
            1.01, 0.995, self.profile.exp.bias, 1, 2, 3, self.profile.exp.parallel
        )
        fitted, reason, evidence = self.profile.fit(signal)
        self.assertEqual(reason, "")
        np.testing.assert_allclose(fitted, [1.01, 0.995], atol=2e-5)
        self.assertGreater(evidence, 0)

    def test_injected_signal_in_retained_noise(self):
        data = self.arrays["cv_5_fid_post"][control.CASES["expanded"]].mean(axis=0)
        before, reason, _ = self.profile.fit(data)
        self.assertEqual(reason, "")
        injection = np.zeros_like(data)
        injection[self.profile.rows] = self.profile.vector(
            1.01, 0.995
        ) - self.profile.vector(1, 1)
        after, reason, _ = self.profile.fit(data + injection)
        self.assertEqual(reason, "")
        shift_pp = 100 * (after - before)
        self.assertGreater(shift_pp[0], 0.8)
        self.assertLess(shift_pp[0], 1.6)
        self.assertGreater(shift_pp[1], -0.8)
        self.assertLess(shift_pp[1], -0.2)

    def test_removed_wiggles_refuse(self):
        data = self.arrays["cv_5_fid_post"][control.CASES["expanded"]].mean(axis=0)
        no_wiggles = data.copy()
        no_wiggles[self.profile.rows] -= self.profile.vector(1, 1) - self.profile.smooth
        fitted, reason, _ = self.profile.fit(no_wiggles)
        self.assertIsNone(fitted)
        self.assertEqual(reason, "nonpositive BAO amplitude")


if __name__ == "__main__":
    unittest.main()
