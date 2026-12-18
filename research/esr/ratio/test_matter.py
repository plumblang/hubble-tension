"""Growth, scalar signs, data sensitivity and completeness regressions."""

import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import quad

from growth_intersection import IDS, Z
from matter_limit import GRID, mass, terms, trajectory
from matter_modes import prediction, regular_mode
from matter_refit import guard
from pair_refit import BEGIN, cap, prior
from regular import regular
from releases import Library
from shear_degeneracy import Orbit, beta
from test_study import CACHE, STD, item, table
from tracers import wiggle_cov


def value(case="free", metric="des_step", law="nominal"):
    return item("matter_refit", law=law, branch=case, metric=metric)


class Completion(unittest.TestCase):
    def test_canonical_bound(self):
        z = np.linspace(0, 2.81, 1001)
        for side in ("low", "high"):
            t = item("projective_pair", case="both", side=side)
            x = np.array([float(t[k]) for k in ("h", "omega", "b")])
            K = cap(x, z)
            self.assertLessEqual(max(K), x[1])
            self.assertGreater(np.min(K), 0.27566 if side == "high" else 0.30069)
            self.assertLess(np.min(K), 0.27567 if side == "high" else 0.30070)
        for w in np.linspace(0.05, 0.95, 101):
            x = np.r_[70.0, w, beta(w, 0.64)]
            if w <= 0.65:
                self.assertLess(np.min(cap(x, np.array([0.7, 2.81]))), 0.30)
            else:
                r, I = Orbit.evaluate(np.array([2.33]), x)
                self.assertLess(I[0] / r[0], 4.434)

    def test_initial_comparison(self):
        for p in table("pair_initial"):
            d = float(p["dust"])
            x = np.array([float(p[k]) for k in ("h", "omega", "b")])
            u = d * 3.81**3 * Orbit.evaluate(np.array([2.81]), x)[0][0] ** 2
            self.assertAlmostEqual(u, float(p["fraction"]), places=8)
            f = prior(np.r_[x, 30.0, 0.0, 0.88], d)[0]
            D, V = regular(u, 0)
            self.assertAlmostEqual(f, V / D, places=9)
            self.assertTrue(float(p["lower"]) < f < float(p["upper"]))
        q = table("pair_regular")
        self.assertEqual(len(q), 36)
        for r in q:
            self.assertLessEqual(float(r["lower"]), float(r["upper"]) + 1e-7)
            self.assertEqual(r["result"] == "inside", float(r["upper"]) < 1)
            self.assertEqual(r["result"] == "inside", float(r["lower"]) < 1)
            if r["need"]:
                self.assertLessEqual(float(r["need"]), float(r["ceiling"]) + 1e-9)
        first = [
            r["result"]
            for r in q
            if r["stage"] == "point" and r["side"] == "low" and r["law"] == "dust025"
        ]
        self.assertEqual(first, ["inside", "conflict", "conflict", "inside"])

    def test_repair(self):
        for stage, ok in [("pair", 4), ("tail", 2)]:
            self.assertEqual(len(table(stage + "_search")), 6)
            self.assertEqual(len(table(stage + "_repair")), ok)
            constraints = table(stage + "_gates")
            self.assertEqual(len(constraints), (187 + int(stage == "tail")) * ok)
            self.assertGreater(min(float(q["slack"]) for q in constraints), 2.5e-6)
            for r in table(stage + "_repair"):
                self.assertAlmostEqual(
                    float(r["R"]),
                    float(item("projective_pair", case="both", side=r["side"])["R"]),
                    places=8,
                )
                self.assertGreater(float(r["cap"]), float(r["dust"]))

    def test_scalar_limit(self):
        for r in table("matter_limit"):
            w, b, d = (float(r[k]) for k in ("omega", "b", "dust"))
            h = quad(lambda u, w=w: 2 / np.sqrt(w + (1 - w) * u**6), 0, 1)[0]
            self.assertAlmostEqual(h, float(r["I_infty"]), places=8)
            self.assertAlmostEqual(d, w * (1 + b * h) ** 4, places=9)
            if b < 0:
                u = np.geomspace(1.0e-6, 1.0, 500)
                B, C, _, L = terms(w, b, u)
                self.assertGreater(np.min(C - d), 0.0)
                self.assertTrue(np.all(B > C))
                self.assertGreater(min(L), 0.9)
                self.assertAlmostEqual(
                    (C[0] - B[0]) / (B[0] - mass(w, b)), -1 / 6, places=5
                )
                z = 1 / u**2 - 1
                j = z < 2.81
                self.assertLess(max(abs(C[j] - cap([70.0, w, b], z[j]))), 1e-10)

    def test_modes(self):
        self.assertEqual(BEGIN, -np.log1p(2.81))
        for r in table("matter_refit"):
            w, b, d = (float(r[k]) for k in ("omega", "b", "dust"))
            self.assertAlmostEqual(d, mass(w, b), places=9)
            self.assertGreater(guard([70.0, w, b]), 0)
            self.assertLess(float(r["residual"]), 1e-8)
            self.assertLess(
                max(abs(regular_mode(w, b, n=58) - regular_mode(w, b))), 1e-9
            )
        for w, b in [(0.275, -0.09), (0.54, -0.11), (0.95, -0.25), (0.32, 0)]:
            d = mass(w, b)
            path = trajectory(w, b, d)
            self.assertLess(
                max(abs(path[np.searchsorted(GRID, Z), 2] - regular_mode(w, b))), 1e-9
            )
            if b == 0:
                v = np.array([regular(w, z)[1] for z in Z]) / regular(w, 0)[0]
                self.assertLess(max(abs(v - regular_mode(w, 0))), 1e-10)

    @unittest.skipUnless(CACHE, "requires survey data")
    def test_refit_gradients(self):
        lib = Library(STD)
        obs = {k: lib.block(v) for k, v in IDS.items()}
        wig = wiggle_cov(SimpleNamespace(std=STD, cache=Path(CACHE), offline=True))
        x = np.array([68.0, 0.337, -0.022, 29.6, 0.833])
        step = 3.0e-6
        for law in ("nominal", "linear"):

            def cost(v, law=law):
                return prediction(obs, wig, v, law)

            J = cost(x)[1]
            num = np.stack(
                [
                    (cost(x + e * step)[0] - cost(x - e * step)[0]) / (2 * step)
                    for e in np.eye(5)
                ],
                axis=1,
            )
            np.testing.assert_allclose(J, num, atol=3.0e-6, rtol=1.0e-6)

    def test_switches(self):
        for r in table("matter_shared"):
            self.assertEqual(
                r["result"] == "inside",
                r["rule"] != "nominal" or r["history"] == "high",
            )
        for r in table("matter_panels"):
            self.assertEqual(
                int(r["within"]), int(float(r["boss_cost"]) <= float(r["cut"]))
            )
            if r["predictive_cost"]:
                self.assertLessEqual(
                    float(r["predictive_cost"]), float(r["boss_cost"]) + 1.0e-9
                )
        r = item("matter_panels", history="high", data="said")
        self.assertGreater(float(r["boss_cost"]), float(r["cut"]))
        self.assertLess(float(r["predictive_cost"]), float(r["cut"]))
        s = [
            r["data"]
            for r in table("matter_variants")
            if r["rule"] == "nominal"
            and r["history"] == "high"
            and r["result"] == "conflict"
        ]
        self.assertEqual(s, ["stiskalek_6df_quadratic"])

    def test_refit_replays(self):
        self.assertEqual(len(table("matter_refit_checks")), 352)
        checks = table("matter_native")
        self.assertEqual(len(checks), 132)
        self.assertEqual(set(Counter(r["point"] for r in checks).values()), {3})
        self.assertEqual(len({r["project"] for r in checks}), 12)
        for r in checks:
            self.assertRegex(r["body_sha256"], "^[0-9a-f]{64}$")

    def test_common_witness(self):
        self.assertEqual(len(table("matter_refit")), 44)
        self.assertEqual(len(table("matter_attempts")), 532)
        gates = table("matter_gates")
        self.assertEqual(
            Counter(
                Counter((r["law"], r["branch"], r["metric"]) for r in gates).values()
            ),
            {188: 44},
        )
        for r in table("matter_refit"):
            key = {k: r[k] for k in ("law", "branch", "metric")}
            test = [g for g in gates if all(g[k] == v for k, v in key.items())]
            self.assertGreater(min(float(g["slack"]) for g in test[:-6]), 2.5e-6)
            self.assertEqual(
                r["inside"] == "1", min(float(g["slack"]) for g in test) > 0
            )
            if r["branch"] in ("low", "high"):
                self.assertAlmostEqual(
                    float(r["R"]),
                    float(item("projective_pair", case="both", side=r["branch"])["R"]),
                    places=8,
                )
        for law, survives in [
            ("nominal", False),
            ("wide", True),
            ("linear", True),
            ("quadratic", False),
        ]:
            self.assertEqual(value("lcdm", "minimax", law)["inside"] == "1", survives)
        for law, penalty in [
            ("nominal", 6.31162),
            ("linear", 1.02744),
            ("wide", 0.00367),
        ]:
            q = float(value("low", law=law)["offset"]) - float(value(law=law)["offset"])
            self.assertAlmostEqual(q, penalty, places=4)
