"""Test the clock and ruler null using independent parameters and negative controls."""

import unittest

import numpy as np

from triples import curvature, theory, radius
from test_search import rows


class Shape(unittest.TestCase):
    def test_null_and_direction(self):
        z = np.array([0.1, 0.7, 1.5])
        for om in (0.0, 0.3, 1.0):
            base = 1 + om * ((1 + z) ** 3 - 1)
            for scale in (1.0, 2.0, 70.0, 10000.0):
                self.assertAlmostEqual(curvature(z, scale * np.sqrt(base)), 0)
                g = base + 0.2 * z / (1 + z)
                self.assertGreater(curvature(z, scale * np.sqrt(g)), 0)
            k = theory(z, np.array([70.0, om, 0.2]))
            self.assertGreater(k, 0)
            eps = radius(k)
            hardest = np.array([1 + eps, 1 - eps, 1 + eps])
            self.assertAlmostEqual(
                curvature(z, np.sqrt(g) * hardest),
                curvature(z, np.sqrt(base) * (2 - hardest)),
            )
        with self.assertRaises(ValueError):
            curvature(z[::-1], base)

    def test_cloud(self):
        data = rows("triples")
        self.assertEqual(len(data), 475)
        self.assertEqual(
            len({(r["sample"], r["z1"], r["z2"], r["z3"]) for r in data}), len(data)
        )
        self.assertEqual(sum(r["sample"] == "radial" for r in data), 20)
        self.assertEqual(sum(not r["simultaneous_lo95"] for r in data), 13)
        for r in data:
            self.assertLess(float(r["lo1"]), float(r["measured"]))
            self.assertGreater(float(r["hi1"]), float(r["measured"]))
            self.assertLess(float(r["simultaneous_lo95"] or "-inf"), 0)
            self.assertGreater(
                float(r["simultaneous_hi95"]), float(r["common_predicted"])
            )
            self.assertGreater(float(r["common_predicted"]), float(r["step_predicted"]))
            self.assertGreater(float(r["step_predicted"]), 0)
        for r in rows("triple_design"):
            if r["fit"] == "primary_step" and r["design"] == "low":
                self.assertAlmostEqual(float(r["radius"]), 0.000806623, places=8)

    def test_transfer(self):
        fits = {r["subset"]: r for r in rows("shape_profiles")}
        for name in ("clocks", "radial", "clock_radial", "sn_step"):
            self.assertEqual(float(fits[name]["beta"]), 0.0)
            self.assertGreater(float(fits[name]["slope_at_zero"]), 0.0)
        for name in ("primary", "primary_step"):
            self.assertLess(float(fits[name]["slope_at_zero"]), 0.0)
            self.assertEqual(float(fits[name]["low9"]), 0.0)
        for r in rows("compatibility"):
            total = sum(
                float(r[k]) for k in ("sn_gain", "clock_geometry_gain", "equality_gain")
            )
            self.assertAlmostEqual(float(r["joint_gain"]), total, places=7)
        native = rows("shape_native")
        self.assertEqual(len(native), 30)
        cost = {}
        for r in native:
            v = float(r["chi2"])
            self.assertEqual(v > 25, r["source"] == "constant")
            self.assertAlmostEqual(float(r["high"]), v, places=5)
            self.assertAlmostEqual(float(r["low"]), v, places=5)
            cost[r["source"]] = cost.get(r["source"], 0.0) + v
        self.assertAlmostEqual(cost["sn"], 13.599603464, places=6)
        self.assertAlmostEqual(cost["sn_step_lcdm"], 12.148521626, places=6)
        self.assertAlmostEqual(cost["sn_step_lcdm"], cost["sn_step"], places=6)
        self.assertAlmostEqual(
            cost["flat"], float(fits["clock_radial"]["null_chi2"]), places=6
        )


if __name__ == "__main__":
    unittest.main()
