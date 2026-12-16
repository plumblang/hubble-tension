"""Positive controls, contradictions and refusals for the background transfer."""

from fractions import Fraction as F
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from scipy.linalg import cho_factor
from scipy.optimize import linprog

import crowding_check as check
import crowding_dual as dual
import crowding_models as models
import crowding_rows as rows
import crowding_search as search
from central_check import digest, read


class LocalFactor(unittest.TestCase):
    def setUp(self):
        self.k = np.array([31, 99, -23, 120, 522, 701], np.int64)
        self.shared = np.outer(np.arange(6) + 1, np.arange(6) + 1) / 10**5
        self.cov = np.float32(self.shared + rows.local_product(self.k)).astype(float)
        self.cov += np.eye(6)

    def test_sign_and_scale(self):
        np.testing.assert_array_equal(rows.recover(self.cov, self.shared), self.k)
        np.testing.assert_array_equal(
            rows.local_product(self.k), rows.local_product(-self.k)
        )
        perm = np.array([2, 4, 1, 0, 3, 5])
        ix = np.ix_(perm, perm)
        np.testing.assert_array_equal(
            rows.recover(self.cov[ix], self.shared[ix]), self.k[perm]
        )

    def test_one_bit_outside_pivots(self):
        c = self.cov.copy()
        c[0, 2] = c[2, 0] = np.nextafter(np.float32(c[0, 2]), np.float32(np.inf))
        with self.assertRaisesRegex(ValueError, "within-host mismatch"):
            rows.recover(c, self.shared)

    def test_insufficient_or_inconsistent_information(self):
        with self.assertRaisesRegex(ValueError, "triples"):
            rows.recover(self.cov[:2, :2], self.shared[:2, :2])
        with self.assertRaisesRegex(ValueError, "sign"):
            rows.edge(0.1, 0.1)
        with self.assertRaisesRegex(ValueError, "grid"):
            rows.certify_grid(self.cov, self.shared, self.k + 1)
        self.cov[0, 0] = 0
        with self.assertRaisesRegex(ValueError, "diagonal"):
            rows.recover(self.cov, self.shared)


class DualCertificates(unittest.TestCase):
    def test_exact_small_system(self):
        x = np.ones((3, 1))
        v = np.diag([0.5, 1.0, 0.25])
        t = dual.solve(x, v, cho_factor(v), [F(1)])
        for a, b in zip(t.weights, (2, 1, 4), strict=True):
            self.assertLess(abs(F(a, dual.UNIT) - F(b, 7)), t.radius * 2)
        self.assertLess(abs(t.variance - F(1, 7)), 3 * t.radius)
        r = dual.solve(x, v, cho_factor(v), [F(0)], rhs=np.array([0.25, 0, 0]))
        np.testing.assert_allclose(
            r.grid().astype(float) / dual.GRID, [5 / 14, -1 / 14, -2 / 7]
        )
        self.assertLess(abs(r.variance - F(5, 56)), 3 * r.radius)

    def test_nonidentifiable(self):
        with self.assertRaises((np.linalg.LinAlgError, ValueError)):
            dual.left_inverse(np.ones((4, 2)))

    def test_two_host_support_matches_linear_program(self):
        q = np.array([0.05, -0.17, 0.16, -0.15])
        t = np.array([0.35, -0.05, 0.25, 0.45])
        g = np.array([0, 0, 1, 1])
        lo, hi = np.array([4.11, 4.22, 4.44, 4.33]), np.array([5.01, 5.17, 4.84, 5.0])
        chosen = search.support(q, t, g, lo, hi)
        z = np.eye(2)[g]
        a = np.vstack(
            (np.c_[np.eye(4), -z * hi[:, None]], np.c_[-np.eye(4), z * lo[:, None]])
        )
        opt = linprog(
            np.r_[-q, 0, 0],
            a,
            np.zeros(8),
            np.r_[t, 0, 0][None, :],
            [0.048],
            bounds=[(0, None)] * 4 + [(0, search.CAP)] * 2,
        )
        self.assertTrue(opt.success)
        self.assertAlmostEqual(t @ chosen[:4], 0.048, places=14)
        self.assertAlmostEqual(q @ chosen[:4], -opt.fun, places=12)
        self.assertLessEqual(np.max(a @ chosen), 1e-14)

    def test_pins(self):
        lock = models.SRC / "reviewed.lock"
        self.assertEqual(digest(lock), check.LOCK)
        self.assertEqual(digest(models.SRC / "witnesses.csv"), models.WITNESSES)
        self.assertEqual(len(read(lock)["modules"]), 5)
        with self.assertRaisesRegex(ValueError, "wrong findings"):
            check.findings("residuals", {})


@unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 input required")
class PublishedChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = rows.build(Path(os.environ["R22_INPUTS"]))

    def test_factor_support(self):
        k = self.d.keys
        self.assertEqual(
            (len(k), k.min(), k.max(), k.sum(), sum(k < 0)),
            (2593, -32, 1497, 1319052, 3),
        )
        self.assertEqual((self.d.names[1177], k[1177]), ("N3583", 1316))
        self.assertEqual(np.count_nonzero(self.d.u), 2593)
        self.assertTrue(np.all(self.d.u[2593:] == 0))

    def test_common_calibration_in_design(self):
        d = self.d
        shift = d.x[:, :37] @ d.active[:37].astype(float)
        self.assertEqual(np.count_nonzero(shift), 1555)
        np.testing.assert_array_equal(shift > 0, d.signal > 0)
        self.assertGreater(np.ptp(d.signal[shift > 0]), 0.001)

    def test_population_mutation(self):
        signals = models.witnesses(self.d)
        self.assertEqual(signals.shape, (4, 3138))
        self.assertFalse(np.any(signals[:, 2150:]))
        with TemporaryDirectory() as work:
            path = Path(work) / "witnesses.csv"
            path.write_bytes((models.SRC / path.name).read_bytes() + b"\\n")
            with self.assertRaisesRegex(ValueError, "wrong release bytes"):
                models.witnesses(self.d, path)
