"""Independent reductions for individual and population response bounds."""

from fractions import Fraction as F
import hashlib
from itertools import product
import os
from pathlib import Path
import unittest

import numpy as np

import crossing_check as check
import crossing_rows as rows


class Limits(unittest.TestCase):
    def test_reversal_of_track_order(self):
        a = np.array([1, 2, 4, 9])
        b = np.array([2, 4, 2, 5])
        np.testing.assert_equal(rows.clip(a, b, 3), [2, 3, 3, 5])
        np.testing.assert_equal(rows.clip(b, a, 3), [2, 3, 3, 5])

    def test_three_star_optimization_without_fixed_assignment(self):
        points = (
            (44289320073, 43054508394),
            (48302918276, 41102188707),
            (50995136790, 44390715691),
        )

        def error(m, M):
            return 1000 * F(rows.STEP) * F(M - m, M + m)

        allocations = list(product(*points))
        self.assertTrue(
            all(y - z >= 4013598203 or x - y >= 3288526984 for z, y, x in allocations)
        )
        best = min(error(min(a), max(a)) for a in allocations)
        self.assertTrue(F("2.406197") < best < F("2.406198"))
        worst_high = min(map(max, points))
        worst_low = max(map(min, points))
        f = error(worst_high, worst_low)
        self.assertTrue(F(".0715242") < f < F(".0715243"))

    def test_certificate_guard(self):
        with self.assertRaisesRegex(ValueError, "missing constraint"):
            check.constraints({})
        with self.assertRaisesRegex(ValueError, "rounding"):
            check.power_bound("population", F("0.00001368"), F("1e-7"))
        with self.assertRaisesRegex(ValueError, "rounding"):
            check.power_bound("individual", F("0.0753"), F(0))

    def test_locked_sources(self):
        lock = rows.SRC / "reviewed.lock"
        self.assertEqual(rows.old.digest(lock), check.LOCK)
        for key, entry in rows.old.read(lock)["modules"].items():
            paths = {
                "law": rows.old.WORKSPACE / "law.plumb",
                "panel": rows.PANEL / "panel.plumb.in",
            }
            path = paths.get(key, rows.SRC / (key + ".plumb.in"))
            self.assertEqual(
                hashlib.sha256(path.read_bytes()).hexdigest(), entry["sha256"]
            )


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
)
class Data(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = Path(os.environ["R22_INPUTS"])
        cls.p = Path(os.environ["PP_INPUTS"])
        cls.d = rows.design(cls.r, cls.p)

    def test_all_axes_and_weights(self):
        d = self.d
        self.assertLess(rows.calibration_error(d), F("1.2e-10"))
        self.assertEqual(np.flatnonzero(d.active & d.panel).size, 476)
        self.assertEqual(np.sum(d.assigned), 33)
        self.assertFalse(np.any(d.panel & d.assigned))
        for h, w in enumerate(d.weights):
            value = sum(d.t[: rows.COUNT][d.system.groups[: rows.COUNT] == h])
            self.assertLess(abs(F(value, rows.GRID) - w), rows.RADIUS)
        lock = rows.old.read(rows.SRC / "reviewed.lock")
        for key, data in rows.sources(d, self.r, self.p):
            if key.startswith("data/"):
                self.assertEqual(
                    hashlib.sha256(data).hexdigest(), lock["artifacts"][key]["sha256"]
                )

    def test_analytic_minimax_for_all_rows(self):
        d = self.d
        lo = np.minimum(d.second, d.third)
        hi = np.maximum(d.second, d.third)
        for panel, left, right, mode, limit in (
            (True, 1732, 1852, "population", F(".0715243")),
            (False, 480, 1595, "all_hosts", F(".3316398")),
        ):
            mask = (d.active & d.panel) if panel else d.active
            self.assertEqual(hi[left], min(hi[mask]))
            self.assertEqual(lo[right], max(lo[mask]))
            self.assertLess(hi[left], lo[right])
            v = d.examples[mode]
            self.assertTrue(np.all((lo[mask] <= v[mask]) & (v[mask] <= hi[mask])))
            gain = rows.TARGET / d.response(v)
            diff = max(
                abs(gain * F(int(q), rows.SLOPE) - F(rows.STEP)) for q in v[mask]
            )
            self.assertLess(1000 * (diff + rows.ROUNDING), limit)

    def test_selection_stable_to_rounding_and_allocation(self):
        stars = rows.panel_data(self.r, self.p)
        for gain, k in product((0.01287654829, 0.015170495), (4.11, 5.17)):
            delta = gain * k * (stars.group < 9)
            for offset in (-0.005, 0.005):
                cut = stars.hband + offset - delta <= 26.57
                self.assertEqual(cut.sum(), 512)
                np.testing.assert_equal(cut, stars.hband <= 26.61)
                self.assertTrue(set(rows.PIVOTS).issubset(stars.indices[cut]))
