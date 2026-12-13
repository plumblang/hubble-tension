"""Independent numerical checks of the release-level calibration crosswalk."""

import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from crosswalk import crosswalk, gls, rounding_interval, write_rows


class AlgebraTest(unittest.TestCase):
    def test_covariance_and_fixed_design_derivative(self):
        design = np.array(
            [
                [1.0, 0.0, 1.0],
                [1.0, 1.0, 0.0],
                [0.0, 1.0, 1.0],
                [2.0, 1.0, 1.0],
                [1.0, 2.0, -1.0],
                [0.0, 1.0, 2.0],
            ]
        )
        seed = np.array(
            [
                [1.0, 0.0, 0.0, 0.0, 0.0, 0.0],
                [0.1, 1.0, 0.0, 0.0, 0.0, 0.0],
                [0.0, 0.2, 1.0, 0.0, 0.0, 0.0],
                [0.0, 0.0, 0.3, 1.0, 0.0, 0.0],
                [0.1, 0.0, 0.0, 0.2, 1.0, 0.0],
                [0.0, 0.1, 0.0, 0.0, 0.2, 1.0],
            ]
        )
        covariance = seed @ seed.T + 0.5 * np.eye(6)
        y = np.array([3.0, 2.0, 1.0, 2.2, 0.7, -0.5])
        shift = np.array([0.3, -0.2, 0.0, 0.4, -0.1, 0.5])
        fit = gls(design, y, covariance)
        normal = design.T @ np.linalg.solve(covariance, design)
        expected_cov = np.linalg.inv(normal)
        expected_mu = expected_cov @ design.T @ np.linalg.solve(covariance, y)
        np.testing.assert_allclose(fit.coefficients, expected_mu, atol=1e-14, rtol=0)
        np.testing.assert_allclose(fit.covariance, expected_cov, atol=1e-14, rtol=0)
        np.testing.assert_allclose(
            fit.response(shift),
            gls(design, y + shift, covariance).coefficients - fit.coefficients,
            atol=1e-14,
            rtol=0,
        )

    def test_decimal_print_cell(self):
        difference, half, low, high = rounding_interval("30.1234", 30.1240)
        self.assertAlmostEqual(difference, -0.0006)
        self.assertAlmostEqual(half, 0.00005)
        self.assertAlmostEqual(low, -0.00065)
        self.assertAlmostEqual(high, -0.00055)


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
)
class ReleaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = crosswalk(
            Path(os.environ["R22_INPUTS"]), Path(os.environ["PP_INPUTS"])
        )

    def test_distances_and_covariance_diagonal(self):
        summary, hosts, curves, covariance, fit, design, y = self.results
        self.assertEqual((len(y), design.shape), (3138, (3138, 45)))
        self.assertEqual((len(hosts), len(curves), len(covariance)), (37, 77, 703))
        self.assertEqual(summary["pantheon_events"], 42)
        self.assertEqual(summary["candidate_displaced_table_rows"], 80)
        self.assertEqual(summary["candidate_displaced_calibrator_curves"], 15)
        self.assertEqual(summary["ceph_outside_zero_rounding_cell"], 37)
        self.assertTrue(all(float(row["ceph_minus_r22_mag"]) < 0 for row in hosts))
        self.assertAlmostEqual(
            summary["ceph_minus_r22_max_abs_mag"], 0.001207527, places=9
        )
        self.assertGreater(summary["common_offset_rounding_gap_mag"], 0.0005)
        self.assertLess(summary["r22_table6_sigma_max_abs_difference_mag"], 0.0005)
        self.assertGreater(np.linalg.eigvalsh(fit.covariance[:37, :37])[0], 0)
        self.assertEqual(
            {row["covariance_index_positional"] for row in curves},
            {row["table_index"] for row in curves},
        )

    def test_crosshost_proxy_and_axis_sensitivity(self):
        summary, _, _, covariance, *_ = self.results
        primary = summary["positional"]
        sensitivity = summary["candidate_sensitivity"]
        self.assertEqual(primary["crosshost_pair_count"], 666)
        self.assertEqual(sensitivity["crosshost_pair_count"], 666)
        self.assertGreater(primary["crosshost_rms_difference_mag2"], 9e-5)
        self.assertLess(sensitivity["crosshost_rms_difference_mag2"], 2.2e-5)
        self.assertLess(sensitivity["crosshost_max_abs_difference_mag2"], 3e-5)
        self.assertGreater(primary["min_eigen_statonly_minus_r22_lift_mag2"], 0)
        self.assertLess(primary["min_eigen_total_minus_statonly_mag2"], -0.006)
        self.assertEqual(primary["negative_diagonals_total_minus_statonly"], 6)
        self.assertLess(
            primary["min_eigen_total_minus_statonly_minus_r22_lift_mag2"], -0.1
        )
        self.assertTrue(
            all(
                row["statonly_pos_mean_mag2"] == ""
                for row in covariance
                if row["host_a"] == row["host_b"]
            )
        )

    def test_reviewed_csv_replay(self):
        _, hosts, curves, covariance, *_ = self.results
        with TemporaryDirectory() as work:
            for name, rows in (
                ("crosswalk_hosts.csv", hosts),
                ("crosswalk_curves.csv", curves),
                ("crosswalk_cov.csv", covariance),
            ):
                path = Path(work) / name
                write_rows(path, rows)
                self.assertEqual(
                    path.read_bytes(), (Path(__file__).parent / name).read_bytes()
                )


if __name__ == "__main__":
    unittest.main()
