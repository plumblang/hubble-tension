"""Prevent double credit and errors when extending the chronometer catalogue."""

import json
from pathlib import Path
import unittest

import numpy as np

from clock_review import ARCHIVE, PARENTS, all_points, numbers, templates
from observations import HERE, unique
from test_search import CACHE, OUT, rows


class Review(unittest.TestCase):
    def test_trace(self):
        t, a = numbers()
        self.assertEqual(len(PARENTS), len(t))
        np.testing.assert_allclose(t[23], [0.75, 98.8, 33.6])
        np.testing.assert_allclose(t[25], [0.80, 113.1, 25.22])
        self.assertEqual(PARENTS[23], "lega_training")
        self.assertEqual(PARENTS[25], "lega_parent")
        self.assertEqual(PARENTS[31], "vandels_parent")
        self.assertEqual(PARENTS.count("desi_archive"), 4)
        self.assertAlmostEqual(a[3, 1] - a[3, 4], 122.0 - 20.2)
        self.assertAlmostEqual(a[3, 1] + a[3, 5], 122.0 + 20.2)
        for m in ARCHIVE:
            for k, v in templates(t).items():
                self.assertEqual((HERE / "review" / m / k).read_text(), v)

    @unittest.skipUnless(CACHE, "set EXPANSION_CACHE to compare with ESR")
    def test_correspondence(self):
        t, _ = numbers()
        subset = np.array(
            [
                p not in ("desi_archive", "lega_parent", "vandels_parent")
                for p in PARENTS
            ]
        )
        esr = np.loadtxt(Path(CACHE) / "CC_Hubble.dat")
        self.assertEqual(int(subset.sum()), 32)
        table = t[subset]
        np.testing.assert_array_equal(esr[:, 1:], table[:, 1:])
        diff = esr[:, 0] != table[:, 0]
        np.testing.assert_allclose(
            table[diff, 0], [0.4247, 0.4497, 0.5929, 0.6797, 0.7812, 0.8754]
        )

    def test_duplicates(self):
        reasons = rows("cc_dependence")
        self.assertEqual(len(reasons), 2)
        for row in reasons:
            self.assertEqual(row["reason"], "unknown_dataset_dependence")
            self.assertIn("lega_parent", row["detail"])
        self.assertIn("lega_training", reasons[1]["detail"])
        with (HERE / "review/lcdm/receipts/rowwise/receipt.json").open() as f:
            b = json.load(f, object_pairs_hook=unique)["body"]
        self.assertEqual(b["audit_summary"]["status"], "incomplete")
        self.assertTrue(
            b["findings"]["review_rates::global_joint"]["measures"]["joint.excluded"]
        )

    def test_coverage(self):
        t, a = numbers()
        all_rows = rows("cc_review")
        self.assertEqual(len(all_rows), 2128)
        self.assertEqual(
            sum(r["study_status"] == "contradicted" for r in all_rows), 888
        )
        self.assertEqual(sum(r["study_status"] == "incomplete" for r in all_rows), 1240)
        self.assertEqual(
            [
                sum(int(r[k]) for r in all_rows)
                for k in ("compared", "systematics_limited", "conflict")
            ],
            [86097, 249, 5158],
        )
        passed = {
            r["model"]
            for r in rows("menu_audits") + rows("monotone_audits")
            if r["status"] == "consistent"
        }
        kept = [r for r in all_rows if r["model"] in passed]
        self.assertEqual(len(kept), 180)
        self.assertEqual(sum(int(r["compared"]) for r in kept), 43 * 180)
        self.assertAlmostEqual(
            max(float(r["max_widths"]) for r in kept), 2.061, places=3
        )
        for (m, theta), record in zip(all_points(OUT), all_rows, strict=True):
            self.assertEqual(m.label, record["model"])
            self.assertEqual(
                sum(
                    int(record[k])
                    for k in ("compared", "conflict", "systematics_limited")
                ),
                43,
            )
            h = theta[0] / m.evaluate(t[:, 0], theta)[0]
            ratio = abs(h - t[:, 1]) / t[:, 2]
            self.assertAlmostEqual(ratio.max(), float(record["max_widths"]), places=6)
            self.assertEqual(int(record["at_three"]), int(sum(ratio > 3)))
            self.assertEqual(int(record["outside_one"]), int(sum(ratio > 1)))
            self.assertEqual(record["worst_row"], "r%02d" % (1 + np.argmax(ratio)))
            x = theta[0] / m.evaluate([a[1, 0]], theta)[0][0] - a[1, 1]
            self.assertAlmostEqual(
                max(0, abs(x) - 13) / (29 if x < 0 else 81),
                float(record["muse_box_widths"]),
                places=7,
            )
        reduced = rows("cc_selected")
        self.assertEqual(len(reduced), 43 * len(ARCHIVE))
        self.assertEqual(set(r["model"] for r in reduced), set(ARCHIVE))
        for r in reduced:
            q = float(r["effective_min_chi2"])
            self.assertLessEqual(float(r["plumb_lo"]) - 1e-6, q)
            self.assertLessEqual(q, float(r["plumb_hi"]) + 1e-6)
            self.assertEqual(q > 9, r["outcome"] == "conflict")
        outcomes = {r["outcome"] for r in reduced if r["model"] == "constant"}
        self.assertEqual(outcomes, {"compared", "systematics_limited", "conflict"})
