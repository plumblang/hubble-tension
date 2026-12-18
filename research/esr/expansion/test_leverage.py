"""Numerical checks on the observation design and its finite-window reanalysis."""

from collections import Counter
import unittest
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

from finite_clock import Finite, conditional, windows
from leverage import spans, finite, point, target
from histories import menu
from observations import Block, K
from test_search import rows, approx_derivative
from test_results import one


class Leverage(unittest.TestCase):
    def test_continuum_extremizers(self):
        for left, right in [
            (1.8, 2.2),
            (1.93, 2.2),
            (1.8, 1.92),
            (1.85, 2.13),
            windows()["figure"][:2],
        ]:
            x, width, y = spans(left, right)
            for p in (1.5, 2.0, 3.0, 4.0):
                (lo, v), (hi, u) = finite(left, right, p)
                self.assertGreaterEqual(lo, 1.0)
                self.assertGreaterEqual(hi, lo)
                # Integrate the bang-bang histories directly, without the analytic areas.
                for bound, f, cut in [
                    (lo, lambda t: np.exp(-p * max(0.0, t - (width - v))), width - v),
                    (hi, lambda t: np.exp(-p * min(t, u)), u),
                ]:
                    numer = quad(f, -x, width + y, points=[cut])[0]
                    denom = quad(f, 0, width, points=[cut])[0]
                    self.assertAlmostEqual(bound, numer / denom, places=11)
                for rate in np.linspace(0, p, 13):

                    def curve(t):
                        return np.exp(-rate * t)

                    ratio = quad(curve, -x, width + y)[0] / quad(curve, 0, width)[0]
                    self.assertLessEqual(lo - 1e-12, ratio)
                    self.assertGreaterEqual(hi + 1e-12, ratio)
        with self.assertRaises(ValueError):
            finite(1.7, 2.1, 2)
        with self.assertRaises(ValueError):
            finite(2.0, 2.0, 2)

    def test_design(self):
        limits = point(2.0, 2)
        self.assertAlmostEqual(target(limits, 200, True)[3], 7.019214233, places=7)
        for r in rows("clock_design"):
            if r["max_error"]:
                self.assertAlmostEqual(
                    float(r["edge_hi"]) - float(r["edge_lo"]), 0.09, places=8
                )
        self.assertEqual(len(rows("window_proof")), 9)
        for r in rows("clock_pair"):
            self.assertAlmostEqual(
                norm.cdf(-float(r["gap"]) / (2 * float(r["sigma_for_5pct"]))), 0.05
            )
        t = one("clock_pair", observable="drift_cm_s_decade", z1=2)
        self.assertGreater(float(t["long"]), 0.0)
        self.assertLess(float(t["short"]), 0.0)

    def test_operator(self):
        cc = Block(
            np.array([1.965, 0.5]),
            np.array([186.5, 99]),
            np.array([[2025.0, 90.0], [90.0, 25.0]]),
            np.array(["rate", "rate"]),
        )
        m = menu()["lcdm"]
        t = m.box()[2]
        cond, err = conditional(cc)(m, t)
        self.assertAlmostEqual(
            cond, 186.5 + 90 / 25 * (70 / m.evaluate([0.5], t)[0][0] - 99)
        )
        self.assertAlmostEqual(err**2, 2025.0 - 90**2 / 25)
        from histories import Evaluator

        for interval in windows().values():
            a, b, c = interval
            proxy = Finite(cc, interval)
            evaluate = Evaluator(proxy.z).at(m)

            def pred(v):
                r, _, dr, _ = evaluate(v)
                return proxy.intervals(v, r, dr)

            dt = quad(lambda z: K * m.evaluate([z], t)[0][0] / t[0] / (1 + z), a, b)[0]
            g, deriv = pred(t)
            self.assertAlmostEqual(
                np.linalg.solve(cc.W, g)[0], K * (b - a) / ((1 + c) * dt), places=9
            )
            np.testing.assert_allclose(
                deriv, approx_derivative(lambda v: pred(v)[0], t), rtol=2e-7
            )

    def test_refit(self):
        table = rows("finite_clock")
        self.assertEqual(len(table), 6 * 2128)
        for name in "des", "des_step":
            labels = Counter(
                r["model"] for key in ("fits/", "roots/") for r in rows(key + name)
            )
            for op in "omit", "figure", "table_factor":
                fit = [r for r in table if r["panel"] == name and r["operator"] == op]
                self.assertEqual(Counter(r["model"] for r in fit), labels)
                for r in fit:
                    self.assertAlmostEqual(
                        float(r["chi2"]),
                        sum(float(r[k]) for k in ("sn", "cc", "bao")),
                        delta=1e-5,
                    )
                    if op != "omit":
                        self.assertLessEqual(
                            float(r["figure_cost" if op == "figure" else "table_cost"]),
                            float(r["cc"]) + 1e-6,
                        )
