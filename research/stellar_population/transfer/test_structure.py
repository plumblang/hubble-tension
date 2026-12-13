"""Release checks for host-only covariance and keyed-order sensitivity."""

import os
from pathlib import Path
import unittest

import numpy as np

import operators as op
import structure


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
)
class ReleaseStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = structure.analyze(
            Path(os.environ["R22_INPUTS"]), Path(os.environ["PP_INPUTS"])
        )

    def test_distance_error_caps(self):
        # The cap constrains the length of each added row of the operator.
        a = self.result.study
        rows = op.c.rows(op.HERE.parent / "crosswalk_hosts.csv")
        self.assertEqual(tuple(i["host"] for i in rows), a.hosts)
        sd = np.array([float(i["r22_table6_sigma_mag"]) for i in rows])
        q0 = a.base_fit
        extra = np.diag(q0 @ q0.T)
        k = a.budgets["STATONLY_full"]
        w = a.weight
        r = op.unit(a.residual)

        def minimum(cap):
            u = np.sqrt(cap - extra)
            self.assertTrue(np.all(u > 0))
            if u @ op.solve(k, u) <= 1:
                z = u
            else:
                fixed = []
                for _ in range(80):
                    part = k[np.ix_(fixed, fixed)]
                    gain = op.solve(part, k[fixed]).T
                    proj = k - gain @ k[fixed]
                    d = u[fixed]
                    scale = np.sqrt((1 - d @ op.solve(part, d)) / (w @ proj @ w))
                    z = gain @ d + scale * (proj @ w)
                    dual = w - op.solve(k, z) / scale
                    if fixed and min(dual[fixed]) < -1e-10:
                        fixed.pop(int(np.argmin(dual[fixed])))
                        continue
                    if max(z - u) > 1e-10:
                        fixed.append(int(np.argmax(z - u)))
                        continue
                    self.assertGreater(min(z + u), 0)
                    self.assertGreaterEqual(min(dual), -1e-10)
                    self.assertLess(max(abs(dual * (u - z))), 1e-11)
                    self.assertAlmostEqual(z @ op.solve(k, z), 1, places=10)
                    break
                else:
                    self.fail("no supporting plane for the capped ellipsoid")
            q = q0 - np.outer(z, r)
            self.assertLess(max(np.diag(q @ q.T) - cap), 1e-11)
            shifts, slack = a.verify_map(q)
            self.assertGreater(slack["STAT+SYS_full"], 0)
            return w @ shifts

        low = minimum((sd + 0.0005) ** 2)
        self.assertAlmostEqual(low, 0.046581259824, places=10)
        self.assertLess(a.score(low), 9)
        self.assertGreater(minimum((sd + 0.00202138) ** 2), a.limit)
        self.assertLess(minimum((sd + 0.00202139) ** 2), a.limit)
        original = np.diag(a.baseline @ a.baseline.T)
        self.assertGreater(minimum(original * 1.06585844), a.limit)
        self.assertLess(minimum(original * 1.06585845), a.limit)

    def test_exact_host_cross_blocks_and_independent_remainder(self):
        result = self.result
        study = result.study
        groups = structure.grouped_rows(study.hosts, result.attached)
        for label, indices in (
            ("positional", result.indices),
            ("candidate", result.order[result.indices]),
        ):
            stat = result.full["STATONLY"][np.ix_(indices, indices)]
            pairs = 0
            for i, rows in enumerate(groups):
                for j in range(i):
                    entries = stat[np.ix_(rows, groups[j])]
                    np.testing.assert_array_equal(
                        entries, np.full_like(entries, entries[0, 0])
                    )
                    if label == "positional":
                        self.assertEqual(
                            entries[0, 0], result.distance_covariance[i, j]
                        )
                    pairs += 1
            self.assertEqual(pairs, 666)
        residual = result.full["STATONLY"][np.ix_(result.indices, result.indices)]
        residual -= study.lift @ result.distance_covariance @ study.lift.T
        self.assertGreater(np.linalg.eigvalsh(residual)[0], 0)
        self.assertEqual(result.summary["cross_host_statonly_remainder_max_mag2"], 0)

    def test_equal_derivative_centres_and_covariance(self):
        result = self.result
        study = result.study
        model = np.linspace(-1, 1, 45)
        for q in (result.lower, result.upper):
            np.testing.assert_allclose(q @ study.x, np.eye(45)[:37], rtol=0, atol=1e-11)
            np.testing.assert_allclose(q @ study.z, study.d, rtol=0, atol=1e-11)
            np.testing.assert_allclose(
                q @ (study.z + study.x @ model),
                study.d + model[:37],
                rtol=0,
                atol=1e-11,
            )
            np.testing.assert_allclose(
                q @ q.T, result.distance_covariance, rtol=0, atol=1e-11
            )
        self.assertLess(
            np.max(abs(result.lower @ result.lower.T - result.upper @ result.upper.T)),
            1e-14,
        )
        self.assertGreater(result.summary["lower_chi2"], 9)
        self.assertLess(result.summary["upper_chi2"], 9)
        self.assertAlmostEqual(result.summary["lower_chi2"], 9.00338246, places=7)
        self.assertGreater(
            result.summary["necessary_uniform_distance_variance_ratio_for_reversal"],
            2.38,
        )
        self.assertGreater(
            result.summary["constructed_distance_variance_ratio_range"][1], 20
        )

    def test_both_maps_in_both_full_release_matrices(self):
        result = self.result
        study = result.study
        for q in (result.lower, result.upper):
            contribution = (study.lift @ q) @ (study.lift @ q).T
            for tag in op.COVS:
                remainder = result.full[tag].copy()
                remainder[np.ix_(result.indices, result.indices)] -= contribution
                np.linalg.cholesky(remainder)
        self.assertGreater(
            min(result.summary["remainder_minimum_eigenvalues_mag2"].values()),
            3e-5,
        )

    def test_rekeying_changes_the_conditional_calibration_bound(self):
        sensitivity = self.result.summary["calibration_sensitivity"]
        positional = sensitivity["positional"]
        candidate = sensitivity["candidate"]
        self.assertAlmostEqual(positional["mean_mag"], -19.2488845401, places=9)
        self.assertAlmostEqual(candidate["mean_mag"], -19.2536665606, places=9)
        self.assertGreater(
            positional["statonly_full_response_bound_mag"],
            positional["needed_response_mag"],
        )
        self.assertLess(
            candidate["statonly_full_response_bound_mag"],
            candidate["needed_response_mag"],
        )
        self.assertLess(candidate["fixed_background_chi2_upper_bound"], 9)

    def test_independent_event_remainder_and_gaia_edit(self):
        summary = self.result.summary
        for value in summary[
            "n3147_independent_event_remainder_min_diagonal_mag2"
        ].values():
            self.assertAlmostEqual(value, -0.00179921, places=9)
        gaia = summary["gaia_variance_edit"]
        self.assertAlmostEqual(gaia["old_correction_mag"], 0.048, places=10)
        self.assertAlmostEqual(
            gaia["correction_difference_mag"], 1.0398686e-6, places=11
        )
        self.assertLess(gaia["revised_fixed_background_chi2"], 9)
        self.assertGreater(gaia["mean_host_change_mag"], 0.0006)


if __name__ == "__main__":
    unittest.main()
