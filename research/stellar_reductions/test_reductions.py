"""Small controls which require no network or data cache."""

import csv
import unittest

import numpy as np

from inputs import HERE, HOSTS, verify
from recheck import contrast_covariance, host_rows, scores, screened


class PairedTests(unittest.TestCase):
    def setUp(self):
        self.events = [(h, sn, 1, 2, True) for h, events in HOSTS.items() for sn in events]

    def test_equal_geometry_cancels(self):
        a = np.array([0.03, 0.05])
        b = np.array([0.02, 0.04])
        for geom in [0, 0.032, 10]:
            cov = contrast_covariance(a, b, geom, .025, .025, 0)
            np.testing.assert_allclose(cov, np.diag(a*a + b*b) + .00125, atol=1e-17, rtol=0)
        self.assertEqual(screened(0), 0)

    def test_only_one_row_per_distance(self):
        self.assertEqual(len(host_rows(self.events)), 10)
        for events in [self.events[:-1], self.events + [self.events[-2]], self.events[::-1]]:
            with self.assertRaises(ValueError):
                host_rows(events)
        self.events[-2] = ("N5643", "2017cbv", 2, 2, True)
        with self.assertRaisesRegex(ValueError, "conflicting"):
            host_rows(self.events)

    def test_conditional_scores_and_fixed_point_conflict(self):
        with (HERE / "pairs.csv").open() as f:
            rows = list(csv.DictReader(f))
        anchor = (.032, .025, .025)
        mean, se, chi2 = scores(rows, anchor)
        self.assertAlmostEqual(mean, -.031545814859, places=11)
        self.assertAlmostEqual(se, .047108985487, places=11)
        np.testing.assert_allclose(list(chi2.values()), [5.059709852, 13.258812758, 7.851699107],
                                   atol=1e-9, rtol=0)
        self.assertLess(chi2[.032], 18)
        _, _, hypothetical = scores(rows, anchor, rho=.5)
        self.assertGreater(hypothetical[.032], 18)
        self.assertLess(hypothetical[0], 18)

    def test_invalid_inputs(self):
        with self.assertRaisesRegex(ValueError, "unknown dependence"):
            contrast_covariance(np.ones(1), np.ones(1), .032, .025, .025, None)
        with self.assertRaisesRegex(ValueError, "domain"):
            screened(.351)
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            verify(HERE / "pairs.csv", "0" * 64)


if __name__ == "__main__":
    unittest.main()
