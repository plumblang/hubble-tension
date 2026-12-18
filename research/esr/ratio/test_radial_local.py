"""Small checks of the local density example, including a failed growing branch."""

import unittest
from fractions import Fraction as Q
from types import SimpleNamespace

import numpy as np

from radial_local_modes import background
from radial_local_proof import curves
from radial_local_test import allowed, columns, signs
from radial_spline import Local, Z
from test_study import OUT, item, table


class Spline(unittest.TestCase):
    def test_constant_residual_derivative(self):
        for mesh in ("z", "log"):
            m = Local(0.3, 12, mesh)
            t = np.r_[68.0, np.ones(m.n) * 0.4]
            z = np.unique(np.r_[np.linspace(0, Z, 128), m.edges])
            r, chi, jr, jc = m.operator(z)(t)
            self.assertEqual(chi[0], 0)
            self.assertTrue(min(np.diff(chi)) > 0)
            np.testing.assert_allclose(
                r**-2, 0.7 + 0.3 * (1 + z) ** 3 + 0.4 * z, rtol=1e-14
            )
            np.testing.assert_allclose(m.kinetic(z, t), 0.4, atol=2e-15)
            self.assertFalse(jr[:, 0].any() or jc[:, 0].any())
            for i in (1, 5, m.n):
                h = np.eye(len(t))[i] * 1e-5
                delta = [
                    (u - v) / 2e-5
                    for u, v in zip(
                        m.evaluate(z, t + h), m.evaluate(z, t - h), strict=True
                    )
                ]
                np.testing.assert_allclose(delta[0], jr[:, i], atol=3e-11)
                np.testing.assert_allclose(delta[1], jc[:, i], atol=3e-11)
            with self.assertRaises(ValueError):
                m.operator([-0.1])
            with self.assertRaises(ValueError):
                m.operator([Z + 0.1])

    def test_profile(self):
        active = []
        for r, m, v in curves(SimpleNamespace(out=OUT)):
            self.assertLess(float(r["training"]), 3.84)
            self.assertLess(float(r["raw_sn"]), 1e-7)
            t = np.asarray(v[:-1], float)
            t[0] = 1
            self.assertGreater(min(m.L @ t), 4.9e-6)
            self.assertGreater(min(m.V @ t), 4.9e-6)
            self.assertGreaterEqual(min(t[1:]), 9.99e-6)
            lo, hi = m.radial([0.7, 1.5])(t)[0]
            self.assertAlmostEqual(hi / lo, float(r["R"]), places=8)
            if r["scope"] == "joint":
                self.assertEqual(r["compatible"], "1")
                if float(r["width"]) <= 1.34:
                    active.append(r["id"])
        self.assertEqual(active, ["9", "11", "17", "19", "21", "33"])
        self.assertEqual(
            [r["id"] for r, _ in background(SimpleNamespace(out=OUT))], active
        )
        self.assertEqual(len(table("radial_local_checks")), 489)

    def test_growing_sign(self):
        def data(a):
            return np.vectorize(Q)(a)

        self.assertIsNone(allowed(data([[-2, 1], [2, -1]]), 0, None)[0])
        self.assertEqual(allowed(data([[-2, 1], [3, -1]]), 0, None)[0], Q(5, 2))
        outcomes = list(signs(columns(OUT)))
        self.assertEqual(len(outcomes), 192)
        for i, k, p, n, t, *_ in outcomes:
            r = item("radial_local_sign", id=i, k=k, premise=p, initial=n)
            self.assertEqual(r["result"], "conflict" if t is None else "possible")
        a = item("radial_local_columns", id="33", z="0", k="0.03")
        self.assertLess(float(a["D_d"]), -1500)
        self.assertLess(float(a["D_f"]), -35000)
        self.assertEqual(
            item(
                "radial_local_sign",
                id="33",
                k="0.03",
                premise="phase",
                initial="nonnegative",
            )["result"],
            "conflict",
        )
        self.assertTrue(
            all(r["result"] == "inside" for r in table("radial_smooth_common"))
        )
        self.assertLess(
            max(float(r["formulation_gap"]) for r in table("radial_local_modes")),
            1.0e-5,
        )
        self.assertEqual(len(table("radial_phase_checks")), 456)
