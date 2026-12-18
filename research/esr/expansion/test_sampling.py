"""Regression tests for time information lost to finite observational sampling."""

from collections import Counter
from types import SimpleNamespace
import unittest

import numpy as np

from sampling import (
    H,
    L,
    MID,
    P,
    R,
    U,
    V,
    MODES,
    KNOTS,
    LEFT,
    check_sampling,
    monotone,
    selected,
    BASES,
    certificate,
)
from sampling_caps import search, obstruction
from sampling_pair import calculate
from test_search import OUT, rows


class Sampling(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sections = {(p, k): s for p, k, s in selected(OUT)}
        cls.control = cls.sections["des", "lcdm"]

    def test_changed_observations(self):
        study = SimpleNamespace(
            sn={"des": SimpleNamespace(z=np.array([0.1, 1.14418]))},
            bao=SimpleNamespace(
                z=np.array([1.484, 1.484, 2.33, 2.33]),
                role=np.array(["bao.d_m_over_r_d", "bao.d_h_over_r_d"] * 2),
            ),
            cc=SimpleNamespace(z=np.array([1.363, 1.965])),
        )
        check_sampling(study)
        for block in (study.cc, study.sn["des"], study.bao):
            z = block.z.copy()
            block.z[0] = 1.88
            with self.assertRaises(ValueError):
                check_sampling(study)
            block.z = z

    def test_all_moments(self):
        table = rows("sampling")
        self.assertEqual(len(self.sections), 383)
        self.assertEqual(len(table), 383 * 6)
        widths = Counter()
        for i in range(0, len(table), 2):
            for sign, r in zip((-1, 1), table[i : i + 2], strict=True):
                s = self.sections[r["panel"], r["model"]]
                mode = r["operator"]
                self.assertEqual(int(r["sign"]), sign)
                y, m = monotone(s, mode, sign)
                self.assertAlmostEqual(y, float(r["edge_Myr"]), delta=1e-6)
                self.assertGreaterEqual(min(m), 0)
                self.assertAlmostEqual(s.right + sum(m), s.left, places=12)
                if mode == "point":
                    self.assertAlmostEqual(s.right + sum(m[~LEFT]), s.mid, places=12)
                # Independently integrate the step levels on the common knots.
                levels = s.left - np.cumsum(m)[:-1]
                area = levels @ np.diff(KNOTS)
                ages = levels * np.diff(np.log(KNOTS))
                self.assertAlmostEqual(area, s.radial, places=12)
                if mode == "window":
                    self.assertAlmostEqual(sum(ages[2:5]), s.window, places=12)
                self.assertAlmostEqual(sum(ages[1:6]) * s.scale, y, places=8)
            low, high = map(lambda item: float(item["edge_Myr"]), table[i : i + 2])
            self.assertLess(low, high)
            if high - low > 90:
                widths[mode] += 1
        self.assertEqual(widths, Counter(omit=382, point=18))

    def test_continuous_envelopes(self):
        self.assertEqual(len(rows("sampling_proof")), 23)
        self.assertEqual(len(rows("sampling_envelopes")), 9)
        for (mode, sign), active in BASES.items():
            for indices in active:
                _, price, _ = certificate(mode, sign, indices)
                x = np.linspace(L, H, 5001)
                upper = price[0] + price[1] * (x - L)
                if mode == "point":
                    upper += price[2] * (x <= MID)
                if mode == "window":
                    upper += price[2] * np.log(np.clip(x, U, V) / U)
                self.assertGreater(
                    min(upper - sign * np.log(np.clip(x, P, R) / P)), -1e-12
                )

    def test_refinement_and_obstructions(self):
        table = rows("sampling_caps")
        self.assertEqual(len(table), 383 * 12)
        count = Counter()
        for r in table:
            cap, mode, sign = int(r["cap"]), r["operator"], int(r["sign"])
            if r["status"] != "compatible":
                count[cap, mode] += 1
                self.assertFalse(r["inner_Myr"])
                why, excess = obstruction(
                    self.sections[r["panel"], r["model"]], cap, mode
                )
                self.assertEqual(r["status"], why)
                self.assertGreater(excess, 1e-5)
                continue
            coarse, fine = [float(r[s]) for s in ("inner_Myr", "fine_inner")]
            self.assertLessEqual(sign * (coarse - fine), 1e-6)
            for col, gap in (("outer_Myr", "gap_Myr"), ("fine_outer", "fine_gap")):
                up = float(r[col])
                self.assertGreaterEqual(sign * (up - fine), -1e-6)
                self.assertGreaterEqual(float(r[gap]), -1e-6)
                self.assertLess(float(r[gap]), 0.025)
        self.assertEqual(
            count,
            {(2, "omit"): 18, (2, "point"): 22, (2, "window"): 22, (3, "window"): 2},
        )

    def test_direct_quadrature_and_bound(self):
        s = self.control
        x, w = np.polynomial.legendre.leggauss(12)
        for cap in (2, 3):
            for mode in MODES:
                for sign in (-1, 1):
                    fit = search(s, cap, mode, sign, count=256)
                    z = fit.grid
                    q = fit.values
                    self.assertTrue(np.all(np.diff(q) <= 1e-11))
                    self.assertTrue(np.all(np.diff(z**cap * q) >= -1e-10))
                    if mode == "point":
                        self.assertAlmostEqual(q[z == MID][0], s.mid, places=10)
                    points = z[:-1, None] + (1 + x) * np.diff(z)[:, None] / 2
                    # Interpolate in x^-s. Integrate independently of the LP weights.
                    fraction = (points ** (-cap) - z[:-1, None] ** (-cap)) / np.diff(
                        z ** (-cap)
                    )[:, None]
                    values = q[:-1, None] + fraction * np.diff(q)[:, None]
                    masses = values * w * np.diff(z)[:, None] / 2
                    self.assertAlmostEqual(masses.sum(), s.radial, places=10)

                    def duration(left, right):
                        return (masses / points)[
                            (points > left) & (points < right)
                        ].sum()

                    if mode == "window":
                        self.assertAlmostEqual(duration(U, V), s.window, places=10)
                    self.assertAlmostEqual(
                        duration(P, R) * s.scale, fit.inner, places=7
                    )
                    self.assertGreater(sign * (fit.outer - fit.inner), -1e-7)

    def test_continuous_pair(self):
        a, b = calculate(OUT)
        self.assertGreater(b[1] - a[1], 91)
        self.assertGreater(b[2] - a[2], 53)
        self.assertLess(b[3], a[3])
        self.assertGreater(min(a[4], b[4]), 80)
        short, long = rows("sampling_pair")
        for name in ("clocks", "sn", "bao", "body_sha256"):
            self.assertEqual(short[name], long[name])
