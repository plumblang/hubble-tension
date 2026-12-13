"""Independent small-box check of the crossing-ratio optimizer."""

import itertools
from pathlib import Path
import os
import unittest

import numpy as np

from population import (
    ANCHORS,
    CONTROL,
    PANEL,
    T,
    U,
    crossing_optimum,
    field_boxes,
    population,
    positional,
    qr_check,
    r22_operator,
)


class CrossingOptimumTest(unittest.TestCase):
    def test_vertex_search_agrees_with_exhaustive_enumeration(self):
        names = np.array(["a", "a", "b", "b", "c", "c", "d", "d"])
        b2 = np.array([5.0, 4.7, 5.2, 4.9, 4.5, 4.8, 5.1, 4.6])
        b3 = np.array([4.1, 4.0, 4.2, 4.3, 4.0, 4.1, 4.2, 4.0])
        contrast = np.array([0.24, 0.18, 0.15, 0.30, 0.20, 0.17, 0.25, 0.16])
        c = np.array([0.20, 0.22, 0.23, 0.19, 0.25, 0.21, 0.18, 0.20])
        optimum = min(
            np.dot(contrast, np.where(bits, b2, b3)) / np.dot(c, np.where(bits, b2, b3))
            for bits in (
                np.array(bits, dtype=bool)
                for bits in itertools.product((0, 1), repeat=8)
            )
        )
        num, den, flags, groups = crossing_optimum(
            names, set(names), b2, b3, contrast, c
        )
        self.assertAlmostEqual(num / den, optimum, places=14)
        self.assertEqual(len(flags), 8)
        self.assertEqual(len(groups), 8)

    def test_signed_coefficients_and_shared_choices(self):
        names = np.array(["a", "a", "b", "b", "c"])
        second = np.array([4.50, 4.65, 4.56, 4.91, 4.80])
        third = np.array([4.57, 4.12, 4.73, 4.36, 4.20])
        contrast = np.array([0.31, -0.02, 0.1, 0.4, -8])
        cal = np.array([0.22, 0.13, -0.1, 0.51, 2])
        for by_host in [False, True]:
            n = 2 if by_host else 4
            num, den, _, groups = crossing_optimum(
                names, {"a", "b"}, second, third, contrast, cal, by_host
            )
            self.assertEqual(len(groups), n)
            ratios = []
            for bits in itertools.product((0, 1), repeat=n):
                choices = np.repeat(bits, 4 // n)
                signal = np.where(choices, second[:4], third[:4])
                ratios.append((contrast[:4] @ signal) / (cal[:4] @ signal))
            self.assertAlmostEqual(num / den, min(ratios), places=14)

    def test_rejects_nonpositive_shift_at_any_corner(self):
        names = np.array(["a", "b"])
        with self.assertRaisesRegex(ValueError, "nonpositive calibration"):
            crossing_optimum(
                names,
                set(names),
                np.array([4.0, 5.0]),
                np.array([5.0, 4.0]),
                np.ones(2),
                np.array([1.0, -0.9]),
            )

    @unittest.skipUnless(
        os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
    )
    def test_affected_stars_leak_into_fitted_controls(self):
        r22, pp = (Path(os.environ[k]) for k in ("R22_INPUTS", "PP_INPUTS"))
        names, _, second, third = population(r22)
        hosts = sorted(set(names))
        weights = positional(pp)
        boxes = field_boxes(r22)
        cap = min(boxes[h][1] for h in ANCHORS)
        active = {h for h in hosts if boxes[h][0] < cap}
        self.assertTrue(active.isdisjoint(CONTROL))
        joint, cepheid, mapping, _ = r22_operator(r22)
        c = np.array(
            [
                T[PANEL.index(h)] / U if h in PANEL else -0.5 if h in CONTROL else 0
                for h in hosts
            ]
        )
        w = np.array([weights[h] for h in hosts])
        p = mapping[:37, :2150]
        self.assertEqual((p < -1e-12).sum(), 34844)
        for grouped, target in [(True, 0.047731397949), (False, 0.046771916619)]:
            num, den, flags, choices = crossing_optimum(
                names, active, second, third, c @ p, w @ p, grouped
            )
            self.assertAlmostEqual(0.048 * num / den, target, places=11)
        self.assertEqual((len(choices), flags.sum()), (1982, 1169))
        injection = np.zeros(3215)
        for row, two in zip(choices, flags, strict=True):
            injection[row] = (second if two else third)[row] * 0.048 / den
        fitted = cepheid(injection)
        self.assertLess(qr_check(r22, injection, fitted), 1e-10)
        self.assertAlmostEqual(w @ fitted[:37], 0.048, places=11)
        self.assertLess(c @ fitted[:37], 0.04736512)
        self.assertAlmostEqual(-joint(injection)[42], 0.047069351118, places=11)
        np.testing.assert_allclose(
            [fitted[hosts.index(h)] for h in CONTROL],
            [0.001501281918, 0.000795056754],
            atol=1e-11,
            rtol=0,
        )


if __name__ == "__main__":
    unittest.main()
