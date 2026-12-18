"""Check growth normalization, mode restrictions and the conditional exclusion."""

import unittest
from collections import Counter
from itertools import pairwise

import numpy as np
from scipy.integrate import solve_ivp

from growth_intersection import CUTS, IDS, solve
from regular import amplitude, bracket, necessary, regular
from regular_proof import GRID
from releases import Library
from test_study import STD, item, table


class Modes(unittest.TestCase):
    def test_integral_versus_evolution(self):
        a = np.exp(np.linspace(np.log(0.15), 0, 43))
        for d in [0.18, 0.2752, 0.31, 0.60, 1.0]:

            def rhs(n, x, d=d):
                m = d / (d + (1 - d) * np.exp(3 * n))
                return np.array([x[1], 1.5 * m * x[0] - (2 - 1.5 * m) * x[1]])

            ref = solve_ivp(
                rhs,
                (np.log(0.0001), 0),
                [0.0001, 0.0001],
                t_eval=np.log(a),
                rtol=1e-12,
                atol=1e-14,
                method="DOP853",
            )
            for z, truth in zip(1 / a - 1, ref.y.T, strict=True):
                D, V = regular(d, z)
                np.testing.assert_allclose([D, V], truth, rtol=1e-9, atol=1e-12)
                self.assertLessEqual(V, D + 1e-13)
                l, h = bracket(d, z)
                self.assertTrue(l - 1e-13 <= V <= h + 1e-13)

    def test_separation_grid(self):
        g = Library(STD).block(IDS["qso"])
        for lo, hi in pairwise(GRID):
            bound = bracket(float(hi), 1.48)[1] / bracket(float(lo), 0.035)[0]
            self.assertLess(bound, 0.942)
            for d in np.linspace(float(lo), float(hi), 11):
                self.assertLessEqual(
                    regular(d, 1.48)[1] / regular(d, 0.035)[1], bound + 1e-12
                )
        for d in np.linspace(0.2752, 0.315, 30):
            f, q, s, pred, need, e = necessary(d, g)
            self.assertGreater(f, 2.2845)
            self.assertGreater(q, 0.943 * 0.391)
            self.assertLess(s, 0.391)
            self.assertLess(pred, need)
            self.assertGreater(e, 0)
        self.assertLess(necessary(0.27128, g)[-1], 0)
        self.assertLess(
            abs(float(item("regular_limits", case="contact")["shift_said"])), 1e-10
        )

    def test_incompatible_scales(self):
        blocks = {
            "first": np.array([[1.0, 0.0, -4.0]]),
            "second": np.array([[2.0, 0.0, -2.0]]),
        }
        r = amplitude(blocks, np.array([1.0, 0.5]), {"first": 1, "second": 1})
        self.assertEqual(r, ["outside", 3, 1.5, "first", "second"])
        t = amplitude(blocks, np.array([1.0, 0.5]), {"first": 9, "second": 1})
        self.assertEqual(t, ["inside", 1, 1.5, "first", "second"])

    def test_restricted_cone(self):
        blocks = {
            "desi": np.array([[20.0, 0.0, -20.0]]),
            "said": np.array([[0.0, 20.0, -30.0]]),
        }
        self.assertLess(solve(blocks).maximum, 1e-6)
        self.assertGreater(solve(blocks, cone=(0.0, 1.0)).lower, 1)
        with self.assertRaises(ValueError):
            solve(blocks, cone=(1.0, 0.0))

    def test_refit_and_reductions(self):
        common = table("growth_common")
        self.assertEqual(len(common), 180)
        self.assertEqual(len(table("growth_checks")), len(common))
        for r in common:
            self.assertLess(float(r["upper"]) - float(r["lower"]), 2.1e-5)
            if r["choice"] in ("wide", "expanded"):
                self.assertEqual(r["result"], "inside")
        self.assertEqual(
            sum(r["choice"] == "all" and r["result"] == "conflict" for r in common), 5
        )
        witnesses = [r for r in table("growth_adjust") if r["seed"] != "open"]
        self.assertEqual(len(witnesses), 5)
        self.assertEqual(len(table("adjusted_verified")), 5)
        budgets = table("growth_adjust_costs")
        self.assertEqual(len(budgets), 5 * len(CUTS))
        for r in budgets:
            self.assertLess(float(r["chi"]), CUTS[r["data"]])
            self.assertAlmostEqual(float(r["budget"]), CUTS[r["data"]])
            self.assertLess(float(r["gap"]), 1e-5)
        for r in witnesses:
            self.assertGreater(float(r["margin"]), 0)
            self.assertTrue(0.5 <= float(r["initial"]) <= 1.5)
        for r in table("regular_amplitude"):
            if r["local"] == "said":
                self.assertEqual(
                    r["status"], "outside" if r["limits"] == "nominal" else "inside"
                )
        counts = Counter(
            r["local"]
            for r in table("regular_initial")
            if r["limits"] == "nominal" and r["status"] == "inside"
        )
        self.assertEqual(
            counts,
            {
                "said": 13,
                "said_half": 12,
                "said_nonlinear": 8,
                "omit": 20,
                "stiskalek_6df_linear": 16,
                "stiskalek_6df_quadratic": 2,
            },
        )
        self.assertEqual(len(table("mode_checks")), 45)
        self.assertEqual(len(table("regular_checks")), 14)


if __name__ == "__main__":
    unittest.main()
