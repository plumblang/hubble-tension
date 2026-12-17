import csv
import unittest
import numpy as np
from reproduce import HERE, LOG, rate


class Reference(unittest.TestCase):
    def test_scores(self):
        with (HERE / "parity.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 14)
        for r in rows:
            for col in ("nll", "tree", "params", "total"):
                self.assertLess(abs(float(r["delta_" + col])), 0.005, (r, col))

    def test_branches(self):
        x = np.linspace(1, 3.26137, 501)
        with (HERE / "fits.csv").open() as f:
            fits = list(csv.DictReader(f))
        self.assertEqual(
            {(r["data"], r["model"]) for r in fits},
            {(s, m) for s in ("CC", "SN") for m in LOG},
        )
        for r in fits:
            name = r["model"]
            p = [float(r[k]) for k in ("a", "b", "d") if r[k]]
            a, b, d = (p + [1, 1])[:3]
            y = {
                "coast": lambda: a * x**2,
                "lcdm": lambda: a + b * x**3,
                "exponential": lambda: a / b**x,
                "stretch": lambda: a ** (x**b),
                "indexpower": lambda: a * x ** (x**b),
                "selfpower": lambda: a * x**x,
                "powerlaw": lambda: a * x**b,
                "doubleexp": lambda: a ** (b**x),
                "cubic": lambda: x**2 * (a + x),
                "fluid": lambda: a + b * x**d,
            }[name]()
            self.assertTrue(np.all(np.isfinite(y) & (y > 0)))
            np.testing.assert_allclose(rate(name, x, p) ** 2, y, rtol=1e-13)
            self.assertAlmostEqual(np.sqrt(y[0]), float(r["H0"]), places=6)
