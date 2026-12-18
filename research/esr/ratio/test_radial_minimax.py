"""Test scale elimination, signed bounds and the continuous shape restrictions."""

import unittest
from collections import Counter
from types import SimpleNamespace

import numpy as np

from radial_bounded import DENSE, TARGETS, cap, slopes, subdivide
from radial_evaluate import certify, obstructions, parameters, project, trials
from radial_minimax import WIDTH, Experiment
from radial_named import Prior
from radial_network import inputs, panels
from releases import MODELS
from test_study import OUT, item, table

# isort: split
from physics import bernstein, rates


class RadialFits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.X = Experiment(dict(panels(inputs(OUT)[0]))["all"])
        a = SimpleNamespace(out=OUT)
        cls.fits = trials(a)
        cls.front = obstructions(a)

    def test_every_width(self):
        d = self.fits
        self.assertEqual(len(d), 2128 + len(TARGETS))
        self.assertEqual(len(self.front), 2118 + len(TARGETS))
        self.assertEqual(
            Counter((r["suite"], r["model"]) for r in table("radial_scales")),
            {k: 20 for k in d},
        )
        for (suite, k), r in d.items():
            t = parameters(r)
            width = self.X.compute(MODELS[k], t)[0]
            self.assertAlmostEqual(width, float(r["upper"]), delta=1.0e-7)
            self.assertGreaterEqual(width, float(r["lower"]) - 1.0e-7)
            self.assertLess(
                width - float(r["lower"]), WIDTH + 1.0e-7 if suite == "all" else 0.0005
            )
        self.assertEqual(min(d, key=lambda k: float(d[k]["upper"])), ("all", DENSE[1]))
        self.assertEqual(
            min(TARGETS, key=lambda k: float(d["bounded", k]["upper"])), DENSE[0]
        )
        self.assertEqual(len(table("radial_fit_checks")), 1593)

    def test_direction_and_observation_units(self):
        for k in (
            "cubic",
            "lcdm",
            "stretch",
            "indexpower",
            "fluid",
            "cpl",
            "p1_148",
            DENSE[0],
            DENSE[4],
        ):
            t = parameters(self.fits["all", k])
            m = MODELS[k]
            y = self.X.profile(m, t)
            for q, v in zip(project(self.X, m, t), y, strict=True):
                self.assertEqual(q[0], v[0])
                self.assertAlmostEqual(q[1], v[1], places=10)
                self.assertAlmostEqual(float(q[2]), v[2], places=9)
        r = item("radial_candles", model=DENSE[0], suite="bounded", sample="des_step")
        self.assertAlmostEqual(float(r["dSN"]), 288.226674, places=5)
        self.assertLess(float(r["direct_gap"]), 1.0e-8)
        q = item("radial_candles", model=DENSE[1], suite="all", sample="des")
        self.assertGreater(float(q["direct_gap"]), 0.01)

    def test_signed_obstructions(self):
        for k in ("lcdm", "p1_148", "cubic", *DENSE):
            for phase in ("all", "bounded"):
                if (phase, k) not in self.fits:
                    continue
                m = MODELS[k]
                t = parameters(self.fits[phase, k])
                witnesses = self.front[phase, k]
                n, upper, slack = certify(self.X, m, t, witnesses)
                self.assertGreater(n, 0)
                self.assertLess(upper, 0)
                self.assertGreaterEqual(slack, -1.0e-10)
                invalid = [dict(witnesses[0], weight="-1"), *witnesses[1:]]
                with self.assertRaises(ValueError):
                    certify(self.X, m, t, invalid)

    def test_subdivision_including_continuation(self):
        rng = np.random.default_rng(822)
        for n in (1, 3, 12):
            U = 1.124
            q = rng.uniform(0.4, 2.0, n + 1)
            T = subdivide(n, U, 16).reshape(16, n + 1, n + 1)
            for j, V in enumerate(T):
                u = np.linspace(0, 1, 23)
                np.testing.assert_allclose(
                    bernstein(u, n) @ (V @ q),
                    bernstein((u + j) * U / 16, n) @ q,
                    atol=1.0e-12,
                )

    def test_whole_interval_slope(self):
        z = np.linspace(0.0, 2.81, 17003)
        for k in TARGETS:
            m = MODELS[k]
            t = parameters(self.fits["bounded", k])
            pieces = int(self.front["bounded", k][0]["parts"])
            rhs = slopes(m, pieces, True) @ np.r_[1.0, t[1:]]
            self.assertGreaterEqual(rhs.min(), -1.0e-10)
            v = rates(m, t, z)
            slope = 1.5 * v[:, 1] / v[:, 0]
            self.assertGreaterEqual(slope.min(), 0.0)
            self.assertLessEqual(slope.max(), 2.0)

    def test_atom_secant_error(self):
        t = np.linspace(0, np.log(3.81), 8 * 201 + 1)
        for k in DENSE[6:]:
            m = MODELS[k]
            true = cap(m, 8 * 201, False)
            controls = cap(m, 8, True)
            for j, c in enumerate(controls.T):
                self.assertGreaterEqual(
                    np.min(true[:, j] - np.interp(t, t[::201], c)), -2e-10
                )

    def test_nonlinear_prior_cannot_exclude_its_own_upper_witness(self):
        for r in table("radial_prior"):
            k = r["model"]
            t = parameters(self.fits["all", k])
            m = MODELS[k]
            upper = Prior(self.X, m, float(r["upper"]) + 1.0e-6)
            shape = t[-len(upper.low) :]
            self.assertTrue(upper.possible(upper.low, upper.high))
            self.assertTrue(upper.possible(shape, shape))
            self.assertEqual(r["excluded"], "1")
            self.assertLess(float(r["tested"]), float(r["upper"]))


if __name__ == "__main__":
    unittest.main()
