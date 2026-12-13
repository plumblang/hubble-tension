"""Independent range, rounding and source-identity challenges."""

import csv
from fractions import Fraction as F
import itertools
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import conversion as r


def cubic(a, x):
    return sum(c * x**i for i, c in enumerate(a))


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with r.SOURCE.open() as stream:
            cls.rows = list(csv.DictReader(stream))
        cls.m, cls.p = r.polynomials()
        with (r.HERE / "loadings.csv").open() as stream:
            stars = list(csv.DictReader(stream))
        cls.j = np.array([int(row["base"]) for row in stars])
        cls.k = np.array([int(row["step"]) for row in stars])

    def test_derivative_extrema(self):
        # Both upward and downward quadratics. Check true extrema, independently
        # of the three-coefficient bound, at every adverse sign per power.
        radii = [
            [F(1, 2 * 10 ** len(row[key].split(".")[1])) for key in "bcd"]
            for row in self.rows
        ]
        for tag in ("mean", "delta"):
            weights = [
                F(1, 9) if tag == "mean" else F(8, 9) if i == 2 else F(-1, 9)
                for i in range(9)
            ]
            low = []
            for signs in itertools.product((-1, 1), repeat=3):
                b, c, d = [
                    sum(
                        w * F(row[k]) + abs(w) * s * e[j]
                        for w, row, e in zip(weights, self.rows, radii, strict=True)
                    )
                    for j, (k, s) in enumerate(zip("bcd", signs, strict=True))
                ]
                points = [F(84, 10), F(93, 10)]
                vertex = -c / (3 * d)
                if points[0] <= vertex <= points[1]:
                    points.append(vertex)
                low.append(min(b + 2 * c * x + 3 * d * x * x for x in points))
            self.assertGreater(min(low), F(".29") if tag == "mean" else F(".049"))

    def test_transcription(self):
        self.assertEqual(self.rows[6]["id"], "D16")
        for key, want in (("printed_a", "3008.6637"), ("a", "8.6637")):
            poly = [F(self.rows[6][k]) for k in (key, "b", "c", "d")]
            self.assertEqual(cubic(poly, 9), F(want))
        bad = r.SOURCE.read_text().replace("3706.8072,706.8072", "3706.8072,3706.8072")
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "z94.csv"
            f.write_text(bad)
            with self.assertRaisesRegex(ValueError, "intercept"):
                r.polynomials(f)
            f.write_text(bad.replace("PP04-O3N2", "PP04-N2"))
            with self.assertRaisesRegex(ValueError, "axes"):
                r.polynomials(f)
        with self.assertRaisesRegex(ValueError, "unverified"):
            r.pinned(b"", "Polynomial.zip")

    def test_direct_and_marginal_ranges(self):
        # Solve the monotone inverse independently using a shifted power basis.
        m, p = [np.polynomial.Polynomial(list(map(float, c))) for c in (self.m, self.p)]
        a = self.j / 100000
        b = (self.j + self.k) / 100000
        lo = np.full(len(a), 8.4)
        hi = np.full(len(a), 9.3)
        mask = (m(lo) <= a) & (m(hi) >= a) & (p(lo) <= b) & (p(hi) >= b)
        self.assertEqual(int((a < m(lo)).sum()), 1)
        self.assertEqual(int((b > p(hi)).sum()), 24)
        self.assertEqual(int(mask.sum()), 2568)
        x = np.full(int(mask.sum()), 8.8)
        centered = m(np.polynomial.Polynomial([8.8, 1]))
        for _ in range(15):
            x -= (centered(x - 8.8) - a[mask]) / centered.deriv()(x - 8.8)
        self.assertTrue(np.all((x >= 8.4) & (x <= 9.3)))
        np.testing.assert_allclose(m(x), a[mask], rtol=0, atol=2e-12)
        residual = p(x) - b[mask]
        self.assertTrue(np.all((residual > -0.04982) & (residual < -0.009)))

    def test_all_cell_separators(self):
        xs = r.separators(self.m, self.p, self.j, self.k)
        worst = (F(10), None)
        for i, v in enumerate(xs):
            x = F(v, 10**8)
            a = cubic(self.m, x) - F(int(self.j[i]), 100000)
            b = F(int(self.j[i] + self.k[i]), 100000) - cubic(self.p, x)
            self.assertGreater(min(a, b), F(".0040469"))
            worst = min(worst, (max(a, b), i))
        self.assertEqual(worst[1], 383)
        self.assertLess(worst[0], F(".004047"))
        self.assertEqual(xs.count(930000000), 18)
        altered = self.k.copy()
        altered[383] -= 20
        with self.assertRaisesRegex(ValueError, "separation"):
            r.separators(self.m, self.p, self.j, altered)

    def test_constructed_curve_and_fold(self):
        x = r.alternative(self.j, self.k)
        for i, n in enumerate(x):
            t = F(n, 10**9)
            self.assertEqual(round(cubic(r.MSTAR, t) * 100000), self.j[i])
            self.assertEqual(round(cubic(r.PSTAR, t) * 100000), self.j[i] + self.k[i])
        self.assertLess(self.j[2006], self.j[2007])
        self.assertGreater(x[2006], x[2007])
        self.assertGreater(self.j[2006] + self.k[2006], self.j[2007] + self.k[2007])
        self.assertLess(cubic(self.m, F("9.48")), cubic(self.m, F("9.45")))

    def test_cell_gap(self):
        a, b, d = [F(i, 1 << 57) for i in r.EDGES]
        eps = F(16789488533504, 1 << 57)
        self.assertLess(a, b - eps)
        self.assertEqual(b - eps, d + eps)
        self.assertGreater(b - eps, a + eps)
        for edge in (a, b, d):
            value = np.float32(float(edge))
            self.assertLess(float(np.spacing(value)), 1e-10)

    def test_staged_order(self):
        data = [["r0", 0, 1, 874254, 7340, 902528408, 127191378]]
        with tempfile.TemporaryDirectory() as d:
            r.stage(Path(d), data, False)
            r.stage(Path(d), data, True)
            data[0][3] += 1
            with self.assertRaisesRegex(ValueError, "sample"):
                r.stage(Path(d), data, True)


@unittest.skipUnless(os.getenv("R22_INPUTS"), "set R22_INPUTS to the pinned release")
class Original(unittest.TestCase):
    def test_published_entries(self):
        root = Path(os.environ["R22_INPUTS"])
        _, g, z, _, v = r.mc.raw_design(root)
        gap = r.order_test(root, g, z, v)
        self.assertEqual(gap, F(16789488533504, 1 << 57))
        v[0, 2007] = v[0, 2006]
        with self.assertRaisesRegex(ValueError, "covariance"):
            r.order_test(root, g, z, v)
        g[2006] = g[0]
        with self.assertRaisesRegex(ValueError, "host"):
            r.order_test(root, g, z, v)


@unittest.skipUnless(
    os.getenv("Z94_ARCHIVES"), "set Z94_ARCHIVES to both source archives"
)
class Archives(unittest.TestCase):
    def test_pinned_sources(self):
        self.assertEqual(
            r.polynomials(), r.polynomials(archives=Path(os.environ["Z94_ARCHIVES"]))
        )
