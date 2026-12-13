"""Direct checks of the abundance perturbation and its sharp height."""

from fractions import Fraction as F
import itertools
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import abundance_errors as a
import coincidence as c
from test_coincidence import qr_coefficients


class FormulaTests(unittest.TestCase):
    def test_derivation_and_slope(self):
        for _, value, low, high, k in a.CHECKS:
            for coef in (low, high):
                expressed = c.LOW * value / coef
                h = a.need(coef, value)
                self.assertEqual(4 * h + 4 * c.BIAS, expressed)
                self.assertLess(h, k * a.STEP / 2)
        self.assertEqual(0, a.need(F(5), F("0.001")))
        self.assertGreater(2 * a.need(a.CHECKS[1][3], F("0.0146")), a.STEP / 31)


@unittest.skipUnless(
    all(os.getenv(s) for s in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")),
    "pinned inputs required",
)
class CoordinateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b, pp, src = [
            Path(os.environ[k]) for k in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")
        ]
        cls.r22 = b
        cls.designs = {n: c.catalogue(b, n) for n in c.BOTH}
        cls.full = cls.designs[2662]
        cls.coeffs = qr_coefficients(b, pp, src, cls.full)
        cls.fields = c.read_fields(pp)
        cls.on, cls.bounds = a.envelope(cls.full, cls.fields, cls.coeffs)
        cls.rows, check = a.design(cls.designs, cls.fields, cls.coeffs)
        if check != cls.bounds:
            raise ValueError("inconsistent design")

    def test_field_maximum_and_target_dominance(self):
        for width in (F(1), c.WIDTH):
            for name, data in self.fields.items():
                lo = {h: v[1] - width * (v[1] - v[0]) for h, v in data.items()}
                hi = {h: v[1] + width * (v[2] - v[1]) for h, v in data.items()}
                screened = min(hi[h] for h in c.ANCHORS)
                eligible = {h for h in self.full.names[:-2] if lo[h] < screened}
                self.assertTrue(
                    all(
                        h in c.PANEL or lo[h] >= min(hi[k] for k in c.PANEL)
                        for h in eligible
                    )
                )
                self.assertFalse(eligible & a.CONTROL)
                for key, coef in self.coeffs.items():
                    upper = sum(coef[h] for h in eligible)
                    old = sum(coef[h] for h in self.on)
                    if key in ("positional", "q00"):
                        self.assertLessEqual(upper, old)
                    self.assertLessEqual(upper, a.CHECKS[int(key != "positional")][3])

    def test_released_abundance_grid(self):
        lines = (self.r22 / "table2.tex").read_text().splitlines()[8:3138]
        printed = {i: F(lines[i].split("&")[9].strip()) for i in self.full.rows}
        non_lmc = [m / a.UNIT for h, _, _, m in self.full.rows.values() if h != "LMC"]
        self.assertEqual(len(non_lmc), 2593)
        values = np.asarray(non_lmc)
        offset = 8.69 - float(np.float32(8.69))
        recovered = np.float32(np.rint(values * 100000) / 100000 + offset)
        np.testing.assert_array_equal(recovered, values)
        groups = {}
        for i, (h, _, _, m) in self.full.rows.items():
            self.assertEqual(round(F(m, a.UNIT), 2), printed[i])
            groups.setdefault(printed[i], set()).add(h)
        printed_pairs = {
            pair
            for hosts in groups.values()
            for pair in itertools.combinations(sorted(hosts), 2)
        }
        self.assertEqual(len(printed_pairs), 523)
        labels = {}
        for i, (h, _, _, _) in self.full.rows.items():
            labels.setdefault(lines[i].split("&")[9].strip(), set()).add(h)
        literal = {
            p
            for hosts in labels.values()
            for p in itertools.combinations(sorted(hosts), 2)
        }
        self.assertEqual(len(literal), 521)
        self.assertEqual(
            printed_pairs - literal, {("N2608", "N7541"), ("N4424", "N5468")}
        )
        for h, span in (("N5917", "0.04912"), ("N7250", "0.07300")):
            lo, hi = self.full.extrema[h]
            self.assertEqual(round(hi - lo, 5), F(span))

    def test_common_scale_versus_anchor_offset(self):
        def links(panel, shift):
            groups = {}
            for h, _, _, m in panel.rows.values():
                groups.setdefault(F(m, a.UNIT) + shift(h), set()).add(h)
            return {
                pair
                for hosts in groups.values()
                for pair in itertools.combinations(sorted(hosts), 2)
            }

        for size, panel in self.designs.items():
            pairs = set(panel.pairs)
            self.assertEqual(
                pairs, links(panel, lambda h: F(0) if h == "LMC" else F(".05"))
            )
            for shift in (F(".000005"), F(".021"), F("-.021")):
                new = links(panel, lambda h: shift if h == "N4258" else F(0))
                self.assertEqual(new, {p for p in pairs if "N4258" not in p})
                self.assertEqual(len(new), 2 if size == 1027 else 30)

    def test_control_hull_under_outward_errors(self):
        for panel in self.designs.values():
            rows = list(panel.rows.values())
            lowest_upper = (
                max(F(r[-1], a.UNIT) for r in rows if r[0] == "N4639") - a.STEP
            )
            for host in c.PANEL:
                zs = [F(r[-1], a.UNIT) for r in rows if r[0] == host]
                self.assertGreater(max(zs) - a.STEP, a.Z0)
                self.assertLess(min(zs) + a.STEP, lowest_upper)
            ids = [r for r in rows if r[0] == "LMC"]
            self.assertEqual(len(ids), 69)
            self.assertEqual(
                3,
                np.linalg.matrix_rank(
                    [[1, p / a.UNIT, k / 100] for _, p, k, z in ids[:3]]
                ),
            )

    def test_small_host_shifts_remove_ties(self):
        panel = self.full
        offset = a.break_ties(panel)
        before = {}
        after = {}
        for h, _, _, m in panel.rows.values():
            before.setdefault(m, set()).add(h)
            after.setdefault(F(m, a.UNIT) + offset[h], set()).add(h)
        self.assertEqual(sum(len(v) > 1 for v in before.values()), 46)
        self.assertTrue(all(len(v) == 1 for v in after.values()))
        self.assertEqual(max(offset.values()), F(38, 1 << 45))
        with self.assertRaisesRegex(ValueError, "grid cell"):
            a.break_ties(panel, a.UNIT)

    def test_full_array_with_one_interpolated_function(self):
        # Directly sample one continuous triangular function, independent of host labels.
        xs = np.array([float(a.Z0 + a.STEP * (2 * r[4] + r[3])) for r in self.rows])
        recorded = np.array([r[5] / a.UNIT for r in self.rows])
        masses = np.array(
            [self.full.rows[r[1]][0] in self.on for r in self.rows], float
        )
        self.assertEqual(len(set(xs)), 41)
        np.testing.assert_array_less(np.abs(xs - recorded), float(a.STEP) + 1e-14)
        grid = np.arange(-32, 64)
        for key, corr, _, _, cap in a.CHECKS:
            step = float(c.LOW * corr / sum(self.coeffs[key][h] for h in self.on))
            y = (step / 4 - 0.003) * (2 * (grid % 2) - 1)
            t = float(a.Z0) + float(a.STEP) * grid
            curve = np.interp(xs, t, y)
            self.assertLess(np.max(np.abs(np.diff(y) / np.diff(t))), float(cap))
            other = 0.003 * (2 * masses - 1)
            np.testing.assert_allclose(
                step * masses - curve - other,
                step / 2 + curve + other,
                rtol=0,
                atol=1e-14,
            )

    def test_reject_out_of_range_abundance_and_relabelled_hosts(self):
        for column, reason in [(3, "unmatched"), (4, "too large")]:
            rows = [r.copy() for r in self.rows]
            rows[0][column] += 1
            with self.assertRaisesRegex(ValueError, reason):
                a.verify_grid(self.full, self.on, rows)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            a.stage(root, self.rows, self.bounds, False)
            a.stage(root, self.rows, self.bounds, True)
            f = root / "data/layers.csv"
            f.write_text(f.read_text().replace("q00_", "q01_", 1))
            with self.assertRaisesRegex(ValueError, "wrong abundance input"):
                a.stage(root, self.rows, self.bounds, True)


if __name__ == "__main__":
    unittest.main()
