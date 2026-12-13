"""Independent least squares, covariance stress and synthetic power checks."""

import csv
from fractions import Fraction as F
import io
import unittest
from unittest.mock import patch

import numpy as np
from scipy.special import ndtr, ndtri

import repeats as r


class Designs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        text = (r.HERE / "colour_patterns.csv").read_text()
        cls.rows = list(csv.DictReader(io.StringIO(text)))
        cls.designs, cls.info = r.cases(text)
        k, q, noise = r.read_data()
        cls.x = np.column_stack([np.ones(10), q, np.array(k) / 1000])
        cls.sd = {tag: np.sqrt(v) / 1000 for tag, v in noise.items()}

    def test_all_projected_distances(self):
        for tag, (n, g, hardest) in r.DESIGNS.items():
            group = self.designs[tag]
            detectors = r.tests(tag, n, g)
            s = self.sd[tag]
            h = self.x / s[:, None]
            tail = []
            for row in self.rows:
                mask = row["id"][1:11]
                bit = np.array(list(map(int, mask)))
                direction, info, cut = detectors[mask]
                fit = np.linalg.lstsq(h, bit / s, rcond=None)[0]
                projected = (bit - self.x @ fit) / s
                np.testing.assert_allclose(
                    np.array(direction, float), projected / s, atol=2e-10, rtol=0
                )
                self.assertAlmostEqual(float(info), projected @ projected, places=9)
                w = np.mean([float(row["w_lo"]), float(row["w_hi"])])
                x = 1.032 ** (1 / w) - 1
                gap = 11.25 * np.log10(1 + x) - 2.5 * np.log10(
                    (1 - 0.04663 * (1 + x) ** 8.389) / 0.95337
                )
                d = gap * np.linalg.norm(projected)
                lo, hi = map(float, group[mask])
                self.assertLess(lo, d)
                self.assertLess(d, hi)
                tail.append(ndtr(-float(cut)))
                self.assertGreater(ndtr(np.sqrt(n) * d - float(cut)), 0.9)
                if mask == hardest:
                    self.assertLess(ndtr(np.sqrt(n - 1) * d - ndtri(0.995)), 0.9)
            self.assertLess(sum(tail), 0.005)
        r.verify(self.designs)

    def test_monotonicity_of_conservative_noise(self):
        a, b = self.sd["cepheids_only"], self.sd["tips_only"]
        s = self.sd["within"]
        np.testing.assert_allclose(s, a + b, atol=1.0e-15, rtol=0)
        n, g, _ = r.DESIGNS["within"]
        tests = r.tests("within", n, g)
        for mask, (direction, info, _) in tests.items():
            v = np.array(direction, dtype=float)
            for rho in (-1, 0, 1, np.linspace(-0.9, 0.9, 10)):
                actual = (v * v) @ (a * a + b * b - 2 * rho * a * b)
                self.assertLessEqual(actual, float(info) + 1e-10)
            self.assertGreater(v @ np.array(list(map(int, mask))), 0)

    def test_size_bound_no_independence_between_scores(self):
        # Exercise the actual union on a shared noise draw. The exact
        # certificate, not the sample frequencies, gives the size.
        rng = np.random.default_rng(20261213)
        for tag in ("current", "within"):
            n, g, _ = r.DESIGNS[tag]
            tests = r.tests(tag, n, g)
            s = self.sd[tag]
            z = np.stack(
                [np.array(c, float) / np.sqrt(float(i)) for c, i, _ in tests.values()]
            )
            np.testing.assert_allclose(z @ self.x, 0, atol=1.0e-12, rtol=0)
            cut = np.array([float(c) for _, _, c in tests.values()])
            count = miss = 0
            for _ in range(10):
                noise = rng.standard_normal((10000, 10)) * s
                t = -(noise @ z.T)
                count += np.count_nonzero((t > cut).any(axis=1))
                miss += np.count_nonzero((t[:, 0] + float(g)) <= 0)
            self.assertTrue(250 < count < 650, (tag, count))
            self.assertLess(abs(1 - miss / 100000 - ndtr(float(g))), 0.005)

    def test_repeated_error_floor(self):
        for n, rho in [(6, 0.016), (6, 0.025), (400, 0.187)]:
            v = (1 - rho) * np.eye(n) + rho
            direct = np.linalg.solve(v, np.ones(n)).sum()
            self.assertAlmostEqual(direct, n / (1 + (n - 1) * rho), places=9)

    def test_test_constructor_binds_noise_and_size(self):
        n, g, _ = r.DESIGNS["current"]
        wrong = float(r.bracket(n * self.designs["within"][r.SINGLE][0] ** 2)[0] - g)
        self.assertGreater(ndtr(-wrong), 0.04975)
        with self.assertRaises(TypeError):
            r.tests(self.designs["within"], "current", n, g)
        with self.assertRaisesRegex(ValueError, "false-alarm"):
            r.tests("current", n, F("1.55"))
        with self.assertRaisesRegex(ValueError, "false-alarm"):
            r.tests("within", n, g)
        with self.assertRaisesRegex(ValueError, "positive"):
            r.tests("current", 0, g)
        with self.assertRaisesRegex(ValueError, "unknown"):
            r.tests("other", n, g)
        self.assertEqual(len(r.tests("current", 1, F("-1.1221"))), 45)

    def test_design_needs_no_measured_differences(self):
        r.verify_inputs()

        def redacted(path, sha):
            self.assertIn(path.name, {"design_inputs.csv", "colour_patterns.csv"})
            return r.colour.source(path, sha)

        with (
            patch.object(r, "source", redacted),
            patch.object(
                r.colour, "hosts", side_effect=AssertionError("read outcomes")
            ),
        ):
            self.assertEqual(self.info, r.cases(r.pattern_table())[1])
            self.assertEqual(len(r.tests("within", 10, F("1.3075"))), 45)

    def test_reject_invalid_designs(self):
        k, q, v = r.read_data()
        with self.assertRaisesRegex(ValueError, "variation"):
            r.projection(r.SINGLE, q, q, v["current"])
        with self.assertRaisesRegex(ValueError, "no separated"):
            r.projection("".join(map(str, q)), k, q, v["current"])
        with self.assertRaisesRegex(ValueError, "invalid"):
            r.projection(r.SINGLE, k, q, [0] * 10)
        with self.assertRaisesRegex(ValueError, "threshold"):
            r.budget(self.designs["current"], 1, F("2"))
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            r.tests("within", 1, F("-1"))
        with self.assertRaisesRegex(ValueError, "precision"):
            r.millimags(".0009")


if __name__ == "__main__":
    unittest.main()
