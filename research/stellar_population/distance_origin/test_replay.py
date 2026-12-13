"""Focused checks of the anchor-variance reconstruction and its limits."""

import os
from pathlib import Path
import unittest

import numpy as np

import replay


class AlgebraTest(unittest.TestCase):
    def test_single_variance_update_matches_direct_gls(self):
        design = np.array([[1.0, 0.0], [1.0, 1.0], [0.0, 1.0], [2.0, 1.0], [1.0, -1.0]])
        value = np.array([0.3, -0.5, 1.2, 0.7, -0.2])
        lower = np.array(
            [
                [1.0, 0, 0, 0, 0],
                [0.1, 0.9, 0, 0, 0],
                [0, 0.2, 1.1, 0, 0],
                [0, 0, 0.1, 0.8, 0],
                [0.1, 0, 0, 0.2, 1.0],
            ]
        )
        covariance = lower @ lower.T
        baseline = replay.crosswalk.gls(design, value, covariance)
        revised = covariance.copy()
        revised[1, 1] = 0.8**2
        exact = replay.crosswalk.gls(design, value, revised)
        _, _, coefficient, direction, mean_change, mean_response = replay.prior_update(
            baseline, design, value, 1, 0.8
        )
        np.testing.assert_allclose(
            exact.covariance - baseline.covariance,
            coefficient * np.outer(direction, direction),
            atol=1e-14,
        )
        np.testing.assert_allclose(
            exact.coefficients - baseline.coefficients, mean_change, atol=1e-14
        )
        e = np.zeros(len(value))
        e[1] = 1
        np.testing.assert_allclose(exact.response(e), mean_response, atol=1e-14)


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
)
class ReleaseTest(unittest.TestCase):
    def test_direct_milky_way_refits(self):
        path = Path(os.environ["R22_INPUTS"])
        _, fit, x, y = replay.crosswalk.r22_inputs(path)
        v = fit.lower @ fit.lower.T
        g, h = replay.GAIA_ROW - 77, replay.HST_ROW - 77
        np.testing.assert_array_equal(x[g], x[h])
        for i in [h, g]:
            self.assertEqual(np.count_nonzero(v[i]), 1)
        extra = 1 / replay.NEW_SIGMA**2 - 1 / v[g, g]

        def changed(i):
            rows = v.copy()
            rows[i, i] = 1 / (extra + 1 / rows[i, i])
            return replay.crosswalk.gls(x, y, rows)

        gaia = changed(g)
        hst = changed(h)
        *_, coefficient, p, shift, _ = replay.prior_update(
            fit, x, y, g, replay.NEW_SIGMA
        )
        np.testing.assert_allclose(
            gaia.covariance - fit.covariance,
            coefficient * np.outer(p, p),
            rtol=0,
            atol=1e-14,
        )
        np.testing.assert_allclose(
            gaia.coefficients, fit.coefficients + shift, rtol=0, atol=1e-11
        )
        np.testing.assert_allclose(hst.covariance, gaia.covariance, rtol=0, atol=1e-14)
        self.assertGreater(
            np.mean(gaia.coefficients[:37] - hst.coefficients[:37]), 0.007
        )
        # Any perturbation on rows outside the two updated constraints has the same response.
        probes = np.zeros((len(y), 3))
        probes[[0, 1223, 2149], np.arange(3)] = 1
        np.testing.assert_allclose(
            gaia.response(probes), hst.response(probes), rtol=0, atol=1e-14
        )

    def test_gaia_precision_explains_covariance_but_not_mean(self):
        result = replay.replay(
            Path(os.environ["R22_INPUTS"]), Path(os.environ["PP_INPUTS"])
        )
        self.assertEqual(result["pair_count"], 666)
        self.assertAlmostEqual(result["old_gaia_sigma_mag"], 0.025, places=7)
        self.assertAlmostEqual(
            result["best_gaia_sigma_from_candidate_cov_mag"], 0.023, places=6
        )
        self.assertEqual(result["candidate_gaia_pairs_within_half_print_step"], 604)
        self.assertLess(result["candidate_gaia_pair_rms_mag2"], 4e-9)
        self.assertGreater(result["candidate_gaia_pair_max_mag2"], 1e-8)
        self.assertGreater(result["candidate_paper_control_pair_rms_mag2"], 1e-5)
        self.assertGreater(result["positional_gaia_pair_rms_mag2"], 9e-5)
        self.assertGreater(
            result["gaia_mean_and_common_offset_min_cell_excess_mag"], 0.00019
        )
        self.assertGreater(
            result["all_ancillary_mean_and_offset_min_cell_excess_mag"], 0.00017
        )


if __name__ == "__main__":
    unittest.main()
