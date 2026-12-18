"""Quadrature, residual signs and nuisance profiles for finite age intervals."""

from fractions import Fraction as F
import unittest

import numpy as np
from scipy.integrate import quad

from age_shape import area, parameters, profile, proxy
from observations import K
from test_search import OUT, rows


class Shapes(unittest.TestCase):
    def test_integrals(self):
        for clock in (True, False):
            for m, b in [(0.3, 0.2), (0.01, 0), (0.95, 0)]:

                def dt(u):
                    x = 1 + u
                    return (1 + m * (x**3 - 1) + b * u / x) ** -0.5 / (
                        x if clock else 1
                    )

                for a, d in ((0, 2.5), (0.5, 1.7), (1.8, 2.2)):
                    self.assertAlmostEqual(
                        quad(dt, a, d, epsabs=1e-14, epsrel=1e-13)[0],
                        area(d, m, b, start=a, clock=clock)[0],
                        places=13,
                    )

    def test_envelopes(self):
        results = rows("age_envelopes")
        self.assertEqual(len(results), 10)
        self.assertEqual(len(rows("age_proof")), 54)
        for row in results:
            a, x, y, d = [F(row[k]) for k in ("start", "z1", "z2", "end")]
            h, m, b, _ = parameters(OUT, row["panel"])
            lam, p = proxy(m, b, x, y)
            self.assertAlmostEqual(float(lam), float(row["null_m"]), places=9)
            self.assertAlmostEqual(
                float(h) / np.sqrt(float(p)), float(row["null_H0"]), places=7
            )
            for z in [a, (a + x) / 2, x, (x + y) / 2, y, (y + d) / 2, d]:
                s = (1 + z) ** 3 - 1
                diff = 1 + lam * s - p * (1 + m * s + b * z / (1 + z))
                self.assertEqual(diff > 0, z < x or z > y)
                self.assertEqual(diff == 0, z == x or z == y)
            # Check age differences on the entire numerical grid between extrema.
            z = np.linspace(float(a), float(d), 601)
            r = (
                1000
                * K
                / float(h)
                * (
                    area(z, float(m), float(b), start=float(a))
                    - np.sqrt(float(p)) * area(z, float(lam), start=float(a))
                )
            )
            hi = float(row["upper_Myr"])
            lo = float(row["lower_Myr"])
            self.assertLessEqual(np.ptp(r), 2 * hi + 1e-7)
            self.assertLess(hi - lo, 1e-7)
            self.assertGreater(lo, 0)
            for j in range(1, 4):
                delta = float(row[f"d{j}"]) - float(row[f"null_d{j}"])
                self.assertAlmostEqual(delta, (-1) ** (j + 1) * 2 * hi, delta=2e-6)

    def test_offsets(self):
        z = np.linspace(0.05, 1.2, 12)
        groups = np.arange(12) % 2
        X = np.array([groups == g for g in (0, 1)]).T
        C = 0.01 * np.eye(12) + 0.001 * np.ones((12, 12))
        mean = 14 * area(z, 0.3, 0.07)
        for y in (mean, mean + X @ np.array([2, 5])):
            data, f, score, closest = profile(z, y, C, groups, True)
            cost, scale = score(data, 0.3, 0.07)
            self.assertAlmostEqual(cost, 0, places=10)
            self.assertAlmostEqual(scale, 14, places=10)
            null = closest(data)
            self.assertGreater(null[0], 0)
            self.assertAlmostEqual(null[0], closest(14 * f(0.3, 0.07))[0], places=10)
            # Verify against direct GLS on unprojected coordinates.
            A = np.column_stack([X, area(z, null[2])])
            t = np.linalg.solve(
                A.T @ np.linalg.solve(C, A), A.T @ np.linalg.solve(C, y)
            )
            r = y - A @ t
            self.assertAlmostEqual(t[-1], null[1], places=10)
            self.assertAlmostEqual(r @ np.linalg.solve(C, r), null[0], places=10)
        cases = rows("age_shapes")
        self.assertEqual(len(cases), 20)
        for r in cases:
            if r["sample"] == "stacks_release":
                self.assertEqual((r["n"], r["offsets"]), ("201", "5"))
            self.assertLessEqual(
                float(r["frozen_shape_chi2"]), float(r["frozen_point_chi2"]) + 1e-7
            )
            if (
                r["panel"] == "des_step"
                and r["sample"] != "transverse"
                and r["sample"] != "transverse_differences"
            ):
                self.assertLess(float(r["distance"]), 0.001)


if __name__ == "__main__":
    unittest.main()
