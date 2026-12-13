"""Independent indexing, projection, precision and fail-closed checks."""

import csv
from fractions import Fraction as F
import io
import os
from pathlib import Path
import unittest

import numpy as np
from scipy.linalg import cholesky, solve_triangular

from calibrators import EDGE, HERE, fit, identify, inputs, solve, summarize
from stage import outward
from study import verify_quantiles


class CalibratorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["PP_INPUTS"])
        cls.data = inputs(cls.root)
        cls.results = summarize(cls.data, io.StringIO())

    def test_release_and_aliases(self):
        with (self.root / "Pantheon+SH0ES.dat").open() as stream:
            table = list(csv.DictReader(stream, delimiter=" ", skipinitialspace=True))
        ids = [j for j, t in enumerate(table) if t["IS_CALIBRATOR"] == "1"]
        self.assertEqual(ids, self.data[3].tolist())
        host_map = dict(zip([table[j]["CID"] for j in ids], self.data[2], strict=True))
        self.assertEqual(host_map["2005df_ANU"], "N1559")
        self.assertEqual(host_map["2008fv_comb"], "N3147")
        self.assertEqual(host_map["1999dq"], "N976A")
        self.assertEqual(host_map["2007A"], "N105A")
        with (HERE / "hosts.csv").open() as stream:
            events = list(csv.DictReader(stream))
        sample = [table[j] for j in ids]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            identify(sample, events + [events[0]])
        with self.assertRaisesRegex(ValueError, "unmatched"):
            identify(sample, events[:-1])
        with self.assertRaisesRegex(ValueError, "distance"):
            identify(sample, [dict(events[0], mu_no_sn="34"), *events[1:]])

    def test_all_fits_by_whitening(self):
        y, v, _, _, _, _, selected = self.data
        for key, idx in selected.items():
            chol = cholesky(v[np.ix_(idx, idx)], lower=True)
            a = solve_triangular(chol, np.ones(len(idx)), lower=True)
            b = solve_triangular(chol, y[idx], lower=True)
            mu = a @ b / (a @ a)
            res = b - a * mu
            f = self.results[key]
            self.assertAlmostEqual(float(f.mean), mu - 19, places=12)
            self.assertAlmostEqual(float(f.variance), 1 / (a @ a), places=14)
            self.assertAlmostEqual(float(f.score), res @ res, places=10)
            weights = solve_triangular(chol.T, a) / (a @ a)
            np.testing.assert_allclose(
                np.array(f.weight, dtype=float)[idx], weights, atol=2e-14
            )
        verify_quantiles(self.results)

    def test_subset_and_overlap(self):
        y, v, names, _, controls, _, _ = self.data
        self.assertEqual(controls[EDGE], {"N1365", "N3972", "N4424", "N4639", "N7329"})
        self.assertEqual(controls["common"], {"N4424", "N4639"})
        full = self.results["full"]
        w = np.array(full.weight, dtype=float)
        self.assertTrue(all(w[names == h].sum() > 0 for h in set(names)))
        for key, hosts in controls.items():
            f = self.results[key]
            wk = np.array(f.weight, dtype=float)
            self.assertAlmostEqual(w @ v @ wk, float(full.variance), places=14)
            self.assertAlmostEqual(
                (w - wk) @ v @ (w - wk), float(f.variance - full.variance), places=14
            )
            self.assertAlmostEqual((w - wk) @ np.ones(len(y)), 0, places=14)
            # Arbitrary nonuniform brightening on the responding hosts.
            shift = (np.arange(len(y)) + 1) * 0.003 * (~np.isin(names, list(hosts)))
            self.assertAlmostEqual((w - wk) @ shift, w @ shift, places=14)

    def test_overlap_can_change_the_decision(self):
        full, subset = self.results["full"], self.results[EDGE]
        shift = 11.25 * np.log10(1.032)
        deficit = shift - float(full.mean - subset.mean)
        self.assertGreater(
            deficit / np.sqrt(float(subset.variance - full.variance)), 2.326348
        )
        self.assertLess(
            deficit / np.sqrt(float(subset.variance + full.variance)), 2.326347
        )

    def test_covariance_only_sensitivity(self):
        alt = inputs(self.root, True)
        for i in [0, 2, 3]:
            np.testing.assert_array_equal(self.data[i], alt[i])
        self.assertEqual(self.data[4], alt[4])
        self.assertFalse(np.array_equal(alt[1], self.data[1]))
        for key in ("full", EDGE):
            estimate = fit(alt[0], alt[1], alt[6][key])
            if key == "full":
                self.assertAlmostEqual(float(estimate.mean), -19.25366656, places=8)
                self.assertAlmostEqual(
                    float(estimate.variance), 0.000885195253648, places=14
                )
            else:
                weights = np.array(estimate.weight, dtype=float)
                self.assertAlmostEqual(
                    weights[alt[2] == "N1365"].sum(), 0.33598798, places=8
                )
                self.assertAlmostEqual(float(estimate.mean), -19.29455558, places=8)

    def test_solver_and_refusals(self):
        y = np.array([1.0, 2.0])
        v = np.array([[4.0, 1.0], [1.0, 2.0]])
        f = fit(y, v, np.arange(2))
        self.assertEqual(f.weight, [F(1, 4), F(3, 4)])
        self.assertEqual(f.variance, F(7, 4))
        self.assertEqual(f.score, F(1, 4))
        with self.assertRaises(ValueError):
            fit(y, v, np.array([0, 0]))
        for bad in (
            np.ones((2, 2)),
            np.array([[1.0, 2.0], [2.0, 1.0]]),
            np.array([[1.0, 0.0], [1.0, 1.0]]),
        ):
            with self.assertRaises(ValueError):
                solve(bad, y)

    def test_outward_rounding(self):
        for value in (F(-1, 13), F(0), F(1, 3), F(1, 10**18)):
            lo, hi = map(F, outward(value))
            self.assertLessEqual(lo, value)
            self.assertLessEqual(value, hi)
            self.assertEqual(hi - lo, F(1, 10**14))


if __name__ == "__main__":
    unittest.main()
