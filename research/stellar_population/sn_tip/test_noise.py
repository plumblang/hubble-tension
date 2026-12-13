"""Independent optimization and saddlepoint checks for the conditional bounds."""

import os
from pathlib import Path
import unittest

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from scipy.special import ndtr, ndtri

from research.stellar_population.sn_tip import noise, study


def independent_minimum(s, tip_sigma, design, tip_case, start):
    target = np.array([0.0, 0.0, 0.0, 0.0, 1.0])
    if tip_case == "diagonal":
        tip = np.diag(tip_sigma**2)

        def objective(q):
            return np.sqrt(q @ s @ q) + np.sqrt(q @ tip @ q)

        def jacobian(q):
            return s @ q / np.sqrt(q @ s @ q) + tip @ q / np.sqrt(q @ tip @ q)

        result = minimize(
            objective,
            start,
            jac=jacobian,
            constraints={"type": "eq", "fun": lambda q: design.T @ q - target},
            method="SLSQP",
            options={"ftol": 1e-12, "maxiter": 2000},
        )
    else:
        dimension = len(tip_sigma)

        def objective(z):
            return np.sqrt(z[:dimension] @ s @ z[:dimension]) + z[dimension:].sum()

        def jacobian(z):
            return np.r_[
                s @ z[:dimension] / np.sqrt(z[:dimension] @ s @ z[:dimension]),
                np.ones(dimension),
            ]

        result = minimize(
            objective,
            np.r_[start, tip_sigma * abs(start)],
            jac=jacobian,
            constraints=[
                {"type": "eq", "fun": lambda z: design.T @ z[:dimension] - target},
                {
                    "type": "ineq",
                    "fun": lambda z: z[dimension:] - tip_sigma * z[:dimension],
                },
                {
                    "type": "ineq",
                    "fun": lambda z: z[dimension:] + tip_sigma * z[:dimension],
                },
            ],
            method="SLSQP",
            options={"ftol": 1e-12, "maxiter": 2000},
        )
    if not result.success:
        raise AssertionError(result.message)
    return result.fun


class NoiseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.environ.get("PP_INPUTS"):
            raise unittest.SkipTest(
                "set PP_INPUTS to the pinned pantheon-response directory"
            )
        cls.obs, cls.certificates, cls.combined = noise.results(
            Path(os.environ["PP_INPUTS"])
        )

    def test_pinned_design_and_optima(self):
        self.assertEqual(self.obs.attachment.shape, (19, 10))
        self.assertEqual(np.linalg.matrix_rank(self.obs.attachment), 10)
        self.assertEqual(np.linalg.matrix_rank(self.obs.design), 5)
        self.assertEqual(np.linalg.matrix_rank(noise.nuisance_design(self.obs)), 14)
        expected = {
            ("positional", "diagonal"): 0.143381071423,
            ("candidate", "diagonal"): 0.129776315791,
            ("positional", "free_psd"): 0.210056791386,
            ("candidate", "free_psd"): 0.200534097166,
        }
        for key, value in expected.items():
            item = self.certificates[key]
            self.assertAlmostEqual(item.worst_sigma, value, places=10)
            self.assertLess(item.sign_lower, item.np_upper)
            self.assertLess(item.np_upper, 0.90)
            np.testing.assert_allclose(
                np.diag(item.tip_covariance), self.obs.tip_sigma**2, atol=1e-13, rtol=0
            )
            np.testing.assert_allclose(
                self.obs.attachment.T @ item.v, item.q, atol=1e-10, rtol=0
            )
            np.testing.assert_allclose(
                self.obs.design.T @ item.q, [0, 0, 0, 0, 1], atol=1e-10, rtol=0
            )
        signs = [-1, -1, 0, -1, 1, -1, -1, -1, 1, 1]
        for assignment in noise.ASSIGNMENTS:
            q = self.certificates[(assignment, "free_psd")].q
            np.testing.assert_array_equal(
                np.sign(np.where(abs(q) < 1e-10, 0, q)), signs
            )
        for tip_case, (item, candidate_at_positional) in self.combined.items():
            self.assertEqual(item.assignment, "positional")
            self.assertLess(candidate_at_positional, item.worst_sigma)
            c = self.certificates[("candidate", tip_case)].sn_covariance
            self.assertAlmostEqual(
                candidate_at_positional,
                np.sqrt(item.v @ c @ item.v) + item.tip_sigma,
                places=12,
            )

    def test_independent_convex_optimization(self):
        start = study.minimum_variance(np.eye(10), self.obs.design)
        for (assignment, tip_case), item in self.certificates.items():
            s = noise.host_covariance(item.sn_covariance, self.obs.attachment)
            value = independent_minimum(
                s, self.obs.tip_sigma, self.obs.design, tip_case, start
            )
            self.assertAlmostEqual(value, item.worst_sigma, places=8)

    def test_one_covariance_is_least_favourable_for_all_contrasts(self):
        b = noise.nuisance_design(self.obs)
        signal = study.TIP_TRUE_MINUS_INFERRED
        physical_shift = np.r_[np.zeros(19), -signal * self.obs.response]
        host_null = null_space(self.obs.design.T)
        curve_null = null_space(self.obs.attachment.T)
        for item in self.certificates.values():
            joint = item.joint_covariance
            w = np.r_[item.v, -item.q]
            self.assertGreaterEqual(np.linalg.eigvalsh(joint).min(), -1e-10)
            self.assertAlmostEqual(w @ joint @ w, item.worst_sigma**2, places=10)
            np.testing.assert_allclose(w @ b, 0, atol=1e-10, rtol=0)
            pair_shift = physical_shift + b @ item.nuisance_shift
            np.testing.assert_allclose(
                pair_shift,
                signal / item.worst_sigma**2 * (joint @ w),
                atol=1e-10,
                rtol=0,
            )
            self.assertAlmostEqual(w @ pair_shift, signal, places=10)
            self.assertAlmostEqual(
                pair_shift @ np.linalg.pinv(joint, rtol=1e-11) @ pair_shift,
                (signal / item.worst_sigma) ** 2,
                places=9,
            )
            s = noise.host_covariance(item.sn_covariance, self.obs.attachment)
            for scale in (0.03, -0.07):
                q_alt = item.q + scale * host_null[:, 0]
                v_alt = (
                    np.linalg.solve(item.sn_covariance, self.obs.attachment @ s @ q_alt)
                    + scale * curve_null[:, 0]
                )
                alt = np.r_[v_alt, -q_alt]
                np.testing.assert_allclose(alt @ b, 0, atol=1e-10, rtol=0)
                self.assertAlmostEqual(alt @ physical_shift, signal, places=10)
                self.assertAlmostEqual(alt @ joint @ w, item.worst_sigma**2, places=10)
                self.assertGreaterEqual(alt @ joint @ alt + 1e-10, item.worst_sigma**2)

    def test_power_bounds_and_exact_strong_criterion(self):
        z_size = ndtri(1 - noise.SIZE)
        z_power = ndtri(noise.TARGET_POWER)
        for item in self.certificates.values():
            sigma = item.worst_sigma
            delta = abs(study.TIP_TRUE_MINUS_INFERRED)
            self.assertAlmostEqual(item.np_upper, ndtr(delta / sigma - z_size))
            self.assertAlmostEqual(
                item.sign_lower, 2 * noise.SIZE * ndtr(delta / sigma)
            )
            self.assertAlmostEqual(2 * noise.SIZE * ndtr(0), noise.SIZE)
            self.assertAlmostEqual(ndtr(-z_size), noise.SIZE)
            self.assertGreater(sigma, noise.required_sigma())
            strong = sigma * (z_size + z_power)
            self.assertLess(ndtr(0.99 * strong / sigma - z_size), noise.TARGET_POWER)
            self.assertGreater(ndtr(1.01 * strong / sigma - z_size), noise.TARGET_POWER)
            self.assertAlmostEqual(
                ndtr((strong - z_size * sigma) / sigma), noise.TARGET_POWER
            )
        self.assertAlmostEqual(noise.required_sigma(), 0.001925014012, places=11)

    def test_pattern_mimic_control(self):
        b = noise.nuisance_design(self.obs)
        shifted_tip = np.r_[np.zeros(19), self.obs.response]
        shifted_sn = np.r_[self.obs.attachment @ self.obs.response, np.zeros(10)]
        self.assertGreater(
            np.linalg.norm(
                shifted_tip - b @ np.linalg.lstsq(b, shifted_tip, rcond=None)[0]
            ),
            0.1,
        )
        enriched = np.column_stack((b, shifted_tip))
        self.assertEqual(np.linalg.matrix_rank(enriched), np.linalg.matrix_rank(b) + 1)
        np.testing.assert_allclose(
            shifted_sn + shifted_tip,
            b[:, :10] @ self.obs.response,
            atol=0,
            rtol=0,
        )
        physical_shift = -study.TIP_TRUE_MINUS_INFERRED * shifted_tip
        np.testing.assert_allclose(
            physical_shift + enriched[:, -1] * study.TIP_TRUE_MINUS_INFERRED,
            0,
            atol=0,
            rtol=0,
        )
        self.assertAlmostEqual(ndtr(-ndtri(1 - noise.SIZE)), noise.SIZE)


if __name__ == "__main__":
    unittest.main()
