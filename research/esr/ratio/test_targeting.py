"""Regression tests for the late clock and number-count transfer checks."""

import io
import math
import unittest
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from equal_boxes import START, reference
from relic import BETA, ERROR, A, K, Z, inverse
from spectra import PAIRS, compare, micro, partition, windows
from spectra_inputs import FIELDS, SIZE, read, subset
from test_study import CACHE, item, table


class Population(unittest.TestCase):
    def test_expanding_only(self):
        for beta, loss in ((BETA, 1.0), (-0.42, 3.84)):
            lo, hi = inverse(beta, ERROR, loss)
            np.testing.assert_allclose(
                -A * K / ((1 + Z) * np.array([lo, hi])),
                beta + np.array([-1.0, 1.0]) * ERROR * np.sqrt(loss),
            )
        self.assertTrue(math.isinf(inverse(BETA, ERROR, 3.84)[1]))
        self.assertTrue(math.isinf(inverse(0.05, ERROR, 1.0)[1]))
        with self.assertRaises(ValueError):
            inverse(0.4, ERROR, 1.0)
        self.assertTrue(
            math.isinf(
                float(
                    item(
                        "relic_interval",
                        method="eq6",
                        scale="central",
                        budget="3.841458821",
                    )["H_hi"]
                )
            )
        )

    def test_medians(self):
        self.assertEqual(len(table("relic_bins")), 23)
        for tag in ("span", "band", "trim"):
            self.assertLess(
                abs(float(item("relic_fit", method=tag)["slope"]) - BETA), 0.009
            )
        self.assertLess(float(item("relic_fit", method="equal")["slope"]), -0.43)
        for q in table("relic"):
            self.assertLessEqual(float(q["cost_profile"]), float(q["cost"]))
            self.assertLess(float(q["cost"]), 0.107)
            self.assertAlmostEqual(
                float(q["beta"]) * float(q["H"]), -A * K / (1 + Z), places=6
            )

    def test_volume(self):
        # In a coasting background or a dust-only flat solution I is elementary.
        for w in (None, 1.0):
            if w is None:
                f = np.log1p
                inv = np.expm1
            else:

                def f(t):
                    return 2 - 2 / np.sqrt(1 + t)

                def inv(t):
                    return (1 - t / 2) ** (-2) - 1

            z2 = inv(np.cbrt(2 * f(START + 0.1) ** 3 - f(START) ** 3))
            np.testing.assert_allclose(
                (z2 - START - 0.1) * 10, reference(w), atol=1e-11, rtol=0
            )
        for r in table("equal_reference")[:3]:
            self.assertLess(abs(float(r["diagonal"]) - float(r["printed"])), 0.001)
            self.assertLess(float(r["max_curve_difference"]), 0.0006)
        self.assertAlmostEqual(
            float(item("equal_reference", law="profile")["omega"]), 0.21835, places=5
        )

    def test_windows(self):
        v = micro(np.array([0.655999, 0.656, 0.755999, 0.756, 1.44, 1.54, np.nan]))
        l, h = windows(v, PAIRS["bao"], 50000)
        np.testing.assert_array_equal(l, [0, 1, 1, 0, 0, 0, 0])
        np.testing.assert_array_equal(h, [0, 0, 0, 0, 1, 0, 0])
        for row in table("spectra_models"):
            if row["pair"] == "bao" and row["width"] == "0.1":
                self.assertTrue(0.833 < float(row["required_n_bao"]) < 0.835)
                self.assertTrue(0.75 < float(row["required_n_model"]) < 0.925)
                self.assertLess(abs(float(row["apparent"]) - 0.55866756), 0.0005)

    def test_coverage(self):
        def keys(name):
            return {(r["law"], r["sample"], r["model"]) for r in table(name)}

        source = keys("local_summary")
        self.assertEqual(len(source), 498)
        for name, n in (
            ("relic", 1),
            ("equal_profiles", 1),
            ("equal_examples", 18),
            ("equal_widths", 9),
            ("spectra_models", 10),
        ):
            self.assertEqual(keys(name), source)
            self.assertEqual(len(table(name)), 498 * n)
        for q in table("equal_profiles"):
            self.assertLess(float(q["max_volume_error"]), 1.0e-6)
            self.assertLessEqual(float(q["adjusted"]), float(q["diagonal"]))
            self.assertLess(float(q["max_sigma_vs_lcdm"]), 0.307)

    def test_overlap(self):
        rows = table("spectra_matches")
        ok = [(r["plate"], r["mjd"], r["fiber"]) for r in rows if r["excluded"] == "1"]
        self.assertEqual(len(ok), 2042)
        self.assertEqual(len(set(ok)), len(ok))
        self.assertTrue(all(r["ra_offset"] == "0" for r in rows))
        counts = {"redshift": "primary", "pair": "bao", "width": "0.1"}
        for n in ("N_low", "N_high"):
            total = int(item("spectra_counts", mask="all", **counts)[n])
            self.assertEqual(
                sum(
                    int(item("spectra_counts", mask=k, **counts)[n])
                    for k in ("core", "other", "missing")
                ),
                total,
            )

    def test_conditional(self):
        v = np.array([[1, 2, 3, 4], [1, 0, 0, 1], [1, 2, 0, 0], [0, 0, 0, 0]])
        self.assertAlmostEqual(compare(v)[8], 1.5)
        self.assertAlmostEqual(compare(v, False)[8], 0.6 / 0.9)
        self.assertEqual(compare(v, False)[1], 2)
        plates = np.array(
            [
                [int(r[k]) for k in ("core_l", "core_h", "other_l", "other_h")]
                for r in table("spectra_plates")
            ]
        )
        result = compare(plates, False)
        self.assertEqual(result[1], 819)
        self.assertLess(result[12], 3.23)
        self.assertGreater(result[11], 3.17)
        self.assertAlmostEqual(result[8], 3.19203, places=5)
        r = item("spectra_labels", unit="plate")
        self.assertLess(float(r["bound_independent"]), 0.00142)
        self.assertGreater(float(r["bound_unknown"]), 0.5)

    def test_strict(self):
        with self.assertRaises(ValueError):
            subset(
                [b"# CDS\n", ("\t".join(FIELDS) + "\n").encode(), b"x\n"], io.BytesIO()
            )
        with self.assertRaises(ValueError):
            partition(np.array([1]), *[np.array([True])] * 4)

    @unittest.skipUnless(CACHE, "requires cached spectra")
    def test_primary_counts(self):
        d = read(SimpleNamespace(cache=Path(CACHE), offline=True))
        self.assertEqual(len(d["z"]), SIZE)
        self.assertEqual(np.isnan(d["z"]).sum(), 4)
        z = d["z"]
        self.assertEqual(
            (np.sum((z >= 0.656) & (z < 0.756)), np.sum((z >= 1.44) & (z < 1.54))),
            (22597, 36709),
        )
        self.assertEqual(np.sum(d["eBOSST1"] < 0), 73325)
