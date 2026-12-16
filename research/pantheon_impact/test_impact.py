"""Small algebra, input and receipt checks. The end-to-end check is run.py --check."""

import csv
from fractions import Fraction
from pathlib import Path
import tempfile
import unittest

import numpy as np

from campaign import BLOCKS, PRIMARY, check_domain, compare, compare_evidence, describe, endpoint, verdict
from reduction import ARMS, check_assignment, joint_projection, parse_order, read_order, reassign, verify_covariance


HEADER = b"table_index,covariance_index\n"


class Assignment(unittest.TestCase):
    def test_refuse_lost_sign_or_one_axis(self):
        q = np.array([2, 0, 1, 3])
        cov = np.array([[10, 1, 2, 3], [1, 20, 4, 5], [2, 4, 30, -6], [3, 5, -6, 40]])
        cal, keep = np.arange(4) == 0, np.arange(4) == 3
        mapped = reassign(cov, q)
        check_assignment(cov, mapped, q, cal, keep)
        with self.assertRaisesRegex(ValueError, "signed"):
            check_assignment(cov, abs(mapped), q, cal, keep)
        with self.assertRaisesRegex(ValueError, "both axes"):
            check_assignment(cov, cov[q], q, cal, keep)
        with self.assertRaisesRegex(ValueError, "bijective"):
            check_assignment(cov, mapped, np.array([2, 0, 0, 3]), cal, keep)

    def test_non_involution_on_both_axes_before_selection(self):
        q = parse_order(HEADER + b"0,2\n1,0\n2,1\n3,3\n", [1, 1, 1, 2])
        cov = np.array([[10, 1, 2, 3], [1, 20, 4, 5], [2, 4, 30, 6], [3, 5, 6, 40]])
        mapped = reassign(cov, q)
        # Row 2 is later excised but supplies the covariance for table row 0.
        index = [0, 1, 3]
        np.testing.assert_array_equal(mapped[np.ix_(index, index)],
                                      [[30, 2, 6], [2, 10, 3], [6, 3, 40]])
        np.testing.assert_array_equal(reassign(mapped, np.argsort(q)), cov)
        np.testing.assert_array_equal(reassign(cov, np.arange(4)), cov)

    def test_refuse_wrong_domains_and_header(self):
        for pairs in (b"0,1\n1,1\n", b"0,0\n", b"0,2\n1,0\n", b"1,0\n0,1\n",
                      b"0,-1\n1,0\n", b"0,0,1\n1,1\n"):
            with self.subTest(pairs=pairs), self.assertRaises(ValueError):
                parse_order(HEADER + pairs, [1, 1])
        with self.assertRaisesRegex(ValueError, "zHD"):
            parse_order(HEADER + b"0,1\n1,0\n", [1, 2])
        with self.assertRaisesRegex(ValueError, "columns"):
            parse_order(b"covariance_index,table_index\n0,0\n", [1])

    def test_refuse_unpinned_map_even_if_bijective(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "q.csv"
            path.write_bytes(HEADER + b"0,0\n")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                read_order(path, [{"zHD": "0.001"}])

    def test_refuse_wrong_signed_cell_in_replay(self):
        stored = Path(__file__).parent / "results/mapped_shape_cov.csv"
        cov = np.loadtxt(stored, delimiter=",")
        self.assertEqual(cov.shape, (20, 20))
        cov[2, 1] *= -1
        cov[1, 2] *= -1
        with self.assertRaises(AssertionError):
            verify_covariance(stored, cov)

    def test_signed_cross_uses_both_marginal_estimators(self):
        cov = np.diag([4., 1., 2., 2., 4., 1.])
        cov[:2, 2:5] = [[0.10, -0.05, -0.20], [0.20, 0.10, -0.05]]
        cov[2:5, :2] = cov[:2, 2:5].T
        cal, keep = np.arange(6) < 2, np.isin(np.arange(6), [2, 3, 4])
        x = np.array([[1., 0.], [1., 0.], [0., 1.]])
        cb = np.diag([1., 4.])
        w, joint = joint_projection(cov, cal, keep, x, cb)
        np.testing.assert_allclose(w, [0.2, 0.8])
        np.testing.assert_allclose(joint, [[0.8, 0.125, -0.08], [0.125, 1., 0.], [-0.08, 0., 4.]])
        # Moving observations, masks, design and covariance together is a relabeling.
        q = np.array([4, 0, 5, 3, 1, 2])
        _, relabeled = joint_projection(reassign(cov, q), cal[q], keep[q], x[::-1], cb)
        np.testing.assert_allclose(joint, relabeled, atol=1e-14)
        with self.assertRaises(AssertionError):
            joint_projection(cov, cal, keep, x, cb * 2)
        cov[0, 2] = cov[2, 0] = 50
        with self.assertRaises(np.linalg.LinAlgError):
            joint_projection(cov, cal, keep, x, cb)


class Evidence(unittest.TestCase):
    def test_outward_rounding(self):
        for x in ("1/3", "1004517581/10000000", "-1/9", "0", "99999999/100000000"):
            self.assertLessEqual(Fraction(endpoint(x)), Fraction(x))
            self.assertGreaterEqual(Fraction(endpoint(x, upper=True)), Fraction(x))
        self.assertEqual(endpoint(None), "")

    def test_detect_block_and_policy_changes_without_headline_change(self):
        row = dict.fromkeys((*BLOCKS, "status", "secondary", "empirical", "coverage", "admission",
                             "surplus", "cores", "minimal"), "")
        decision = verdict({"disposition": {"disposition": "evaluated", "outcome": {"outcome": "conflict"}}})
        blocked = verdict({"disposition": {"disposition": "blocked", "reason": "missing_bridge"}})
        changed = compare(dict(row, ladder=blocked, admission="within_limits"),
                          dict(row, ladder=decision, admission="rejected"))
        self.assertEqual((changed["status"], changed["blocks"], changed["admission"]), (0, 1, 1))
        self.assertEqual(verdict(None), "absent")

    def test_measurement_change_is_not_a_summary_change(self):
        joint = PRIMARY + "::global_joint"
        other = PRIMARY + "::early"
        a = dict(audit_summary={}, open_goals=[], findings={joint: {"measures": {"chi2": 1}}, other: {}})
        b = dict(a, findings={joint: {"measures": {"chi2": 2}}, other: {"other": True}})
        changed = compare_evidence(a, b)
        self.assertEqual((changed["audit_summary"], changed["joint_measures"], changed["other_findings"]),
                         (0, 1, 1))

    def test_require_the_signed_cross_exactly_when_both_blocks_participate(self):
        summary = dict(tested_domain=dict(kind="fixed_point", profiled={}, unprobed=[]),
                       status="accommodation", empirical="agreement", coverage="complete",
                       study_admission=dict(status="within_limits"),
                       predictive_surplus=dict(status="accommodation"))
        findings = {f"{PRIMARY}::{b}": dict(disposition=dict(disposition="evaluated",
                                                          outcome=dict(outcome="compared"))) for b in BLOCKS}
        body = dict(audit_summary=summary, findings=findings)
        joint = findings[f"{PRIMARY}::global_joint"]
        joint["measures"] = {"joint.blocks": f"{PRIMARY}::ladder,{PRIMARY}::sn_shape"}
        with self.assertRaisesRegex(ValueError, "ledger"):
            describe(body, "pair", "fixed", "mapped")
        joint["assumptions"] = {"assumptions": {"stat.pantheon_calibrator_shape": {}}}
        self.assertEqual(describe(body, "pair", "fixed", "mapped")["includes_sn_pair"], 1)
        joint["measures"] = {"joint.blocks": f"{PRIMARY}::ladder"}
        with self.assertRaisesRegex(ValueError, "ledger"):
            describe(body, "pair", "fixed", "mapped")
        del joint["assumptions"]
        self.assertEqual(describe(body, "pair", "fixed", "mapped")["includes_sn_pair"], 0)

    def test_refuse_fallback_search_or_wrong_lock(self):
        env = dict(execution={"state": "completed"}, std_lock_sha256="std", build_id="build",
                   target="test", workspace_lock_sha256="ws", audit={"fix_sha256": "w"})
        domain = dict(kind="fixed_point", profiled={}, whole_box={}, unprobed=[], theory="theory")
        summary = dict(tested_domain=domain, experiment=dict(theory="theory", witness_sha256="w"))
        record = dict(envelope=env, body=dict(audit_summary=summary, scope_id=PRIMARY))
        check_domain(record, record, "fixed", "std")
        with self.assertRaises(ValueError):
            check_domain(record, record, "fixed", "other")
        env["audit"]["fix_sha256"] = "other"
        with self.assertRaisesRegex(ValueError, "fully fixed"):
            check_domain(record, record, "fixed", "std")
        env["audit"]["fix_sha256"] = "w"
        domain["profiled"] = {"M_B": {}}
        with self.assertRaisesRegex(ValueError, "fully fixed"):
            check_domain(record, record, "fixed", "std")

    def test_reference_has_every_paired_domain(self):
        with (Path(__file__).parent / "results/audits.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), len(ARMS) * (55 + 27))
        for mode, count in (("registered", 55), ("fixed", 27)):
            groups = [{r["experiment"] for r in rows if r["mode"] == mode and r["arm"] == arm}
                      for arm in ARMS]
            self.assertEqual(len(groups[0]), count)
            self.assertTrue(all(g == groups[0] for g in groups))
        for r in rows:
            if r["mode"] == "fixed":
                self.assertEqual((r["domain"], r["profiled"]), ("fixed_point", ""))


if __name__ == "__main__":
    unittest.main()
