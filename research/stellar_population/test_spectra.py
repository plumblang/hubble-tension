from decimal import Decimal as D, localcontext
from itertools import product
from pathlib import Path
import math
import os
import unittest

import spectra as s


def independent(values):
    with localcontext() as ctx:
        ctx.prec = 55
        a, b, c, d, e = map(lambda v: D(str(v)), values)
        x = ((a + b + c) / 100).log10()
        z = (
            D("9.265")
            - D(".33") * x
            - D(".202") * x**2
            - D(".207") * x**3
            - D(".333") * x**4
        )
        direct = D("8.73") - D(".32") * ((c / 100).log10() - (e / d).log10())
        via = D("342.0709") - D("114.2818") * z + D("12.942") * z**2 - D(".4843") * z**3
        return float(z), float(direct), float(via - direct)


class Vlt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.flux, cls.offsets = s.read()

    def test_dereddened_lines(self):
        self.assertEqual(list(self.flux), list(range(3, 18)))
        self.assertEqual(self.offsets[8], (66, 55))
        for i, spec in self.flux.items():
            z, d, g = s.diagnose(spec.ratios)
            a, b, c = independent(spec.ratios)
            self.assertAlmostEqual(z, a, 13)
            self.assertAlmostEqual(d, b, 13)
            if i == 9:
                self.assertGreater(a, 9.3)
                self.assertIsNone(g)
            else:
                self.assertGreater(c, 0.008)
                self.assertLess(c, 0.225)
                self.assertAlmostEqual(g, c, 13)

    def test_one_common_offset(self):
        h, m, w = s.extremal(self.flux)
        self.assertAlmostEqual(m, 0.120789516970685, 13)
        self.assertAlmostEqual(h, 0.0652659348707155, 13)
        self.assertLess(w, 2.5052831)
        self.assertGreater(w, 2.5052829)
        for i, spec in self.flux.items():
            if i == 9:
                continue
            faces = [
                (v - e, v + e) for v, e in zip(spec.ratios, spec.widths, strict=True)
            ]
            gaps = [independent(x)[2] for x in product(*faces)]
            if i == 8:
                self.assertAlmostEqual(min(gaps), m + h, 13)
            elif i == 17:
                self.assertAlmostEqual(max(gaps), m - h, 13)
            else:
                self.assertGreater(max(gaps), m - h)
                self.assertLess(min(gaps), m + h)

    def test_continuous_faces(self):
        for i, direction in [(8, 1), (17, -1)]:
            spec = self.flux[i]
            for w in [1, 2.5052829]:
                a, b, c, d, e = spec.along(direction * w)
                lo, hi = [
                    spec.ratios[2] + sign * w * spec.widths[2] for sign in (-1, 1)
                ]
                points = [
                    s.diagnose([a, b, lo + (hi - lo) * j / 100, d, e])[2]
                    for j in range(101)
                ]
                self.assertTrue(all(x < y for x, y in zip(points, points[1:])))
                self.assertEqual(c, lo if direction == 1 else hi)

    def test_threshold(self):
        for i, spec in self.flux.items():
            if i == 9:
                continue
            left, right = D("-2.5052831"), D("2.5052831")

            def gap(t):
                return independent(
                    [
                        D(x) + t * d * k
                        for x, d, k in zip(
                            spec.ratios, spec.widths, (1, 1, -1, -1, 1), strict=True
                        )
                    ]
                )[2]

            self.assertLess(gap(right), 0.126924775)
            self.assertGreater(gap(left), 0.126924775)
            for _ in range(44):
                mid = (left + right) / 2
                if gap(mid) > 0.126924775:
                    left = mid
                else:
                    right = mid
            self.assertAlmostEqual(gap(right), 0.126924775, 12)

    def test_refusals(self):
        with self.assertRaisesRegex(ValueError, "outside the cubic"):
            s.gap(self.flux[9], 0)
        with self.assertRaisesRegex(ValueError, "positive"):
            s.diagnose([50, 10, 20, 280, 0])
        with self.assertRaisesRegex(ValueError, "O3N2"):
            s.diagnose([50, 10, 200, 280, 1])

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned Table 2 required")
    def test_overlapping_regions(self):
        rows = list(s.match_regions(Path(os.environ["R22_INPUTS"])))
        self.assertEqual(
            [(r[0], r[1]) for r in rows],
            [("H02", 5), ("H03", 6), ("H07", 9), ("H09", 13), ("H11", 14), ("H12", 16)],
        )
        self.assertTrue(all(1.54 < r[2] < 4.41 and r[3] > 11 for r in rows))
        self.assertEqual([r[0] for r in rows if r[-1] is None], ["H07"])
        residuals = [r[-1] for r in rows if r[-1] is not None]
        self.assertAlmostEqual(sum(residuals) / 5, 0.009483, 6)
        self.assertAlmostEqual(
            math.sqrt(sum(t * t for t in residuals) / 5), 0.053631, 6
        )

    @unittest.skipUnless(os.getenv("VLT_SOURCES"), "original VLT tables required")
    def test_sources(self):
        s.verify_sources(Path(os.environ["VLT_SOURCES"]))


if __name__ == "__main__":
    unittest.main()
