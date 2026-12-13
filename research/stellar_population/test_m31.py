"""Independent checks of the conditional M31-screened design calculation."""

import csv
from fractions import Fraction as F
import io
import os
from pathlib import Path
import unittest

import m31
from geometric import ANCHORS, PANEL, WIDTH, interval, read_fields


class ArithmeticTests(unittest.TestCase):
    def test_outward_decimals(self):
        self.assertEqual(m31.fixed(F(1, 3)), "0.333333333333")
        self.assertEqual(m31.fixed(F(1, 3), True), "0.333333333334")


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
)
class ReleasedDesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r22 = Path(os.environ["R22_INPUTS"])
        cls.pp = Path(os.environ["PP_INPUTS"])
        cls.rows = m31.analyze(cls.r22, cls.pp)
        cls.table = list(csv.DictReader(io.StringIO(m31.render(cls.rows))))

    def test_replay_and_bounds(self):
        self.assertEqual(len(self.rows), 15)
        self.assertEqual(
            m31.render(self.rows), (Path(m31.__file__).parent / "m31.csv").read_text()
        )
        for width in ("printed", "wide", "centres"):
            self.assertEqual(
                {row["mapping"] for row in self.table if row["width"] == width},
                set(m31.NAMES),
            )
        for row in self.table:
            self.assertLess(F(row["w_lo"]), F(row["w_hi"]))
            self.assertLess(F(row["m_lo"]), F(row["m_hi"]))
            self.assertLess(F(row["w_hi"]) - F(row["w_lo"]), F(1, 10**10))
            self.assertLess(F(row["m_hi"]) - F(row["m_lo"]), F(1, 10**10))
        positional = next(
            r
            for r in self.table
            if r["width"] == "wide" and r["mapping"] == "positional"
        )
        mapped = next(
            r for r in self.table if r["width"] == "wide" and r["mapping"] == "q11"
        )
        self.assertLess(F(positional["w_lo"]), F("4.685408847777"))
        self.assertGreater(F(positional["w_hi"]), F("4.685408847777"))
        self.assertLess(F(mapped["m_lo"]), F("4.304042551559"))
        self.assertGreater(F(mapped["m_hi"]), F("4.304042551559"))

    def test_sharp_alias_witness_and_control_rank(self):
        for tag, correction, low, high in (
            ("positional", F("0.048"), F("0.04036352"), F("0.04036353")),
            ("q00", F("0.0146"), F("0.0025006590715"), F("0.0025006590717")),
            ("q11", F("0.0146"), F("0.00242722"), F("0.00242723")),
        ):
            row = next(r for r in self.rows if r[0] == "wide" and r[1] == tag)
            amplitude, abundance = m31.affine_alias(row, correction)
            self.assertLess(low, abundance)
            self.assertLess(abundance, high)
            self.assertEqual(amplitude, 4 * (m31.BIAS + F(1, 5) * abundance))
            self.assertTrue(set(PANEL) - set(row[-1]))
        # A lower D cannot match all means because the screened control
        # fixes the common affine slopes and the maximal target shift remains.
        mapped = next(r for r in self.rows if r[0] == "wide" and r[1] == "q11")
        amplitude, abundance = m31.affine_alias(mapped, F("0.0146"))
        self.assertGreater(amplitude - 4 * (m31.BIAS + F(1, 5) * F("0.00125")), 0)
        self.assertGreater(amplitude - 4 * F("0.00325"), 0)

    def test_attachment_per_mapping(self):
        # This is the only test that uses the observed calibrator magnitudes.
        from itertools import product
        from math import prod, factorial
        import numpy as np
        from assignment import partitions, extrema
        from attachment import FIXED, VARIANCE, MAGNITUDE, POINTS
        from calibrators import fit, inputs, order
        from targets import weights

        y, v, names, idx, _, _, selected = inputs(self.pp, True)
        full = fit(y, v, selected["full"])
        released = order.load(self.pp)
        groups, mixed = partitions(released, idx, names)
        self.assertEqual(mixed, [[10, 11], [53, 54]])
        self.assertEqual(4 * prod(factorial(len(g)) for g in groups), 507227047723008)
        design = m31.pp_weights(self.pp, sorted(set(names)))
        values = [
            F(released.rows[i]["m_b_corr"]) - F(released.rows[i]["CEPH_DIST"])
            for i in idx
        ]
        fixed = F(FIXED["M_B"].split()[0])
        correction = F(POINTS["continuous"])
        self.assertEqual((fixed, correction), (F("-19.38513"), F(".0146")))
        bounds = {
            "q00": ("-19.281295180038", "8.99559", ".01424812"),
            "q01": ("-19.281115661365", "9.03182", ".01442764"),
            "q10": ("-19.277020812086", "9.87801", ".01852249"),
            "q11": ("-19.276841293414", "9.91597", ".01870201"),
        }
        for bits in product((0, 1), repeat=2):
            key = "q" + "".join(map(str, bits))
            assigned = np.arange(len(idx))
            for bit, g in zip(bits, mixed, strict=True):
                if bit:
                    assigned[g] = g[::-1]
            mean, _, _ = extrema(full.weight, values, groups, assigned)
            _, dual, perm = extrema([-w for w in full.weight], values, groups, assigned)
            self.assertEqual(mean, -dual)
            self.assertEqual(weights(names[perm], full.weight), design[key])
            expected, score, lower = map(F, bounds[key])
            self.assertLess(abs(mean - expected), F("0.000000000001"))
            row = next(r for r in self.rows if r[0] == "wide" and r[1] == key)
            # Use both the rational estimate and stage precision of the native audit.
            for mu in (mean, F(f"{float(mean):.10f}")):
                for variance in (full.variance, F(VARIANCE)):
                    distance = mu - fixed - correction
                    self.assertGreater(distance, 0)
                    chi = distance**2 / variance
                    self.assertLess(abs(chi - score), F(".000009"))
                    self.assertEqual(chi <= 9, key == "q00")
                    delta = mu - F(MAGNITUDE) - lower
                    self.assertGreater(delta, 0)
                    self.assertGreater(delta**2, 9 * variance)
            self.assertGreater(m31.LOW * lower / row[3], F(".0129879"))
            self.assertGreater(
                m31.LOW * lower / row[8], 4 * (m31.BIAS + F(".2") * F(".0020788"))
            )
            if key == "q00":
                self.assertGreater(m31.LOW * correction / row[3], F(".0133087475337"))
                self.assertGreater(
                    m31.LOW * correction / row[8],
                    4 * (m31.BIAS + F(".2") * F(".0025006590715")),
                )
                self.assertLess(
                    m31.LOW * correction / row[7],
                    4 * (m31.BIAS + F(".2") * F(".0025006590717")),
                )
                self.assertGreater(
                    m31.LOW * correction / row[8], 4 * F(".0035001318143")
                )
                self.assertLess(m31.LOW * correction / row[7], 4 * F(".0035001318144"))

    def test_full_design_identifies_m31(self):
        result = m31.row_diagnostics(self.r22)
        self.assertEqual(result["N4258_stars"], 443)
        self.assertEqual(result["N4258_below_grid"], 27)
        self.assertEqual(result["M31_stars"], 55)
        self.assertEqual(result["M31_below_grid"], 1)
        self.assertLess(result["M31_min_mass"], 5)
        self.assertLess(result["M31_constant_fit_error"], 1e-10)

    def test_old_signed_ratio_witnesses_remain_feasible(self):
        fields = read_fields(self.pp)
        rows = csv.DictReader(
            (Path(m31.__file__).parent / "ratios.csv").read_text().splitlines()
        )
        count = 0
        for row in rows:
            rule, edge = row["field_edge"].rsplit("_", 1)
            self.assertLess(
                interval(fields[rule][edge], WIDTH)[0],
                interval(fields[rule]["M31"], WIDTH)[1],
            )
            count += 1
        self.assertEqual(count, 20)

    def test_maximum_alias_layer_uses_one_strict_threshold(self):
        fields = read_fields(self.pp)
        for width, multiplier in m31.WIDTHS:
            row = next(r for r in self.rows if r[0] == width and r[1] == "q11")
            field = fields[row[-2]]
            cap = min(interval(field[h], multiplier)[1] for h in (*ANCHORS, "M31"))
            self.assertLess(
                max(interval(field[h], multiplier)[0] for h in row[-1]), cap
            )
            self.assertEqual(len(row[-1] & set(PANEL)), 8)
            self.assertNotIn("N0691", row[-1])


if __name__ == "__main__":
    unittest.main()
