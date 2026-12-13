"""Cross-check the raw Cepheid design without using a magnitude outcome."""

from fractions import Fraction as F
import os
from pathlib import Path
import unittest

from astropy.io import fits
import numpy as np
from scipy import linalg, sparse
from scipy.optimize import linprog
from scipy.stats import norm, wasserstein_distance

from balance import (
    BITS,
    HERE,
    HOSTS,
    MASS,
    check_feasible,
    exact_solve,
    inputs,
    inventory,
    minimum_transport,
    objective,
    power,
    transport,
    variance_minimum,
)


class FailureTest(unittest.TestCase):
    def test_bad_basis_or_contrast(self):
        with self.assertRaisesRegex(ValueError, "singular"):
            exact_solve([[1, 0], [1, 0]], [1, 1])
        with self.assertRaisesRegex(ValueError, "negative"):
            check_feasible(np.array([[1, 1]]), np.array([1]), np.array([-1, 2]))
        with self.assertRaisesRegex(ValueError, "moments"):
            check_feasible(np.array([[1, 1]]), np.array([1]), np.array([1, 1]))

    def test_wrong_information_fails(self):
        measures = {
            "spd.m": "0.001",
            "dof": 511,
            "chi2_min": {"lo": "176.1955801", "hi": "176.1955809"},
        }
        records = {
            **{str(k): None for k in range(11)},
            "projected": {"measures": measures},
        }
        power(records)
        measures["chi2_min"]["hi"] = "176.19559"
        with self.assertRaisesRegex(ValueError, "information"):
            power(records)

    def test_selection_reverses_mean_change(self):
        before = np.array([-0.2, 0.02])
        after = before - 0.03
        self.assertTrue(np.all(after < before))
        self.assertAlmostEqual(
            after[after < 0].mean() - before[before < 0].mean(), 0.08
        )


@unittest.skipUnless(os.environ.get("R22_INPUTS"), "set R22_INPUTS")
class StellarContrastTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["R22_INPUTS"])
        d = cls.d = inputs(cls.root)
        cls.cov = d.covariance
        a, b = d.equations(True)
        cls.a = a / np.array([1.0] * 11 + [2**BITS, 100, 2**BITS])[:, None]
        cls.b = b.astype(float)
        cls.z = d.z / 2**BITS
        cls.q = d.metric * np.outer(d.sign, d.sign)
        first = variance_minimum(d, cls.cov, False)
        second = variance_minimum(d, cls.cov, True)
        third, cls.bound, lo, hi = minimum_transport(d, cls.cov)
        cls.results = [first, second, (third, lo, hi)]
        cls.points = [entry[0] for entry in cls.results]

    def test_coordinates_against_original_columns(self):
        d = self.d
        lines = (self.root / "table2.tex").read_text().splitlines()[8:2158]
        source = [line.split("&") for line in lines]
        kept = [j for j, r in enumerate(source) if r[0].strip() in HOSTS]
        np.testing.assert_array_equal(kept, d.indices)
        raw = fits.getdata(self.root / "alll_shoes_ceph_topantheonwt6.0_112221.fits")
        np.testing.assert_array_equal(raw[41, kept], self.a[11] * d.sign)
        np.testing.assert_array_equal(raw[43, kept], self.z)
        np.testing.assert_array_equal(
            [float(source[j][5]) for j in kept], self.a[12] * d.sign
        )
        self.assertEqual(inventory(d, self.points), (HERE / "balance.csv").read_text())

    def test_variances_with_independent_free_face_solves(self):
        for i, (y, lo, hi) in enumerate(self.results):
            self.assertLess(float(hi - lo), 1e-9)
            x = y.astype(float)
            self.assertAlmostEqual(x @ self.q @ x, float(hi), places=13)
            f = x > 0
            a = self.a[:11] if i == 0 else self.a
            b = self.b[: len(a)]
            if i == 2:
                # Detect every binding transport constraint from the weights.
                controls = np.unique(self.z[self.d.sign < 0])
                cuts = (self.z[None, :] < controls[1:, None]) * self.d.sign
                self.assertLess(max(cuts @ x), 1e-12)
                tight = np.abs(cuts @ x) < 1e-12
                a = np.vstack((a, cuts[tight]))
                b = np.r_[b, np.zeros(sum(tight))]
            np.testing.assert_allclose(a @ x, b, atol=1e-12)
            # Whiten the quadratic form, then solve the minimum-norm problem
            # on this face by SVD, allowing dependent rows.
            chol = np.linalg.cholesky(self.q[np.ix_(f, f)])
            matrix = linalg.solve_triangular(chol, a[:, f].T, lower=True).T
            u = np.linalg.lstsq(matrix, b, rcond=1e-11)[0]
            self.assertLessEqual(float(lo), u @ u + 2e-13)
            self.assertAlmostEqual(u @ u, float(hi), places=12)
            np.testing.assert_allclose(chol.T @ x[f], u, atol=2e-8)

    def test_direct_transport_lp(self):
        n = len(self.z)
        order = np.argsort(self.z, kind="stable")
        # A nonnegative slack covers both signs of each cumulative difference.
        c = np.tril(np.ones((n, n)))[:, np.argsort(order)] * self.d.sign
        c = sparse.csr_matrix(c)
        minus = -sparse.eye(n)
        lp = linprog(
            np.r_[np.zeros(n), np.diff(self.z[order]), 0.0],
            A_eq=sparse.hstack(
                [sparse.csr_matrix(self.a), sparse.csr_matrix(self.a.shape)]
            ),
            b_eq=self.b,
            A_ub=sparse.bmat([[c, minus], [-c, minus]]),
            b_ub=np.zeros(2 * n),
            method="highs",
            options={
                "primal_feasibility_tolerance": 1e-10,
                "dual_feasibility_tolerance": 1e-10,
            },
        )
        self.assertTrue(lp.success, lp.message)
        self.assertAlmostEqual(lp.fun, float(self.bound), places=10)
        pos = self.d.sign > 0
        for y in self.points:
            x = y.astype(float)
            direct = wasserstein_distance(self.z[pos], self.z[~pos], x[pos], x[~pos])
            self.assertAlmostEqual(direct, float(transport(self.d, y)), places=13)

    def test_metal_gap_and_nonlinear_alias(self):
        i = HOSTS.index("N7250")
        threshold = min(self.z[self.d.sign < 0])
        self.assertEqual(sum(self.d.host == i), 21)
        self.assertGreater(threshold, -0.25)
        self.assertLess(max(self.z[self.d.host == i]), -0.25)
        y = self.points[2]
        self.assertEqual(y[self.d.indices == 2001][0], MASS[i])
        self.assertEqual(sum(y[self.d.host == i] > 0), 1)
        for point in self.points[1:]:
            contrast = self.d.sign * point
            amp = contrast @ (self.z < -0.25)
            self.assertGreaterEqual(amp, MASS[i])
            hinge = abs(self.d.z - int(2**BITS * threshold))
            gap = (contrast @ hinge.astype(object)) / 2**BITS
            self.assertGreaterEqual(gap, self.bound)
            # Two allowed, oppositely signed curves can erase the signal.
            signal = F("0.0146") * F("4.11") / F("4.61591115")
            slope = (signal - 4 * F("0.003")) / (2 * gap)
            self.assertTrue(F(0) < slope < F("0.034"))
        self.assertEqual(gap, self.bound)

    def test_weight_changes_can_destroy_balance(self):
        y = self.points[1].copy()
        i, j = np.flatnonzero((self.d.host == 0) & (y > 0))[:2]
        y[i], y[j] = y[j], y[i]
        check_feasible(*self.d.equations(False), y)
        with self.assertRaisesRegex(ValueError, "moments"):
            check_feasible(*self.d.equations(True), y)
        self.assertNotEqual(objective(self.cov, y), self.results[1][2])

    def test_unrestricted_projection_and_size(self):
        positive = self.d.sign > 0
        # Reconstruct the model using colour in magnitudes, without the
        # staged FITS matrix. QR projection is independent of Plumb's GLS.
        rows = np.column_stack(
            [np.ones(len(self.z)), (self.a[11:] * self.d.sign).T, positive]
        )
        whitened = linalg.solve_triangular(
            np.linalg.cholesky(self.d.metric), rows, lower=True
        )
        q, r = np.linalg.qr(whitened)
        info = r[-1, -1] ** 2
        residual = whitened[:, -1] - q[:, :-1] @ r[:-1, -1]
        self.assertAlmostEqual(info, residual @ residual, places=10)
        self.assertTrue(176.19558 < info < 176.195581)
        for c, ratio, bias, upper in [
            (0.048, 1 / 0.901507155155, 0, 0.030807),
            (0.1538965946, 1 / 0.901507155155, 0, 0.378341),
            (0.048, 4.11 / 4.74158880, 0, 0.021509),
            (0.1538965946, 4.11 / 4.74158880, 0, 0.210373),
            (0.0146, 4.11 / 4.61591115, 0, 0.008125),
            (0.0146, 4.11 / 4.61591115, 0.003, 0.005196),
        ]:
            distance = np.sqrt(info) * (c * ratio - 4 * bias)
            self.assertLess(norm.cdf(distance - norm.ppf(0.995)), upper)


if __name__ == "__main__":
    unittest.main()
