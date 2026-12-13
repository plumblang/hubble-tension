"""Independent finite-cover checks and a primal optimization over all strengths."""

from dataclasses import replace
from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.optimize import linprog

import coincidence as c
import host_offsets as h
from test_coincidence import qr_coefficients


class CoverTests(unittest.TestCase):
    def test_outside_and_at_an_endpoint(self):
        scale = h.UNIT
        self.assertEqual(h.gap([0]), (F(".06"), F(".03")))
        self.assertEqual(h.gap([scale // 4], F(1, 4)), (1, F(1, 2)))
        self.assertEqual(h.gap([-scale // 4, scale // 4], F(1, 4)), (F(1, 4), 0))
        self.assertRaises(ValueError, h.gap, [])
        self.assertRaises(ValueError, h.gap, [0], F(-1))

    def test_mean_gap_at_arbitrary_offsets(self):
        rng = np.random.default_rng(4334)
        for _ in range(120):
            v = sorted(set(int(x) for x in rng.integers(-1000, 1001, size=18)))
            d, end = h.gap(v, F(900, h.UNIT))
            for t in (F(-900), F(900), F(int(rng.integers(-9000, 9001)), 10)):
                if t < v[0] or t > v[-1]:
                    distance = min(abs(x - t) for x in v)
                    self.assertLessEqual(distance, end * h.UNIT)
                    self.assertLessEqual(2 * distance, d * h.UNIT)
                else:
                    i = max(x for x in v if x <= t)
                    j = min(x for x in v if x >= t)
                    frac = (t - i) / (j - i) if i < j else F(0)
                    self.assertEqual((1 - frac) * (t - i) + frac * (t - j), 0)
                    self.assertLessEqual(
                        (1 - frac) * abs(t - i) + frac * abs(t - j), d * h.UNIT
                    )

    def test_each_local_line_is_an_upper_bound(self):
        # For a single pair there is no mixing. The two absolute slopes
        # and a one-sided abundance mismatch must be covered together.
        x = (h.UNIT // 2, 115, h.UNIT // 8)
        y = (h.UNIT // 4, 101, h.UNIT // 4)
        (curve,) = h.local_curves([x], [y])
        distance = F(1, 8) + h.RADIUS
        self.assertEqual(curve[0], 2 * distance)
        self.assertEqual(curve[1], 2 + h.P / 4 + h.J * F(14, 100) + h.Q * distance)

    def test_derivation_requires_positive_influences_and_coverage(self):
        self.assertRaises(ValueError, h.envelope, [])
        self.assertRaises(ValueError, h.coefficients, {"h": [(1, 1)]}, {"h": F(-1)})
        self.assertRaises(
            ValueError, h.summary, {"h": [(F(1, 10), 3)]}, {"h": F(1)}, F(0)
        )


def primal(names, raw, data, width, weights, target):
    # Reconstruct the unaggregated inequalities directly, with one column
    # per host and a free nonnegative discrepancy in the last column.
    cols = np.eye(len(names) + 1)
    col = dict(zip(names, cols[:-1], strict=True))
    rho = cols[-1]
    low = {name: p[1] + width * (p[0] - p[1]) for name, p in data.items()}
    high = {name: p[1] + width * (p[2] - p[1]) for name, p in data.items()}
    constraints = []
    for name in names:
        if name in c.EXTRA or low[name] >= min(high[a] for a in c.ANCHORS):
            constraints.append((col[name], 0.0))
        for other in names:
            if other != name and low[name] >= high[other]:
                constraints.append((col[name] - col[other], 0.0))
        for d, m in raw.get(name, []):
            constraints.append(
                (4.11 * col[name] - float(m) * rho, 0.012 + float(d) / 15)
            )
    gain = np.array([float(weights.get(name, 0)) for name in names] + [0])
    A, b = zip(*constraints, strict=True)
    opt = {"primal_feasibility_tolerance": 1e-10, "dual_feasibility_tolerance": 1e-10}
    res = linprog(
        rho, A_ub=A, b_ub=b, A_eq=[gain], b_eq=[float(target) - 2e-12], options=opt
    )
    if not res.success:
        raise ValueError(res.message)
    return res.fun


@unittest.skipUnless(
    all(os.getenv(s) for s in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")),
    "pinned inputs required",
)
class FieldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b, pp, src = [
            Path(os.environ[k]) for k in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")
        ]
        cls.panels = {n: c.catalogue(b, n) for n in c.BOTH}
        cls.full = cls.panels[2662]
        cls.coefs = qr_coefficients(b, pp, src, cls.full)
        cls.fields = c.read_fields(pp)
        cls.raw = h.covers(cls.full)

    def test_all_420_independent_discrepancy_programs(self):
        count = 0
        for n, panel in self.panels.items():
            raw = {k: v for k, v in self.raw.items() if k in panel.extrema}
            for width in (F(1), c.WIDTH):
                for name, data in self.fields.items():
                    curves = h.ordered(panel, raw, data, width)
                    for _, tags, target in h.POINTS:
                        for tag in tags:
                            weights = self.coefs[tag]
                            exact = h.summary(curves, weights, target)[-1]
                            lp = primal(panel.names, raw, data, width, weights, target)
                            self.assertAlmostEqual(
                                lp, float(exact), delta=1e-9, msg=(n, name, tag)
                            )
                            count += 1
        self.assertEqual(count, 420)

    def test_summary_from_an_independent_fit(self):
        anchors, rows, results = h.design(self.panels, self.fields, self.coefs)
        self.assertEqual(len(anchors), 8)
        self.assertEqual(len(rows), 420)
        self.assertEqual(results, (c.HERE / "host_offsets.csv").read_text())
        with tempfile.TemporaryDirectory() as d:
            h.stage(Path(d), anchors, rows, False)
            h.stage(Path(d), anchors, rows, True)
            rows[0][-1] = "0"
            self.assertRaises(ValueError, h.stage, Path(d), anchors, rows, True)

    def test_lost_anchor_or_spread_in_the_lmc(self):
        for i in [3095, 3062, 2444]:
            rows = dict(self.full.rows)
            name, p, k, z = rows[i]
            rows[i] = (name, p, k, rows[2523][3] if i == 2444 else z + 1)
            self.assertRaises(ValueError, h.covers, replace(self.full, rows=rows))

    def test_attainable_constant_upper_witness(self):
        for _, target, lo, hi, _ in h.CHECKS:
            for mass in (lo, hi):
                a = c.LOW * target / mass
                gap = a / 2 - 2 * c.BIAS
                self.assertGreater(gap, 0)
                for flag in (1, 0):
                    sign = 2 * flag - 1
                    force = a * flag - sign * c.BIAS
                    rival = a / 2 + sign * c.BIAS
                    self.assertEqual(force - rival, sign * gap)


if __name__ == "__main__":
    unittest.main()
