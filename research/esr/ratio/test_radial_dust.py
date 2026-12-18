"""Verify reduction, scales, sign of LP bounds and interpolating histories."""

import unittest
from collections import defaultdict
from fractions import Fraction as Q

import numpy as np

from radial_dust import Law, unique
from radial_network import FIDS, SPEED, inputs
from test_study import OUT, item, table


class Density(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = inputs(OUT)[0]

    def test_exact_dual(self):
        self.assertEqual(unique([[Q(2), Q(1)]], [Q(1), Q(1, 2)]), [Q(1, 2)])
        with self.assertRaises(ValueError):
            unique([[Q(2), Q(1)]], [Q(1), Q(2)])
        for d in ("0", "0.25", "0.3", "lcdm", "max"):
            model = Law(self.data, d)
            r = item("radial_dust_limits", dust=d)
            lo, hi = map(float, (r["lower"], r["upper"]))
            self.assertLess(hi - lo, 3.0e-6)
            self.assertLess(model.solve(lo, "gap")[0], 0)
            self.assertGreater(model.solve(hi, "gap")[0], 0)
            self.assertTrue(lo < (1.879343 if d == "lcdm" else 1.3399831) < hi)
        self.assertEqual(len(table("radial_dust_checks")), 768)

    def test_witnesses_in_observation_units(self):
        p = defaultdict(dict)
        for r in table("radial_dust_points"):
            p[r["case"]][r["variable"]] = float(Q(r["value"]))
        laws = {}
        for r in table("radial_dust"):
            if r["goal"] == "gap":
                self.assertLess(float(r["outer"]), 0)
                continue
            if r["dust"] not in laws:
                laws[r["dust"]] = Law(self.data, r["dust"])
            m = laws[r["dust"]]
            x = np.array([p[r["case"]][key] for key in m.labels])
            f = m.F.astype(float) @ x
            h = 100 / np.sqrt(x[-1])
            a = np.sqrt(1000 * x[-2])
            width = float(r["width"])
            for obs in m.points:
                E = np.sqrt(f[m.z.index(obs.z)])
                value = (
                    h * E
                    if obs.panel == "bc03"
                    else (SPEED * E / (a * FIDS) if obs.direct else a / E)
                )
                self.assertLess(abs(value - obs.value) / obs.sd, width + 1.0e-10)
            d = m.matter.astype(float) @ x
            t = 1 + np.array(m.z)
            self.assertTrue(np.all(np.diff(f - d * t**3) >= -1e-11))
            self.assertTrue(np.all(np.diff(f / t**4) <= 1.0e-11))
            self.assertLess(abs(float(r["outer"]) - float(r["inner"])), 1.0e-5)

    def test_cap_changes_with_input(self):
        m = item("radial_dust", dust="max", goal="omega", width="1.34")
        self.assertAlmostEqual(float(m["outer"]), 0.13530889, places=8)
        active = set(m["inputs"].split("|"))
        self.assertEqual(active, {"dr1.0-", "dr14.3+", "bc03.9+", "bc03.12-"})
        for row in table("radial_dust_drop"):
            if row["dust"] == "0.3":
                x = float(row["ceiling"])
                self.assertGreater(x, 67.1587)
                self.assertLess(x, 69.457)
                if x > 67.1588:
                    self.assertIn(row["without"], ["dr14", "dr1", "bc03.9", "bc03.12"])
