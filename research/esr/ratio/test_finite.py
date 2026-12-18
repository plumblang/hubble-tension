"""Independent checks of the rate ambiguity of a finite radial window."""

import unittest
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import quad

from finite import bins, fid, log_rate
from test_study import CACHE, OUT, STD, item, table


def integrate(t, slope, L):
    cuts = [-slope / L, (2 - slope) / L] if L else []
    return quad(
        lambda v: min(2, max(0, slope + L * v)), 0, t, points=cuts, epsabs=1e-12
    )[0]


class Window(unittest.TestCase):
    def test_continuity(self):
        for L in [0, 1e-8, 4, 354, -354, -4, -1e-8]:
            for v in [0, 1.4, 2]:
                for t in [-0.08, 0, 0.07]:
                    self.assertAlmostEqual(
                        log_rate(t, v, L), integrate(t, v, L), places=12
                    )

    def test_table(self):
        self.assertEqual(len(table("finite_checks")), 34)
        rows = table("finite_bins")
        self.assertTrue(
            all(float(r["lo95"]) < 0.6343 and 0.6522 < float(r["hi95"]) for r in rows)
        )
        for sample in table("finite_witness"):
            below, above = [
                item("finite_bins", rule="matched", omega_or_L=sample[k])
                for k in ("insufficient_L", "sufficient_L")
            ]
            self.assertGreater(float(below["R_min"]), float(sample["R"]))
            self.assertLess(float(above["R_min"]), float(sample["R"]))
        self.assertLess(
            max(float(r["interpolation_error"]) for r in table("finite_slope")), 3e-9
        )


@unittest.skipUnless(CACHE, "needs published distances")
class Live(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.inputs = bins(
            SimpleNamespace(cache=Path(CACHE), out=OUT, std=STD, offline=True)
        )

    def test_endpoints(self):
        for w in self.inputs:
            x = np.linspace(1 + w.start, 1 + w.stop, 2001)
            for omega in (0, 0.315):
                (l, h), _ = w.limits(omega)
                q = np.square((1 + w.target) / x)
                g = fid(x) / fid(1 + w.mean) if omega else np.ones_like(x)
                for r, fn, sign in [(l, np.minimum, 1), (h, np.maximum, -1)]:
                    f = g * fn(1, q)
                    chord = np.interp(x, x[::2000], f[::2000])
                    self.assertGreater(np.min(sign * (f - chord)), -1e-12)
                    self.assertAlmostEqual(np.interp(1 + w.mean, x, chord), r)

    def test_windows_and_bridge(self):
        for row in table("finite_witness"):
            L = float(row["bend"])
            for w, col, direction, end in zip(
                self.inputs, ["low", "high"], [1, -1], ["a", "b"], strict=True
            ):
                s, u = float(row["s_" + col]), float(row["U_" + col])

                def value(t, u=u, s=s, deriv=L * direction):
                    return u * np.exp(-integrate(t, s, deriv))

                pred = sum(
                    a
                    * value(v)
                    * np.sqrt(
                        (0.315 * (1 + z) ** 3 + 0.685)
                        / (0.315 * (1 + w.mean) ** 3 + 0.685)
                    )
                    for v, z, a in zip(w.t, w.z, w.raw, strict=True)
                )
                self.assertAlmostEqual(pred, w.observed, places=10)
                edge = w.stop if direction == 1 else w.start
                t = np.log((1 + edge) / (1 + w.target))
                self.assertAlmostEqual(value(t), float(row["U_" + end]))
                self.assertAlmostEqual(
                    np.clip(s + L * direction * t, 0, 2), float(row["s_" + end])
                )
            x = np.array([0, 0.125, 0.875, 1])
            y = np.array(
                [float(row["s_" + key]) for key in ["a", "middle", "middle", "b"]]
            )
            jump = np.trapezoid(y, x) * np.log(2.4 / 1.8)
            self.assertTrue(np.min(y) >= 0 and np.max(y) <= 2)
            self.assertAlmostEqual(np.exp(jump), float(row["U_a"]) / float(row["U_b"]))
