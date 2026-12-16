"""Small exact tests for the host-pair dual certificate."""

from fractions import Fraction as F
import unittest

import numpy as np

from host_sum import U, Q, bound, certify, check_gram, scale_inputs, terms


class Certificate(unittest.TestCase):
    def test_correlated_intercept(self):
        x = np.ones((2, 1))
        v = np.array([[1.0, 0.5], [0.5, 2.0]])
        floor = bound(certify(x, v, [1]))
        self.assertLessEqual(floor, F(7, 8))
        self.assertGreater(floor, F(7, 8) - F(1, 10**8))

    def test_bad_dual_cannot_inflate_variance(self):
        x, v = scale_inputs(np.eye(2), np.eye(2))
        for b in (np.zeros(2), np.array([1.25, -0.75])):
            values = terms(x, v, [1, 1], np.ones(2), b)
            self.assertLess(bound(values), 0)
        with self.assertRaisesRegex(ValueError, "dual overflow"):
            terms(x, v, [1, 1], np.ones(2), np.full(2, 128.0))

    def test_reject_missing_slack_and_overflow(self):
        eye = np.eye(3, dtype=np.int64)
        self.assertEqual(check_gram(U * eye, Q * eye // 2), F(3, 4))
        with self.assertRaisesRegex(ValueError, "insufficient"):
            check_gram(U * eye, Q * eye)
        with self.assertRaisesRegex(ValueError, "overflow"):
            check_gram(U * eye, 2**32 * eye)
        with self.assertRaisesRegex(ValueError, "integer"):
            check_gram(U * eye, eye.astype(float))

    def test_reject_asymmetry(self):
        v = np.array([[1.0, 0.25], [0.0, 1.0]])
        with self.assertRaisesRegex(ValueError, "invalid covariance"):
            scale_inputs(np.ones((2, 1)), v)


if __name__ == "__main__":
    unittest.main()
