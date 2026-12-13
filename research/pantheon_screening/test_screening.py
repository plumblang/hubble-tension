"""Independent indexing, projection, precision and fail-closed checks."""

import csv
from fractions import Fraction as F
import io
import itertools
import os
from pathlib import Path
import unittest

import numpy as np
from scipy.linalg import cholesky, solve_triangular

from calibrators import EDGE, HERE, fit, identify, inputs, solve, summarize
from assignment import extrema, restrict, subdivide
from field_width import WIDTH_95, WIDTH_99, boundaries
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

    def test_assignment_extrema_by_enumeration(self):
        coeff = list(map(F, ["-1/3", "0", "1/2", "1/3", "-1/4", "1/7", "-1/2"]))
        values = list(map(F, ["2", "2", "0", "-1/5", "-3/5", "1", "3"]))
        groups = [[0, 3, 5], [2, 6]]
        for pair in [[1, 4], [4, 1]]:
            fixed = np.arange(7)
            fixed[[1, 4]] = pair
            scores = []
            for a, b in itertools.product(*(itertools.permutations(g) for g in groups)):
                p = fixed.copy()
                p[groups[0]], p[groups[1]] = a, b
                scores.append(sum(coeff[i] * values[j] for i, j in enumerate(p)))
            low, high, p = extrema(coeff, values, groups, fixed)
            self.assertEqual((low, high), (min(scores), max(scores)))
            self.assertEqual(p[[1, 4]].tolist(), pair)
            self.assertEqual(sum(coeff[i] * values[j] for i, j in enumerate(p)), high)
        with self.assertRaisesRegex(ValueError, "permutation"):
            extrema(coeff, values, groups, np.zeros(7, dtype=int))

    def test_survey_ties_are_complete_components(self):
        group = [[0, 1, 2, 3]]
        slots = [{0, 3}, {1, 2}, {1, 2}, {0, 3}]
        subgroups = subdivide(group, slots)
        feasible = {
            p
            for p in itertools.permutations(group[0])
            if all(j in slots[i] for i, j in enumerate(p))
        }
        self.assertEqual(len(feasible), 4)
        self.assertEqual(subgroups, [[0, 3], [1, 2]])
        coeff = [F(1), F(-1), F(2), F(-3)]
        values = [F(2), F(0), F(-1), F(4)]
        lo, hi, best = extrema(coeff, values, subgroups, np.arange(4))
        scores = [sum(coeff[i] * values[j] for i, j in enumerate(p)) for p in feasible]
        self.assertEqual((lo, hi), (min(scores), max(scores)))
        self.assertIn(tuple(best), feasible)
        with self.assertRaisesRegex(ValueError, "disjoint"):
            subdivide(group, [{0, 3}, {1, 2}, {1, 2}, {3}])
        with self.assertRaisesRegex(ValueError, "unreviewed survey"):
            restrict(HERE / "hosts.csv", self.data[3], self.data[2], group)

    def test_field_equality_keeps_the_control(self):
        rows, states = boundaries(self.root, self.data[4])
        self.assertEqual((len(rows), len(states)), (555, 60))
        for edge, host in [(WIDTH_95, "N3447"), (WIDTH_99, "N4536")]:
            _, *values = next(r for r in rows if r[0] == "acceleration_1_4_" + host)
            gaps = [
                F(a) - edge * b
                for a, b in zip(values[:6:2], values[1:6:2], strict=True)
            ]
            self.assertEqual(max(gaps), 0)
            (before,) = [g for _, _, right, g in states if right == edge]
            (after,) = [g for _, left, _, g in states if left == edge]
            self.assertEqual(before - after, {host})


if __name__ == "__main__":
    unittest.main()
