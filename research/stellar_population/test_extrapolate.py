"""Verify the finite cover independently using tensor Bernstein bounds."""

from fractions import Fraction as F
import itertools
from pathlib import Path
import tempfile
import unittest

import extrapolate as e
from extrapolate import Y, EPS, inputs, chosen


def basis(low, high):
    return (
        (1, low, low**2, low**3),
        (1, (2 * low + high) / 3, low * (low + 2 * high) / 3, low**2 * high),
        (1, (low + 2 * high) / 3, high * (high + 2 * low) / 3, low * high**2),
        (1, high, high**2, high**3),
    )


def bernstein(row, polys):
    x, h = row[:3], row[3:6]
    choices = [basis(a - b, a + b) for a, b in zip(x, h, strict=True)]
    cost = sum(
        w * Y[i][j] + abs(w) * EPS
        for j in (0, 1)
        for i, w in enumerate(row[6 + 3 * j : 9 + 3 * j])
    )
    m = []
    for vectors in itertools.product(*choices):
        value = -cost
        for j, (poly, width) in enumerate(polys):
            for k, (b, d) in enumerate(zip(poly, width, strict=True)):
                coeff = sum(row[6 + 3 * j + i] * v[k] for i, v in enumerate(vectors))
                value += coeff * b - abs(coeff) * d
        m.append(value)
    return min(m)


class TestExtrapolation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.polys = inputs()
        cls.rows = chosen()

    def test_exact_bernstein_separation(self):
        # The tensor basis coefficients are affine functions of the eight
        # shared cubic coefficients. Minimize each over their full box.
        lower = min(bernstein(row, self.polys) for row in self.rows)
        self.assertGreater(lower, F(".000066"))
        self.assertLess(lower, F(".000067"))

    def test_coverage_without_volume_count(self):
        # Partition every axis at all endpoints and check one interior
        # sample of every resulting cell. All boundaries are included.
        def cells(j):
            lo, hi = e.BOX[j]
            ex = sorted(
                set(
                    [lo, hi]
                    + [
                        row[j] + sign * row[j + 3]
                        for row in self.rows
                        for sign in (-1, 1)
                    ]
                )
            )
            self.assertEqual((ex[0], ex[-1]), (lo, hi))
            return [(a + b) / 2 for a, b in itertools.pairwise(ex)]

        for x in itertools.product(*(cells(i) for i in range(3))):
            self.assertEqual(
                sum(
                    all(abs(v - row[i]) < row[i + 3] for i, v in enumerate(x))
                    for row in self.rows
                ),
                1,
            )

    def test_exterior(self):
        outside = e.outer_cover(self.polys)
        self.assertEqual(len(outside), 52)
        for i, k in enumerate(e.ROWS):
            intervals = [e.BOX[i]]
            for j, x, h, ym, yp in outside:
                if k != j:
                    continue
                intervals.append((x - h, x + h))
                self.assertEqual((ym, yp), e.Y[i])
                values = basis(x - h, x + h)

                def excluded(poly, width, y):
                    lower = [
                        sum(v * (a - b) for v, a, b in zip(w, poly, width, strict=True))
                        for w in values
                    ]
                    upper = [
                        sum(v * (a + b) for v, a, b in zip(w, poly, width, strict=True))
                        for w in values
                    ]
                    return max(upper) < y - EPS or min(lower) > y + EPS

                self.assertTrue(
                    any(
                        excluded(*p, y)
                        for p, y in zip(self.polys, (ym, yp), strict=True)
                    )
                )
            intervals.sort()
            self.assertEqual((intervals[0][0], intervals[-1][1]), (0, 12))
            for a, b in itertools.pairwise(intervals):
                self.assertEqual(a[1], b[0])

    def test_wrong_sign_incomplete_duplicated_and_displaced(self):
        r = self.rows[0]
        self.assertGreater(e.verify(self.polys, self.rows), F(".00002"))
        bad = r[:6] + tuple(-a for a in r[6:])
        for rows in (
            [bad] + self.rows[1:],
            self.rows[:-1],
            self.rows + [r],
            [(F(12),) + r[1:]] + self.rows[1:],
        ):
            with self.assertRaises(ValueError):
                e.verify(self.polys, rows)
        a, w = self.polys[1]
        with self.assertRaises(ValueError):
            e.tails(a, (w[0], w[1], w[2], F(1)))

    def test_search_recreates_a_valid_cover(self):
        other = e.generate(self.polys)
        self.assertGreater(e.verify(self.polys, other), 0)

    def test_message_changes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            outer = e.outer_cover(self.polys)
            e.stage(p, outer, self.rows, False)
            e.stage(p, outer, self.rows, True)
            f = p / "data/interior.csv"
            f.write_bytes(f.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "changed interior"):
                e.stage(p, outer, self.rows, True)
