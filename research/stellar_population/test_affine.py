"""Independent moment, field-order, least-pair and noise checks."""

import csv
from fractions import Fraction as F
import io
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.stats import norm

from abundance_errors import CHECKS
import affine as a
import coincidence as c
import sharp_weights as sw
from test_coincidence import qr_coefficients


class BoundaryTests(unittest.TestCase):
    def test_examples_bracket_the_normal_quantiles(self):
        rows = list(csv.DictReader(io.StringIO(a.scales())))
        self.assertEqual(len(rows), 4)
        for t in rows:
            minimum = float(t["signal_lo"]) - 0.012
            maximum = float(t["signal_hi"]) - 0.012
            sigma = (minimum + maximum) / (4 * (norm.ppf(0.995) + norm.ppf(0.9)))
            self.assertLess(float(t["sigma_lo"]), sigma)
            self.assertGreater(float(t["sigma_hi"]), sigma)
            self.assertLess(float(t["abundance_lo"]), (minimum + maximum) / 1.6)
            self.assertGreater(float(t["abundance_hi"]), (minimum + maximum) / 1.6)

    def test_sharp_width_at_unknown_abundance(self):
        for _, value, lo, hi, _ in CHECKS:
            for mass in (lo, hi):
                amp = c.LOW * value / mass
                gamma = F(1, 5)
                critical = (amp / 4 - c.BIAS) / gamma
                for d in (F(0), critical / 2, critical, critical * 2):
                    for z in (F(-1, 4), F(2, 7)):
                        for sign in (-1, 1):
                            offset = sign * min(d, critical)
                            force = (
                                amp * (1 + sign) / 2
                                + gamma * (z - offset)
                                - sign * c.BIAS
                            )
                            calibration = amp / 2 + gamma * (z + offset) + sign * c.BIAS
                            self.assertEqual(
                                force - calibration,
                                sign * max(0, amp / 2 - 2 * (c.BIAS + gamma * d)),
                            )

    def test_correlated_gaussian_direction(self):
        # The negative signs of the controls matter at both stages.
        u = np.array([1.0, 1.0, -1.0, -1.0])
        v = np.outer(u, u)
        w = np.array([0.25, 0.75, -0.2, -0.8])
        self.assertAlmostEqual(w @ v @ w, 4)
        self.assertAlmostEqual(u @ np.linalg.pinv(v) @ u, 1)
        self.assertAlmostEqual(w @ np.ones((4, 4)) @ w, 0)
        z = norm.ppf(0.995) + norm.ppf(0.9)
        self.assertAlmostEqual(norm.sf(norm.ppf(0.995) - z), 0.9)
        self.assertLess(norm.sf(norm.ppf(0.995) - z / 1.001), 0.9)


@unittest.skipUnless(
    all(os.getenv(s) for s in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")),
    "pinned inputs required",
)
class DesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b, pp, src = [
            Path(os.environ[k]) for k in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")
        ]
        cls.panel = c.catalogue(b, 2662)
        cls.fields = c.read_fields(pp)
        cls.coefs = qr_coefficients(b, pp, src, cls.panel)
        cls.rows, cls.den = sw.design(cls.panel)

    def test_all_515_observations_and_moments(self):
        self.assertEqual(len({r[1] for r in self.rows}), 515)
        signed = [0] * 4
        totals = [0] * 11
        for label, i, j, s, p, k, z, w, n in self.rows:
            self.assertEqual(label, f"r{i}")
            self.assertEqual(self.panel.rows[i], (sw.GROUPS[j - 1], p, k, z))
            self.assertEqual(n, self.den)
            self.assertEqual(s, 1 if j <= 9 else -1)
            totals[j - 1] += w
            for m, feature in enumerate((1, p, k, z)):
                signed[m] += s * w * feature
            self.assertLessEqual(w * 30, n)
            self.assertGreaterEqual(2000 * sw.COUNTS[j - 1] * w, n * sw.PERCENT[j - 1])
        self.assertEqual(signed, [0] * 4)
        self.assertEqual([100 * w for w in totals], [self.den * j for j in sw.PERCENT])
        self.assertEqual(
            c.packed(a.STARS, self.rows), (c.HERE / "sharp_weights.csv").read_text()
        )

    def test_capped_minimum_variance_and_bad_active_set(self):
        _, matrix, target, low = sw.system(self.panel)
        left, right = sw.proposal(matrix, target, low)
        values, price = sw.recover(matrix, target, low, left, right)
        self.assertEqual((left.sum(), right.sum()), (408, 34))
        for wi, lower, p in zip(values, low, matrix.T @ price, strict=True):
            for x in (lower, sw.CAP):
                self.assertGreaterEqual((wi - p) * (x - wi), 0)
        self.assertRaises(ValueError, sw.recover, matrix, target, low, left, left)
        self.assertRaises(
            ValueError, sw.recover, matrix, target, low, np.zeros_like(left), right
        )

    def test_all_layers_by_independent_field_extrema(self):
        # Enumerate the largest lower endpoint of the active set. Given that
        # endpoint, include every optional host with a negative coefficient.
        hosts = set(self.panel.names[:-2])
        shares = dict(zip(sw.GROUPS, [F(j, 100) for j in sw.PERCENT], strict=True))
        worst = 0
        for tags, (_, _, lo, hi, _) in zip(a.MAPPING, CHECKS, strict=True):
            for tag in tags:
                price = {k: hi * shares.get(k, 0) - self.coefs[tag][k] for k in hosts}
                count = 0
                for data in self.fields.values():
                    lower = {k: v[1] - c.WIDTH * (v[1] - v[0]) for k, v in data.items()}
                    upper = {k: v[1] + c.WIDTH * (v[2] - v[1]) for k, v in data.items()}
                    anchor = min(upper[h] for h in c.ANCHORS)
                    for h in hosts:
                        m = lower[h]
                        if m >= anchor:
                            continue
                        required = {h} | {j for j in hosts if upper[j] <= m}
                        eligible = {j for j in hosts if lower[j] <= m}
                        worst_case = required | {j for j in eligible if price[j] < 0}
                        excess = sum(price[j] for j in worst_case)
                        self.assertGreater(excess, c.ERROR)
                        if excess < hi - lo:
                            worst += 1
                            self.assertEqual(len(worst_case), 32)
                            self.assertTrue(set(sw.GROUPS[:9]) <= worst_case)
                        count += 1
                self.assertEqual(count, 386)
        self.assertGreaterEqual(worst, 2)

    def test_rounded_layer_records_and_replay(self):
        rows = a.strength(self.panel, self.fields, self.coefs)
        self.assertEqual(len({r[0] for r in rows}), 704)
        for _, which, *rest in rows:
            bits, share, bound = rest[:9], rest[9], F(rest[10])
            self.assertTrue(all(b in (0, 1) for b in bits))
            self.assertEqual(
                sum(f * n for f, n in zip(bits, sw.PERCENT[:9], strict=True)), share
            )
            lo, hi = CHECKS[which][2:4]
            if share < 100:
                self.assertLess(bound, lo * (F(share, 100) - F(".009")))
            else:
                self.assertLess(lo, bound)
                self.assertLess(bound, hi)
        with tempfile.TemporaryDirectory() as d:
            work = Path(d)
            a.stage(work, self.rows, rows, False)
            a.stage(work, self.rows, rows, True)
            rows[0][-2] += 1
            self.assertRaises(ValueError, a.stage, work, self.rows, rows, True)


if __name__ == "__main__":
    unittest.main()
