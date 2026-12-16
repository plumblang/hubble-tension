"""Counterexamples and independent reductions for the eleven-host development panel."""

import copy
from dataclasses import replace
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.stats import norm

import panel_check as check
import panel_forecasts as forecasts
import panel_information as info
import panel_rows as rows
import panel_selection as sel


class Selection(unittest.TestCase):
    def setUp(self):
        self.g = np.r_[0, np.arange(11)]
        self.h = np.r_[1.0, 3.0, np.zeros(10)]
        self.keep = np.r_[False, np.ones(11, dtype=bool)]

    def test_vector_of_counts_is_weaker_than_identity(self):
        by_count, by_identity = sel.intervals(self.h, self.g, self.keep)
        self.assertEqual(by_count, (1, 3))
        self.assertEqual(by_identity, (3, 1))
        self.assertEqual(sel.intervals(self.h, self.g, self.h <= 1), ((1, 3),) * 2)
        self.assertEqual(sel.intervals(self.h, self.g, self.h <= 3), ((3, np.inf),) * 2)

    def test_cut_cannot_split_a_tie_or_hide_an_empty_host(self):
        self.h[0] = self.h[1]
        self.assertEqual(sel.intervals(self.h, self.g, self.keep), ((3, 3),) * 2)
        with self.assertRaisesRegex(ValueError, "empty"):
            sel.weights(self.g, self.h < 3)

    def test_pinned_inputs_and_locked_templates(self):
        lock = check.PANEL / "reviewed.lock"
        self.assertEqual(check.old.digest(lock), check.LOCK)

        class Empty:
            def raw(self):
                return ()

        data = dict(check.sources(Empty()))
        manifest = check.old.read(lock)["modules"]
        self.assertEqual(set(data), {m["path"] for m in manifest.values()})
        from hashlib import sha256

        for m in manifest.values():
            self.assertEqual(sha256(data[m["path"]]).hexdigest(), m["sha256"])

    def test_unsupported_bias_or_missing_coordinate(self):
        m = {"dof": "504", "spd.m": "1", **{"qhat." + h: "0" for h in rows.HOSTS}}
        self.assertEqual(info.coefficients(m, 504), [(0, 0)] * 11)
        m["qhat.N0691"] = {"lo": "-0.00301", "hi": "-0.002"}
        with self.assertRaisesRegex(ValueError, "allowance"):
            info.coefficients(m, 504)
        del m["qhat.N0691"]
        with self.assertRaisesRegex(ValueError, "host axes"):
            info.coefficients(m, 504)


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "set the pinned input paths"
)
class ReleasedPanel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r22 = Path(os.environ["R22_INPUTS"])
        cls.pp = Path(os.environ["PP_INPUTS"])
        cls.data = rows.build(cls.r22, cls.pp)

    def test_shares_and_selected_rows_cannot_be_relabelled(self):
        data = self.data
        with TemporaryDirectory() as directory:
            work = Path(directory) / "source"
            check.stage(work, data, False)
            check.stage(work, data, True)
            with self.assertRaisesRegex(ValueError, "changed bytes"):
                check.stage(work, replace(data, labels=data.labels[::-1]), True)
            csv = work / "data/stars.csv"
            csv.write_bytes(csv.read_bytes().replace(b"32316272144", b"32316272145", 1))
            with self.assertRaisesRegex(ValueError, "changed bytes"):
                check.stage(work, data, True)

    def test_masks_match_a_direct_search_over_attainable_cuts(self):
        d = self.data
        by_id, by_count = set(), set()
        for limit in set(d.hband):
            mask = d.hband <= limit
            by_id.add(mask.tobytes())
            by_count.add(tuple(np.bincount(d.group[mask], minlength=11)))
        for lo, hi, n, added, gap, *_, counts, ids in sel.scan(d):
            # At the inclusive left endpoint, every tied row must already be in.
            mask = d.hband - d.signal <= lo
            self.assertEqual(int(mask.sum()), n + added)
            self.assertEqual(int((d.hband <= lo).sum()), n)
            self.assertEqual(ids, int(mask.tobytes() in by_id))
            self.assertEqual(
                counts, int(tuple(np.bincount(d.group[mask], minlength=11)) in by_count)
            )
            self.assertLess(lo, hi)
            self.assertTrue(np.isfinite(gap))

    def test_refit_by_full_design_residuals(self):
        data = self.data
        y, x, cov, keep = rows.inj.r22_inputs(self.r22)
        matrix = np.delete(x[keep], 42, axis=1)
        chol = cho_factor(cov[np.ix_(keep, keep)])

        def solve(v):
            return cho_solve(chol, v)

        beta = np.linalg.solve(matrix.T @ solve(matrix), matrix.T @ solve(y[keep]))
        residual = (y[keep] - matrix @ beta)[data.indices]
        trial = sel.example(data)
        gaps = []
        for i in range(len(rows.HOSTS)):
            field = data.group == i
            a = field & trial.before
            b = field & trial.after
            gap = (
                (data.signal[b] - residual[b]).mean()
                + residual[a].mean()
                - sel.FIELD[i]
            )
            gaps.append(gap)
        self.assertAlmostEqual(float(sel.SHARES @ gaps), trial.gap, places=11)
        with self.assertRaisesRegex(ValueError, "empty"):
            sel.trial(data, 24.0)

    def test_distance_and_sharp_host_allowance(self):
        d = self.data
        delta = d.signal - sel.FIELD[d.group]
        chol = cho_factor(d.metric)
        x = d.assignment.astype(float)
        eta = np.linalg.solve(x.T @ cho_solve(chol, x), x.T @ cho_solve(chol, delta))
        self.assertLess(max(abs(eta)), 0.003)
        for diff, expected in [
            (delta, 0.00670915932),
            (delta - x @ eta, 0.00657821824),
        ]:
            distance = np.sqrt(diff @ cho_solve(chol, diff))
            self.assertAlmostEqual(
                norm.cdf(distance - norm.isf(0.005)), expected, places=10
            )
        for mask in (np.ones(515, bool), sel.example(d).after):
            offsets = np.array([delta[(d.group == i) & mask].mean() for i in range(11)])
            centre = (offsets.max() + offsets.min()) / 2
            radius = np.ptp(offsets) / 4
            self.assertAlmostEqual(radius, 0.00059809188, places=11)
            for b in (radius - 1e-8, radius + 1e-8):
                self.assertEqual(
                    max(offsets - 2 * b) <= min(offsets + 2 * b), b > radius
                )
            adjustment = (offsets - centre) / 2
            np.testing.assert_allclose(
                offsets - adjustment, centre + adjustment, atol=1e-17, rtol=0
            )

    @unittest.skipUnless(os.getenv("PLUMB_BIN"), "set PLUMB_BIN for actual forecasts")
    def test_reject_changed_evidence_statistic_and_overlap(self):
        with TemporaryDirectory() as directory:
            run = check.Run(
                Path(os.environ["PLUMB_BIN"]).resolve(),
                Path(os.environ.get("PLUMB_SOURCE", check.HERE.parents[2] / "plumb"))
                / "std",
                Path(directory),
                False,
            )
            check.stage(run.source, self.data, False)
            run.missing()
            doc = run.forecast("calibration")
            run.replay = True
            self.assertEqual(doc, run.forecast("calibration"))
            archived = run.work / "calibration/sources/study.plumb.txt"
            archived.write_bytes(
                archived.read_bytes().replace(b"bias 0.003", b"bias 0.002")
            )
            with self.assertRaisesRegex(ValueError, "changed bytes"):
                run.forecast("calibration")
            plan = doc["design"]["forecast"]
            forecasts.verify_rows(plan, self.data)
            forged = copy.deepcopy(plan)
            x, y = forged["rows"][:2]
            x["weight"], y["weight"] = y["weight"], x["weight"]
            with self.assertRaisesRegex(ValueError, "weights"):
                forecasts.verify_rows(forged, self.data)
            forged["rows"].pop()
            with self.assertRaisesRegex(ValueError, "missing row"):
                forecasts.verify_rows(forged, self.data)
            forecasts.verify_overlap(doc)
            forged = copy.deepcopy(doc)
            adjustment = forged["power"]["comparison"]["adjustments"]["physical"][
                "row:N0691"
            ]
            adjustment["per_unit_gap"] = "-1/2"
            with self.assertRaisesRegex(ValueError, "range"):
                forecasts.verify_overlap(forged)
            witness = doc["coverage"]["theories"]["physical"]
            original = copy.deepcopy(witness)
            del original["findings"][forecasts.WITNESS]
            original["audit_summary"]["tested_domain"].update(
                fixed=check.old.FIXED, theory="stellar"
            )
            forecasts.verify_audit("physical", witness, original)
            witness["findings"][forecasts.JOINT]["observed"][0]["symbol"] = "changed"
            with self.assertRaisesRegex(ValueError, "observed"):
                forecasts.verify_audit("physical", witness, original)
            witness["audit_summary"]["tested_domain"]["singletons"]["delay"] = "0.3 Gyr"
            with self.assertRaisesRegex(ValueError, "background"):
                forecasts.verify_audit("physical", witness, original)


if __name__ == "__main__":
    unittest.main()
