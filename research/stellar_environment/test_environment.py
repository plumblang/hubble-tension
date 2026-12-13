"""Independent mask, precision and power checks on the two published inputs."""

from dataclasses import replace
from fractions import Fraction
import io
from pathlib import Path
import os
import unittest

import numpy as np
from scipy.special import ndtr

from projection import (
    ANCHORS,
    FIELDS,
    STARS,
    TARGET,
    contrast,
    gls,
    host_identity,
    inputs,
    masks,
    minimal_controls,
    source,
    summarize,
)
from sensitivity import SIZE, allocation, host_example
from power_bounds import SEP, normal, verify_power


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["R22_INPUTS"])
        cls.data = inputs(cls.root)
        cls.fits = summarize(cls.data, io.StringIO())

    def test_mask_intersection_without_flags(self):
        names = set(self.data[3])
        # Every proxy at every distance must force the control. Instead of
        # selecting retained rows, construct the union of possible responses.
        values = [
            line.split() for line in source(self.root / "Table_I.txt", FIELDS)[21:]
        ]
        possible = set()
        for radius in {r[-1] for r in values}:
            for j in (1, 4, 7):
                fields = {
                    r[0]: [float(v) for v in r[j : j + 3]]
                    for r in values
                    if r[-1] == radius
                }
                for h in names:
                    if all(fields[a][2] > fields[h][0] for a in ANCHORS):
                        possible.add(h)
        self.assertEqual(names - possible, {"N4424", "N4639"})
        self.assertEqual(self.data[4]["common"], names - possible)
        self.assertEqual(len(self.data[6]["common"]), 1104)

    def test_row_shift(self):
        lines = source(self.root / "table2.tex", STARS)
        lines[8], lines[9] = lines[9], lines[8]
        with self.assertRaises(ValueError):
            host_identity(lines, self.data[1])

    def test_short_period_precision(self):
        lines = source(self.root / "table2.tex", STARS)
        lines[8] = lines[8].replace("6.853", "6.851")
        with self.assertRaisesRegex(ValueError, "inconsistent period"):
            host_identity(lines, self.data[1])

    def test_incomplete_or_duplicate_proxy(self):
        lines = source(self.root / "Table_I.txt", FIELDS)
        for invalid in [
            lines[:-1],
            lines + [lines[-1]],
            lines[:21] + [lines[21].replace("MW", "X")] + lines[22:],
        ]:
            with self.assertRaises(ValueError):
                masks(invalid, self.data[3])

    def test_shared_variance(self):
        v = self.data[2]
        full = self.fits["calibrator"]
        control = self.fits["common"]
        mean, sigma = contrast(full, control, v)
        self.assertAlmostEqual(mean, 0.12728468172, 10)
        self.assertAlmostEqual(sigma, 0.12627004721, 10)
        self.assertAlmostEqual(full.weight @ v @ control.weight, full.variance, 13)
        self.assertGreater((full.variance + control.variance) ** 0.5, sigma + 0.006)
        with self.assertRaises(ValueError):
            contrast(control, full, v)
        with self.assertRaises(AssertionError):
            contrast(
                full, replace(control, variance=control.variance + full.variance), v
            )

    def test_rank_and_multiplicity(self):
        y, x, cov = self.data[:3]
        ix = np.arange(60)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            gls(y, x, cov, np.r_[ix, 0])
        with self.assertRaisesRegex(ValueError, "unidentifiable"):
            gls(y, x, cov, ix)

    def test_nonconstant_response(self):
        rng = np.random.default_rng(907)
        base = self.fits["calibrator"].weight
        for key in self.data[4]:
            control = self.fits[key]
            affected = np.isin(np.arange(len(base)), control.indices, invert=True)
            signal = affected * rng.uniform(0, 0.3, len(base))
            signal *= TARGET / (-base @ signal)
            self.assertAlmostEqual((control.weight - base) @ signal, TARGET, 13)
            self.assertAlmostEqual((control.weight - base)[:2150].sum(), 0, 13)
            # A host-dependent flux contamination can mimic the force.
            contaminant = 10 ** (signal / 2.5) - 1
            bias = -2.5 * np.log10(1 + contaminant)
            np.testing.assert_allclose(signal + bias, 0, atol=1e-14)
            self.assertAlmostEqual((base - control.weight) @ bias, TARGET, 13)

    def test_power_sandwich(self):
        _, x, cov, _, _, _, selected = self.data
        full = self.fits["calibrator"]
        distances = np.array(
            [
                TARGET / contrast(full, self.fits[k], cov)[1]
                for k in self.data[4]
                if k != "common"
            ]
        )
        cuts, guarantee = allocation(distances, SIZE)
        self.assertLessEqual(sum(ndtr(-cuts)), SIZE + 1e-14)
        np.testing.assert_allclose(ndtr(distances - cuts), guarantee)
        self.assertAlmostEqual(guarantee, 0.49564136, 7)
        relevant = minimal_controls(self.data[4])
        self.assertEqual(set(relevant), set(SEP))
        effective = [TARGET / contrast(full, self.fits[k], cov)[1] for k in relevant]
        _, guaranteed = allocation(np.array(effective), SIZE)
        self.assertAlmostEqual(guaranteed, 0.50106676, 7)
        self.assertGreater(guaranteed, guarantee)
        weight, x_star, distance, step = host_example(
            x, cov, full, selected["potential_0_4"], TARGET
        )
        self.assertAlmostEqual(weight, 0.88170611, 7)
        self.assertAlmostEqual(x_star, 0.03637047, 7)
        self.assertAlmostEqual(distance, 2.61879948, 7)
        self.assertEqual(np.count_nonzero(step), 2150 - 168)
        self.assertGreaterEqual(distance, min(distances))
        with self.assertRaises(ValueError):
            host_example(x, cov, full, selected["potential_0_4"], 1.0)
        with self.assertRaises(ValueError):
            allocation(distances, 0)

    def test_exact_power_and_wrong_variance(self):
        bounds = {k: (None, (Fraction(f.variance),) * 2) for k, f in self.fits.items()}
        size, lo, hi = verify_power(bounds, self.data[4])
        self.assertLess(size, Fraction("0.005"))
        self.assertLess(hi - lo, Fraction("0.01"))
        bounds["potential_0_4"] = None, (Fraction("0.2"),) * 2
        with self.assertRaises(ValueError):
            verify_power(bounds, self.data[4])
        self.assertEqual(normal(Fraction(0)), (Fraction(1, 2),) * 2)
        with self.assertRaises(ValueError):
            normal(Fraction(7))

    def test_least_separated_signal(self):
        _, x, cov = self.data[:3]
        full = self.fits["calibrator"]
        ctrl = self.fits["potential_0_4"]
        _, sigma = contrast(full, ctrl, cov)
        shift = TARGET * (cov @ ctrl.weight - x @ ctrl.dual) / sigma**2
        np.testing.assert_allclose(shift[ctrl.indices], 0, atol=1e-11)
        self.assertAlmostEqual(-full.weight @ shift, TARGET, 12)
        self.assertEqual(np.count_nonzero(shift > 0.156), 1982)
        self.assertLess(max(shift), 0.18618)
        test = gls(shift, x, cov, full.indices)
        self.assertAlmostEqual(test.chi2, (TARGET / sigma) ** 2, 10)


if __name__ == "__main__":
    unittest.main()
