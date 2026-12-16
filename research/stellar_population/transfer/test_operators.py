"""Cross-check the distance maps using the full covariance and separate optimization."""

import contextlib
import io
import os
from pathlib import Path
import unittest

import numpy as np
from scipy.optimize import minimize

import operators as op


class Controls(unittest.TestCase):
    def test_domain_and_empty_directions(self):
        for v in ([0.0, 0.0], [1.0, np.nan]):
            with self.assertRaisesRegex(ValueError, "unidentified"):
                op.unit(np.asarray(v))
        np.testing.assert_array_equal(op.unit(np.array([-5.0, 0])), [-1.0, 0])
        with self.assertRaises(np.linalg.LinAlgError):
            op.allowance(np.eye(2), np.eye(2), np.eye(2) * 2)


@unittest.skipUnless(
    os.getenv("PP_INPUTS") and os.getenv("R22_INPUTS"), "pinned inputs required"
)
class LinearOperators(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pp = Path(os.environ["PP_INPUTS"])
        cls.a = op.build(Path(os.environ["R22_INPUTS"]), cls.pp)

    def test_matching_host_rows(self):
        a = self.a
        with contextlib.redirect_stdout(io.StringIO()):
            scores, report = op.evaluate(a)
        self.assertEqual(report, (op.HERE / "responses.csv").read_text())
        self.assertAlmostEqual(scores["lower"], 9.0196465432, places=8)
        self.assertAlmostEqual(scores["upper"], 7.8697218861, places=8)
        with self.assertRaisesRegex(ValueError, "budget"):
            a.extremum(1.001)
        with self.assertRaisesRegex(ValueError, "leakage"):
            a.constrained_min(-1e-4)

    def test_direct_covariance_and_calibration(self):
        a = self.a
        # Apply the two responses to the complete data, without Schur reduction.
        indices = op.cw.release_table(self.pp)[1]
        both = [a.extremum(t) for t in (-0.95, 0.95)]
        targets = np.linalg.lstsq(a.x, np.column_stack((a.z, a.s)), rcond=None)[0][:37]
        np.testing.assert_allclose(
            a.baseline @ np.column_stack((a.z, a.s)), targets, atol=1e-11, rtol=0
        )
        model = np.linspace(-1, 1, 45)
        for q in both:
            np.testing.assert_allclose(
                q @ (a.z + a.x @ model), a.d + model[:37], atol=1e-10, rtol=0
            )
        for tag in op.COVS:
            raw = np.loadtxt(self.pp / f"Pantheon+SH0ES_{tag}.cov", skiprows=1)
            full = op.sym(raw.reshape(1701, 1701))
            old = None
            for q in both:
                block = (a.lift @ q) @ (a.lift @ q).T
                remainder = full.copy()
                remainder[np.ix_(indices, indices)] -= block
                np.linalg.cholesky(remainder)
                if old is not None:
                    np.testing.assert_allclose(remainder, old, rtol=0, atol=1e-14)
                old = remainder

    def test_sharp_radius_and_adversary(self):
        a = self.a
        np.testing.assert_allclose(
            a.bounds(a.budgets["STATONLY_full"]),
            [0.044863316956, 0.051137031901],
            rtol=0,
            atol=1e-11,
        )
        for t in (-1, 1):
            q = a.extremum(t)
            values, slack = a.verify_map(q)
            self.assertAlmostEqual(slack["STATONLY_full"], 0, places=11)
            self.assertGreater(slack["STAT+SYS_full"], 0.0001)
            self.assertAlmostEqual(
                a.weight @ values,
                a.bounds(a.budgets["STATONLY_full"])[int(t > 0)],
                places=11,
            )
            with self.assertRaisesRegex(ValueError, "negative covariance"):
                a.verify_map(q + 0.001 * (q - a.base_fit))

    def test_independent_minimum_over_both_ellipsoids(self):
        # Express shifts in mmag and optimize all 37 coordinates, with no active set supplied.
        a = self.a
        mu = 1000 * (a.base_fit @ a.s)
        factors = [
            np.linalg.cholesky(
                a.budgets[tag + "_full"] * (a.residual @ a.residual) * 1e6
            )
            for tag in op.COVS
        ]
        scale = factors[0]
        # Remove the constant intercept and give SLSQP a unit objective gradient.
        direction = op.unit(a.weight @ scale)
        constraints = [
            dict(
                type="ineq",
                fun=lambda y, t=t: 1 - (t @ y) @ (t @ y),
                jac=lambda y, t=t: -2 * t.T @ (t @ y),
            )
            for t in (np.linalg.solve(factor, scale) for factor in factors)
        ]
        for b in (0, 0.5, 0.658200986, 0.7, 1.0):
            lower = np.zeros(37)
            lower[a.screened] = -b
            result = minimize(
                lambda y: direction @ y,
                np.zeros(37),
                jac=lambda y: direction,
                method="SLSQP",
                constraints=[
                    *constraints,
                    dict(
                        type="ineq",
                        fun=lambda y: mu + scale @ y - lower,
                        jac=lambda y: scale,
                    ),
                ],
                options=dict(maxiter=1000, ftol=1e-11),
            )
            self.assertTrue(result.success, result.message)
            shifts = mu + scale @ result.x
            self.assertGreaterEqual(min(shifts - lower), -1e-11)
            for factor in factors:
                normalized = np.linalg.solve(factor, shifts - mu)
                self.assertLessEqual(normalized @ normalized, 1 + 1e-11)
            minimum, x, _ = a.constrained_min(b / 1000)
            self.assertAlmostEqual(a.weight @ shifts, minimum * 1000, places=7)
            np.testing.assert_allclose(shifts, x * 1000, atol=2e-5, rtol=0)
            if b in (0, 0.5):
                self.assertLess(a.score(minimum), 9)
            elif b == 0.658200986:
                self.assertAlmostEqual(a.score(minimum), 9, places=8)
            else:
                self.assertGreater(a.score(minimum), 9)


if __name__ == "__main__":
    unittest.main()
