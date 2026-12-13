"""Independent LP, signed loadings, shared calibration and rejection cases."""

from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.optimize import linprog

import mode_weights as mw


@unittest.skipUnless(os.getenv("R22_INPUTS"), "set R22_INPUTS to the pinned release")
class ModeWeightsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        panel, groups, _, cls.base, cls.v = mw.mc.raw_design(
            Path(os.environ["R22_INPUTS"])
        )
        cls.steps = mw.mc.extract(cls.v, groups, (0, 259, 274))
        cls.panel = panel
        cls.runs = {}
        for name in mw.CASES:
            p = mw.program(name, panel, cls.steps)
            cls.runs[name] = (p, mw.certify(p, *mw.propose(p)))

    def test_external_share_variables(self):
        # Give each galaxy a separate share variable and keep its constraint
        # active even if all of its stars sit at a bound.
        for name, (p, cert) in self.runs.items():
            n = len(p.stars)
            nh = len(p.counts)
            # [positive stellar weights, shares, upper bound]
            h = np.array([i == p.groups for i in range(nh)], float)
            a = np.c_[h, -np.eye(nh), np.zeros(nh)]
            b = np.zeros(nh)
            mat = np.array(
                [
                    [r[2] * r[j] / s for r in p.stars]
                    for j, s in zip(
                        [3, 4, 5, 6], [1 << 37, 100, 1 << 37, 100000], strict=True
                    )
                ]
            )
            match = mat[:-1] if name == "exposure" else mat
            a = np.vstack(
                [
                    a,
                    np.c_[match, np.zeros((len(match), nh + 1))],
                    np.r_[np.zeros(n + 9), np.ones(nh - 9), 0.0],
                ]
            )
            b = np.r_[b, np.zeros(len(match)), 1.0]
            bounds = [(0, None)] * n
            for j in range(nh):
                fixed = j < 9 or name != "anchor"
                bounds.append((mw.sw.PERCENT[j] / 100,) * 2 if fixed else (0, 1))
            bounds.append((0, 1) if name == "cap" else (1 / 30, 1 / 30))
            floor = np.c_[-np.eye(n), h.T / (20 * p.counts), np.zeros(n)]
            cap = np.c_[np.eye(n), np.zeros((n, nh)), -np.ones(n)]
            goal = np.zeros(n + nh + 1)
            if name == "exposure":
                goal[:n] = mat[-1]
            else:
                goal[-2 if name == "anchor" else -1] = 1.0
            fit = linprog(
                goal,
                np.vstack((floor, cap)),
                np.zeros(2 * n),
                a,
                b,
                bounds,
                method="highs-ipm",
            )
            self.assertTrue(fit.success)
            self.assertAlmostEqual(
                fit.fun,
                float(cert[2]) / (100000 if name == "exposure" else 1),
                places=9,
            )
            np.testing.assert_allclose(
                fit.x[n : n + nh], cert[3].astype(float), atol=1e-8, rtol=0
            )

    def test_old_slope_balance_leaves_a_loading(self):
        rows, _ = mw.sw.design(self.panel)
        w = [F(s * num, den) for _, i, _, s, _, _, _, num, den in rows]
        assigned = [r[6] for r in rows]
        signed = (
            sum(a * int(self.steps[r[1]]) for a, r in zip(w, rows, strict=True))
            / 100000
        )
        self.assertEqual(sum(a * z for a, z in zip(w, assigned, strict=True)), 0)
        self.assertTrue(F(".01119164441") < signed < F(".01119164442"))
        self.assertGreater(signed / 5, F(".0022383288"))

    def test_certificates_and_exposure(self):
        delta = mw.mc.offsets(self.base, self.steps)
        for name, (p, cert) in self.runs.items():
            x, _, value, shares, dual = cert
            self.assertEqual(sum(x), 2)
            self.assertEqual(sum(shares[:9]), 1)
            self.assertEqual(sum(shares[9:]), 1)
            self.assertTrue(all(u > 0 for u in x))
            price = {k: 0 for k in range(len(p.counts))}
            for g, d in zip(p.groups, dual, strict=True):
                if d > 0:
                    price[g] += d
            self.assertTrue(all(v > 0 for v in price.values()))
            signed = [(r[2] * u, r[0]) for u, r in zip(x, p.stars, strict=True)]
            actual = sum(a * F.from_float(float(delta[i])) for a, i in signed)
            inferred = sum(a * int(self.steps[i]) for a, i in signed) / 100000
            self.assertLess(abs(actual - inferred), F(1, 1 << 48))
            if name != "exposure":
                self.assertEqual(inferred, 0)
            else:
                self.assertEqual(inferred * 100000, value)

    def test_shared_anchor_cost(self):
        p, cert = self.runs["anchor"]
        u = np.array([r[2] * float(x) for r, x in zip(p.stars, cert[0], strict=True)])
        flag = np.asarray(p.groups == 11, float)
        self.assertAlmostEqual(float(cert[2]), -u @ flag, places=14)
        self.assertEqual(int(sum(flag)), 443)
        ordered = sorted(x for x, g in zip(cert[0], p.groups, strict=True) if g == 11)
        self.assertEqual(ordered.count(cert[2] / (20 * 443)), 438)
        self.assertEqual(ordered.count(F(1, 30)), 4)
        self.assertEqual(sum(ordered[-5:]) / cert[2], 1 - F(438, 20 * 443))
        self.assertTrue(0.005645 < abs(u @ flag) * 0.032391 < 0.005646)
        self.assertGreater(abs(u @ flag) * 0.032391, 0.000999817)

    def test_released_principal_covariance(self):
        for name, sd in zip(
            mw.CASES, [0.149887798, 0.180241978, 0.144314814], strict=True
        ):
            p, cert = self.runs[name]
            indices = [r[0] for r in p.stars]
            weights = np.array(
                [float(w) * r[2] for r, w in zip(p.stars, cert[0], strict=True)]
            )
            expected = np.linalg.norm(
                np.linalg.cholesky(self.v[np.ix_(indices, indices)]).T @ weights
            )
            self.assertAlmostEqual(expected, sd, places=8)
            self.assertAlmostEqual(
                expected, mw.statistics(p, cert[0], self.v)[1], places=13
            )

    def test_bad_dual_or_edited_measurement(self):
        for name, (p, cert) in self.runs.items():
            x, theta, value, _, _ = cert
            t = value if name == "cap" else F(1, 30)
            lam = theta.copy()
            lam[-1] += F(1, 10**20)
            with self.assertRaises(ValueError):
                mw.verify(p, x, lam, t)
            wrong = x.copy()
            wrong[3] += F(1, 10**20)
            with self.assertRaises(ValueError):
                mw.verify(p, wrong, theta, t)
            with tempfile.TemporaryDirectory() as d:
                w = Path(d)
                stem = mw.stage(w, p, cert, False)
                mw.stage(w, p, cert, True)
                (w / (stem + ".plumb")).write_text(
                    "claim bogus: 1==1 by exact_rational"
                )
                with self.assertRaisesRegex(ValueError, "unreviewed"):
                    mw.stage(w, p, cert, True)

    def test_broken_dimension(self):
        p, _ = self.runs["cap"]
        lower, upper = mw.propose(p)
        with self.assertRaisesRegex(ValueError, "invalid basis size"):
            mw.certify(p, lower, lower)
        with self.assertRaisesRegex(ValueError, "unknown objective"):
            mw.program("changed", self.panel, self.steps)


if __name__ == "__main__":
    unittest.main()
