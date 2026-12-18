"""Shared radial scale, coefficient-wide bounds and single-mode controls."""

import unittest
from collections import Counter
from itertools import pairwise
from types import SimpleNamespace

import numpy as np

from continuation import radial
from gas_refit import LIMIT
from radial_evaluate import parameters
from radial_gate import Gates, tangent
from radial_growth import histories
from radial_joint import FLOOR_BAND, Peaks, response
from radial_minimax import Experiment
from radial_network import inputs, panels
from radial_scalar import Field
from radial_training import DIVIDE, LinearRanges, polytope
from radial_transfer import CONES, K, project
from releases import MODELS
from test_study import OUT, item, table

# isort: split
from disk_refit import CUT


def differential(test, x, d):
    step = 1e-6
    f, J = test(x)
    plus = test(x + step * d)[0]
    minus = test(x - step * d)[0]
    np.testing.assert_allclose((plus + minus) / 2, f, atol=2e-8)
    np.testing.assert_allclose((plus - minus) / (2 * step), J @ d, rtol=5e-6, atol=1e-6)


class Radial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rates = Experiment(dict(panels(inputs(OUT)[0]))["all"])
        cls.args = SimpleNamespace(out=OUT)

    def test_radial_objective(self):
        x = self.rates
        for k in ("lcdm", "cpl", "b4_12_123456789abc", "p1_148"):
            m = MODELS[k]
            for mode in ("free", "linked"):
                r = item(
                    "radial_joint", slope="0", sample="des_step", mode=mode, model=k
                )
                point = np.r_[parameters(r), float(r["A"])]
                shape = response(x, m)
                radial_test = Peaks(x, mode)
                a = radial_test.values(point, shape)
                b = radial_test.values(point, shape, True)
                self.assertAlmostEqual(max(a[0]), max(b[0]), places=10)
                self.assertAlmostEqual(
                    max(a[0]), radial_test.direct(m, point)[0], places=8
                )
                self.assertAlmostEqual(max(a[0]), float(r["width"]), places=8)
                differential(
                    lambda v, test=radial_test, fn=shape: test.values(v, fn),
                    point,
                    np.cos(np.arange(len(point))),
                )

    def test_joint_ledger(self):
        for key, size in [("joint", 664), ("extreme", 12), ("scalar", 12)]:
            points = table("radial_" + key)
            self.assertEqual(len(points), size)
            for r, c in zip(points, table("radial_" + key + "_terms"), strict=True):
                self.assertEqual((r["sample"], r["model"]), (c["sample"], c["model"]))
                self.assertAlmostEqual(
                    max(float(v) for k, v in list(c.items())[-17:]),
                    float(r["max_cluster"]),
                    places=8,
                )
                self.assertLess(float(r["max_cluster"]), LIMIT)
                self.assertLess(float(r["training"]), LIMIT)
                self.assertLess(float(r["flow"]), CUT)
                self.assertGreater(float(r["margin"]), 0)
                self.assertLess(float(r["direct_gap"]), 1e-8)
                if r.get("slope") != "0":
                    self.assertGreaterEqual(float(r["min_s"]), 0)
                    self.assertLessEqual(float(r["max_s"]), 2)
                self.assertAlmostEqual(
                    float(r["dSN"]) + float(r["dCC"]), float(r["training"]), places=7
                )
        low, high = (float(r["R"]) for r in table("radial_floor"))
        for r in table("radial_extreme"):
            self.assertTrue(low < float(r["R"]) < high)
            self.assertLess(float(r["width"]), FLOOR_BAND)
        self.assertEqual(len(table("radial_shared_checks")), 3808)
        self.assertEqual(len(table("radial_shared_native")), 72)
        self.assertEqual(len(table("radial_repaired_native")), 36)

    def test_field_and_tangent(self):
        g = Gates(self.args)
        for r in table("radial_scalar"):
            m = MODELS[r["model"]]
            d = float(r["dust"])
            t = parameters(r)
            field = Field(m, d, t)
            self.assertGreater(min(field(t)[0]), 0)
            differential(field, t, np.sin(np.arange(len(t))))
            g.configure(m, d, float(r["width"]) + 1e-5)
            p = polytope(g, m)
            q = m.coefficients(t)
            self.assertGreater(min(p.L @ (float(r["A"]) * q) - p.b), -1e-8)
            exact = tangent(m, g.z, g.P @ q, d) @ q
            self.assertGreater(min(exact), 0)
            self.assertTrue(
                np.all(tangent(m, g.z, np.ones_like(g.z), d) @ q >= exact - 1e-12)
            )
        self.assertEqual(len(table("radial_capacity")), 18)
        self.assertLess(
            max(float(v["kinetic"]) for v in table("radial_capacity")), 0.162
        )
        self.assertEqual(len(table("radial_scalar_checks")), 2268)
        with self.assertRaises(ValueError):
            Field(MODELS["b5_12_123456789abc"], 0.25, None)

    def test_whole_fit_projection(self):
        # Signed cost coefficients and deliberately infeasible supports.
        p = LinearRanges(
            np.array([[1.0, 1.0], [-1.0, 1.0], [0.0, -1.0]]), np.array([4.0, 0.0, -3.0])
        )
        a, b = p.limits(np.eye(2))
        np.testing.assert_allclose(a, [1, 2], atol=2e-7)
        np.testing.assert_allclose(b, [3, 3], atol=2e-7)
        with self.assertRaises(ValueError):
            p.limits(-np.eye(2))
        cases = table("radial_training")
        self.assertEqual(len(cases), 72)
        for s in ("des", "des_step"):
            rows = [r for r in cases if r["sample"] == s and r["phase"] == "split"]
            self.assertEqual(
                [(float(r["lo_A"]), float(r["hi_A"])) for r in rows],
                list(pairwise(DIVIDE)),
            )
            self.assertGreater(min(float(r["gap"]) for r in rows), 0.11)
            for r in cases:
                self.assertLessEqual(float(r["lower"]), float(r["optimum"]) + 1e-4)
                if r["phase"] == "control":
                    self.assertEqual(r["excluded"], "0")
                if r["dust"] == "0.3" and r["phase"] == "floor":
                    self.assertGreater(float(r["gap"]), 23.75)
        self.assertEqual(len(table("radial_training_checks")), 987)
        controls = table("radial_training_controls")
        self.assertEqual(len(controls), 18)
        self.assertLess(max(float(z["discrepancy"]) for z in controls), 1e-6)

    def test_field_derivatives(self):
        grid = np.linspace(-1.2, -0.01, 49)
        for _, k, _, bg in histories(self.args):
            if k == "lcdm":
                continue
            F = bg.derivatives(grid, None)
            h = 2e-5
            y = np.array([bg.derivatives(grid + i * h, None) for i in (-2, -1, 1, 2)])
            analytic = (y[0] - 8 * y[1] + 8 * y[2] - y[3]) / (12 * h)
            np.testing.assert_allclose(analytic[:-1], F[1:], rtol=1e-6, atol=1e-7)
            inv = radial(bg.r.model, bg.r.theta, np.expm1(-grid))
            np.testing.assert_allclose(F[0] * inv**2, 1, rtol=1e-11)

    def test_modes(self):
        self.assertEqual(len(table("radial_growth_checks")), 126)
        self.assertEqual(len(table("radial_transfer_checks")), 150)
        rows = table("radial_transfer")
        self.assertEqual(len(rows), 12 * 3 * len(K))
        self.assertLess(max(float(r["error"]) for r in rows), 1e-6)
        self.assertGreater(max(float(r["coarse"]) for r in rows), 1e-4)
        self.assertLess(
            max(float(r["cross_check"]) for r in rows if r["cross_check"]), 1e-8
        )
        self.assertLess(
            max(abs(float(r["change_test"])) for r in rows if float(r["k"]) >= 0.03),
            0.001,
        )
        fits = table("radial_transfer_common")
        self.assertEqual(Counter(r["choice"] for r in fits), dict.fromkeys(CONES, 50))
        passes = Counter(
            r["stage"]
            for r in fits
            if r["choice"] == "regular" and r["result"] == "inside"
        )
        self.assertEqual(passes, {"mode0": 7, "mode10": 5, "mode30": 7, "mode100": 7})
        for r in fits:
            self.assertLess(float(r["upper"]) - float(r["lower"]), 2e-5)
            self.assertEqual(r["result"] == "inside", float(r["upper"]) < 1)
            self.assertEqual(r["result"] == "conflict", float(r["lower"]) > 1)
        with self.assertRaises(ValueError):
            project(np.array([1, -2]), np.eye(2), 1)
