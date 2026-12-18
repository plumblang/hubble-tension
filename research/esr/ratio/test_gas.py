"""Recheck the cluster releases, data links and the deliberately separate likelihoods."""

import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.optimize import minimize_scalar

from gas_data import distances, gas, pressure
from gas_distance import CONVENTIONS, fit_d
from gas_fraction import CENTER, Model, observables
from gas_motion import anchors, corrected, inputs, velocity
from gas_names import match
from gas_pair import TREATMENTS, pairs
from gas_refit import FAMILY, MODES, profile_gradient
from joint import MixedPool
from releases import MODELS
from test_study import CACHE, OUT, item, table


class Results(unittest.TestCase):
    def test_associations(self):
        sources = table("gas_sources")
        self.assertEqual(len(sources), 67)
        self.assertEqual(len({q["url"] for q in sources}), 67)
        self.assertEqual(
            Counter(int(q["n"]) for q in table("gas_overlap")), {3: 5, 2: 9, 1: 63}
        )
        rows = table("gas_names")
        self.assertEqual(len(rows), 44)
        link = {q["cluster"]: q["same_numbers"] for q in rows}
        self.assertTrue(all(link[v] == k for k, v in link.items()))
        changed = [q for q in rows if q["different"] == "1"]
        self.assertEqual(len(changed), 6)
        self.assertEqual(sum(int(x["wan"]) for x in changed), 3)
        self.assertTrue(all(float(x["max_round_units"]) <= 1.000001 for x in rows))
        for q in table("gas_earlier"):
            for a, b, c in [
                ("mass_old", "figure_m", "printed_m"),
                ("profile", "figure_f", "printed_f"),
            ]:
                x, y, z = (float(q[i]) for i in [a, b, c])
                self.assertLess(abs(x - y), abs(x - z))
        self.assertEqual(len(table("gas_earlier")), 6)
        self.assertEqual(
            [q["cluster"] for q in table("gas_profile") if not q["f2500"]],
            ["spt2215-3537"],
        )

    def test_calibration(self):
        self.assertEqual(len(table("gas_convolution")), 140)
        self.assertLess(max(float(q["gap"]) for q in table("gas_convolution")), 1e-8)
        for rule, mode in [
            ("full", 68.50294),
            ("clean", 65.60492),
            ("fixed", 72.17592),
            ("zero", 83.91088),
        ]:

            def case(n, rule=rule):
                return item("gas_posterior", rule=rule, order=n, floor="0.001")

            p, q = case("16"), case("24")
            self.assertAlmostEqual(float(q["mode"]), mode, places=4)
            for k in (
                "shortest_lower",
                "mode",
                "median",
                "shortest_upper",
                "mean_scatter",
            ):
                self.assertLess(abs(float(p[k]) - float(q[k])), 0.0002)
        self.assertLess(max(float(q["gap"]) for q in table("gas_wan_check")), 1e-7)
        for q in table("gas_inversion"):
            err = abs(float(q["from_R"]) / float(q["listed"]) - 1)
            self.assertLess(err, 0.019)
            if q["bT"] == "0.09":
                self.assertGreater(err, 0.012)
            else:
                self.assertLess(err, 0.001)
        for key, h in [
            ("hydro", 76.34226),
            ("cut", 77.01645),
            ("isothermal", 73.05590),
        ]:
            q = item("gas_benchmark", plasma=key, errors="table_split")
            self.assertAlmostEqual(float(q["h"]), h, places=4)
            self.assertGreater(float(q["delta_chi"]), 3.0)

    def test_conditional_errors(self):
        self.assertEqual(len(table("gas_pairs")), 14 * len(TREATMENTS))
        for name in TREATMENTS:
            q = item("gas_contrast", case=name, errors="paired", rho="0", intrinsic="0")
            z = item("gas_contrast", case=name, errors="any")
            terms = [float(p["term"]) for p in table("gas_pairs") if p["case"] == name]
            self.assertAlmostEqual(np.exp(sum(terms)), float(q["estimate"]), places=7)
            self.assertLess(float(z["lower"]), float(q["lower"]))
            self.assertGreater(float(z["upper"]), float(q["upper"]))
        for t in table("gas_simulation"):
            self.assertLess(float(t["max_gap"]), 0.01)
        q = item(
            "gas_contrast", case="numeric", errors="paired", rho="0", intrinsic="0"
        )
        self.assertAlmostEqual(float(q["estimate"]), 0.84970478, places=6)
        self.assertAlmostEqual(float(q["lower"]), 0.284048, places=5)
        self.assertAlmostEqual(float(q["upper"]), 2.273894, places=5)
        self.assertLess(
            max(float(p["precision"] or 0.0) for p in table("gas_contrast")), 1e-5
        )

    def test_all_points(self):
        keys = {(r["stage"], r["sample"], r["model"]) for r in table("gas_ratios")}
        self.assertEqual(len(keys), 5298)
        for name, size in [("gas_scan", 3), ("gas_wan_scan", 5), ("gas_sze", 9)]:
            cases = Counter(
                (r["stage"], r["sample"], r["model"])
                for r in table(name)
                if r["stage"] != "benchmark"
            )
            self.assertEqual(set(cases), keys)
            self.assertEqual(set(cases.values()), {size})
        r = table("gas_screen")
        self.assertEqual(len(r), 426)
        for case, n, l in [("des", 167, 167), ("des_step", 173, 171)]:
            t = [y for y in r if y["sample"] == case and y["competitive"] == "1"]
            self.assertEqual(len(t), n)
            self.assertEqual(sum(int(y["together"]) for y in t), l)
            self.assertTrue(all(y["above"] in ("", "flex") for y in t))
        self.assertEqual(len(table("gas_gates")), 2248)
        self.assertGreater(min(float(p["slack"]) for p in table("gas_gates")), 2.5e-6)
        self.assertEqual(len(table("gas_attempts")), 72)
        self.assertEqual(len(table("gas_control")), 396)
        self.assertEqual(len(table("gas_refit")), 12)
        self.assertEqual(len(table("gas_removal")), 792)

    def test_refits_and_motion(self):
        for model, delta, shift in [
            ("b2_04_13", 5.4289435, -70.06236),
            ("b2_05_124", 4.5603889, -38.06441),
        ]:
            q = item(
                "gas_motion", model=model, stage="refit", mode="flex", anchor="release"
            )
            self.assertAlmostEqual(float(q["delta"]), delta, places=5)
            omit = item("gas_removal", model=model, mode="flex", key="perseus")
            self.assertLess(float(omit["delta"]), 2.0)
            root = item("gas_limits", model=model, stage="earlier")
            self.assertAlmostEqual(float(root["effective_v"]), shift, places=4)
        for r in table("gas_limits"):
            z, v = float(r["z"]), float(r["effective_v"])
            self.assertAlmostEqual(z, corrected(0.0179, v), places=10)
            self.assertAlmostEqual(velocity(0.0179, z), v, places=4)
        for r in table("gas_velocity_band"):
            self.assertLessEqual(
                float(r["min_delta"]), float(r["profiled_delta"]) + 1.0e-7
            )
            self.assertLessEqual(
                float(r["profiled_delta"]), float(r["max_delta"]) + 1.0e-7
            )
        for model in FAMILY:
            for mode in MODES:
                rows = table("gas_residuals")
                delta = sum(
                    float(q["delta"])
                    for q in rows
                    if q["model"] == model and q["mode"] == mode
                )
                r = item(
                    "gas_motion",
                    stage="earlier",
                    model=model,
                    mode=mode,
                    anchor="release",
                )
                self.assertLess(abs(delta - float(r["delta"])), 0.01)

    def test_receipts(self):
        self.assertEqual(len(table("gas_checks")), 64)
        self.assertEqual(len(table("gas_profile_checks")), 33)
        native = table("gas_native")
        self.assertEqual(len(native), 36)
        self.assertEqual(len({x["point"] for x in native}), 12)
        self.assertEqual(len({x["project"] for x in native}), 3)


@unittest.skipUnless(CACHE, "Set RATIO_CACHE to check original cluster data")
class Linked(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = SimpleNamespace(out=OUT, cache=Path(CACHE), offline=True)
        cls.g = gas(cls.a)
        cls.t = inputs(cls.a)["earlier"]

    def test_joins_and_redshifts(self):
        d = distances(self.a)
        p = pressure(self.a)
        self.assertEqual([len(o.z) for o in [self.g, p, d]], [44, 14, 38])
        self.assertEqual(len(set(p.names) & set(d.names)), 5)
        self.assertTrue(set(p.names) <= set(self.g.names))
        self.assertEqual(anchors(self.a)["all_cmb"], (0.0172, 0.0002))
        m = match(self.a)
        self.assertEqual(
            set(m.changed()) & set(p.names),
            {"macs1532.8+3021", "pks0745", "rxj2129.6+0005"},
        )
        self.assertEqual(len(m.changed()), 6)

    def test_pressure_cancels(self):
        q = pairs(self.a)
        for case in TREATMENTS:
            _, _, w, rf, rp, y, e, k = q.components(case)
            d = np.arange(len(w)) * 0.025
            estimate = (rf + (e - 1.5) * d - k * (rp - 0.5 * d)) / e + np.log(q.hr / 70)
            self.assertAlmostEqual(w @ estimate, w @ y, places=12)
            self.assertAlmostEqual(w @ (y + 1.53), w @ y, places=12)

    def test_gradient(self):
        g = self.g
        t = self.t["b2_04_13"]
        m = MODELS["b2_04_13"]
        model = Model(g, *observables(m, t, g.z))
        x = CENTER + np.array([0.03, 0.01, 0.02, 0.04, -0.03, 0.005])
        _, j = model.evaluate(x)
        h = 1.0e-6
        fd = np.array(
            [
                (model.evaluate(x + h * e)[0].cost - model.evaluate(x - h * e)[0].cost)
                / (2 * h)
                for e in np.eye(6)
            ]
        )
        np.testing.assert_allclose(j, fd, rtol=1e-6, atol=1e-6)
        grid = MixedPool(g.z).at(m)
        c, grad = profile_gradient(g, m, grid, t)
        h = 2.0e-5

        def fun(v):
            return Model(g, *observables(m, v, g.z)).profile("flex").cost

        fd = np.array(
            [(fun(t + h * e) - fun(t - h * e)) / (2 * h) for e in np.eye(len(t))]
        )
        np.testing.assert_allclose(grad, fd, rtol=1.0e-5, atol=1.0e-5)
        self.assertAlmostEqual(fun(np.r_[85.0, t[1:]]), c, places=8)
        self.assertEqual(grad[0], 0)

    def test_sze_profile(self):
        d = distances(self.a)
        model = MODELS["lcdm"]
        D = observables(model, [70.0, 0.3], d.z)[1]
        for k, Y in d.values.items():
            for name, (symmetric, extra, box) in CONVENTIONS.items():
                scale, q, _ = fit_d(D[None, :], Y, name)

                def score(v, Y=Y, symmetric=symmetric, extra=extra, box=box):
                    center, lo, hi = Y.T
                    if symmetric:
                        lo = hi = (lo + hi) / 2
                    r = v * D - center
                    sigma = np.where(r > 0, hi, lo)
                    return np.sum(
                        np.maximum(0.0, abs(r) - box * center) ** 2
                        / (sigma**2 + extra * center**2)
                    )

                optimum = minimize_scalar(score, bracket=(0.8, 1.0))
                self.assertAlmostEqual(optimum.fun, q[0], places=9, msg=k)
                self.assertAlmostEqual(optimum.x, scale[0], places=6, msg=k)
