"""Regression and completeness tests for the extended observational coverage."""

import unittest
from collections import Counter
from itertools import pairwise

import numpy as np

from releases import MODELS
from test_study import item, table
from time_envelopes import Box
from window_recovery import observable, target


class Panels(unittest.TestCase):
    def test_additional_pins(self):
        for name, count in [("high", 9), ("local", 10), ("pv", 19)]:
            rows = table(name + "_sources")
            self.assertEqual(len(rows), count)
            self.assertEqual(len({r["url"] for r in rows}), count)
            for r in rows:
                self.assertGreater(int(r["bytes"]), 0)
                self.assertRegex(r["sha256"], "^[a-f0-9]{64}$")

    def test_full_ledger_and_fixed_points(self):
        frozen = table("menu_frozen")
        self.assertEqual(len(frozen), 4256)
        self.assertEqual(
            Counter(r["result"] for r in table("rate_decisions")),
            {
                "witness": 38,
                "excluded_forest": 16,
                "absent_on_profiles": 12,
                "excluded_numerically": 6,
            },
        )
        refit = table("menu_refit")
        self.assertEqual(len(refit), 4256)
        self.assertEqual({r["model"] for r in refit}, set(MODELS))

        def keep(data, k, v, s):
            return {r["model"] for r in data if r[k] == v and r["sample"] == s}

        def common(data, k, v):
            return keep(data, k, v, "des") & keep(data, k, v, "des_step")

        self.assertEqual(
            common(frozen, "geometry51", "witness"), {"b2_10_a", "b2_12_c"}
        )
        self.assertFalse(common(frozen, "result", "within"))
        self.assertEqual(
            [len(keep(frozen, "result", "within", s)) for s in ["des", "des_step"]],
            [1, 44],
        )
        by_model = Counter(r["result"] for r in refit)
        self.assertEqual(
            by_model,
            {"fails_radial": 3002, "open": 752, "fails_des": 4, "witness": 498},
        )
        self.assertEqual(len(common(refit, "result", "witness")), 249)
        self.assertEqual(
            common(refit, "result", "open") | common(refit, "result", "fails_des"),
            {r["model"] for r in table("separation") + table("remainder")},
        )
        self.assertEqual({r["result"] for r in table("remainder")}, {"covered"})
        high = table("high_fit")
        self.assertEqual(len(high), 498)
        self.assertEqual(len(common(high, "fixed_result", "within")), 117)
        self.assertEqual(len(common(high, "result", "within")), 213)
        self.assertEqual(
            common(high, "result", "open"),
            {r["model"] for r in table("high_separation") + table("high_cover")}
            | {"exponential", "indexpower"},
        )
        self.assertEqual({r["result"] for r in table("high_cover")}, {"covered"})
        self.assertEqual(sum(r["fixed_result"] == "nonpositive" for r in high), 11)

    def test_selected_alternative_reductions(self):
        for k in ("exponential", "indexpower"):
            q = item("high_variations", panel="all", model=k, extraction="combined")
            self.assertTrue(1 < float(q["scale_factor"]) < 1.04)
            for e in ("auto", "cross"):
                q = item("high_variations", panel="all", model=k, extraction=e)
                self.assertEqual(q["status"], "witness")
        self.assertEqual(len(table("high_pairs")), 73)
        for s in ["des", "des_step"]:
            rows = [
                r
                for r in table("high_fit")
                if r["sample"] == s and r["result"] == "within"
            ]
            self.assertEqual(min(rows, key=lambda r: float(r["Q"]))["model"], "lcdm")
            self.assertTrue(all(float(r["min_control"]) > 0 for r in rows))

    def test_overlapping_reductions_and_membership(self):
        ztf = [r for r in table("local_members") if r["catalogue"] == "ztf"]
        self.assertEqual(len(ztf), 3628)
        primary = [r for r in ztf if r["primary"] == "1"]
        self.assertEqual(len(primary), 617)
        self.assertFalse(
            any(r["possible_overlap"] or r["missing_flux"] == "1" for r in primary)
        )
        self.assertEqual(len({r["object"] for r in primary}), len(primary))
        self.assertEqual(len(table("local_light")), 28 * 448)
        self.assertEqual(len(table("local_repair")), 42)
        self.assertEqual(len(table("local_summary")), 498)
        self.assertEqual(len(table("local_law")), 518)
        self.assertEqual(
            {r["disks"] for r in table("local_summary")}, {"inside", "repaired"}
        )
        base = item("local_direction", variant="baseline")
        revised = item("local_direction", variant="revised_correlated")
        self.assertLess(float(base["null_pull"]), -3)
        self.assertGreater(float(revised["null_pull"]), -1)

    def test_free_ruler_and_age_envelope(self):
        z = np.array([0.0, 1.0])
        ruler = np.array([False, True])
        # h(0)=2, h(1)=4 times the free scale. For s in [0,2] this
        # sets the scale between 1/8 and 1/2. Each end fixes the whole curve.
        b = Box(z, np.array([2.0, 4.0]), np.array([2.0, 4.0]), ruler, 2.0)
        lo, hi = b.bounds()
        self.assertEqual((lo, hi), (0.125, 0.5))
        for sign in [-1, 1]:
            self.assertAlmostEqual(b.curve(z, lo, sign)[0], 0.75)
            self.assertAlmostEqual(b.curve(z, hi, sign)[0], 2 * np.log(2))
        b.ruler[:] = False
        self.assertIsNone(b.bounds())
        m = item(
            "time_range",
            group="both",
            panel="narrow_mock",
            age="high",
            slope="2",
            errors="joint95",
        )
        self.assertAlmostEqual(float(m["lower"]), 0.4503973275)
        self.assertAlmostEqual(float(m["upper"]), 1.055799227)
        self.assertEqual(
            {r["status"] for r in table("time_range")}, {"incompatible", "attained"}
        )

    def test_projected_durations(self):
        for age in ["high", "low"]:
            for policy in ["near", "omit1965", "all"]:
                rows = [
                    item(
                        "time_projection",
                        panel="narrow_mock",
                        age=age,
                        errors=e,
                        policy=policy,
                    )
                    for e in ("centres", "reported", "any")
                ]
                for i, j in pairwise(rows):
                    self.assertLessEqual(float(j["lower_Gyr"]), float(i["lower_Gyr"]))
                    self.assertGreaterEqual(
                        float(j["upper_Gyr"]), float(i["upper_Gyr"])
                    )
        d = item("time_ratio", panel="narrow_mock", errors="reported")
        self.assertAlmostEqual(float(d["ratio_lo"]), 0.19205267)
        self.assertAlmostEqual(float(d["ratio_hi"]), 0.23479051)
        d = item(
            "time_projection",
            panel="narrow_mock",
            age="high",
            policy="near",
            errors="reported",
        )
        self.assertEqual(int(d["n"]), 10)
        self.assertAlmostEqual(float(d["lower_Gyr"]), 0.50395, places=4)
        self.assertAlmostEqual(float(d["upper_Gyr"]), 0.8668, places=4)
        r = item("radial_null", panel="narrow_mock", selection="all")
        self.assertEqual(int(r["n"]), 10)
        self.assertAlmostEqual(float(r["chi"]), 4.21015874)
        self.assertEqual(len(table("time_shapes")), 498)

    def test_three_windows_and_fair_recovery(self):
        cases = [r for r in table("control_joint") if r["group"] == "all_eight"]
        self.assertEqual(len(cases), 16)
        self.assertEqual(
            {(r["lo"], r["mid"], r["hi"]) for r in cases}, {("0.3", "1.2", "2.7")}
        )
        self.assertAlmostEqual(min(float(r["radius"]) for r in cases), 0.001475626583)
        data = table("window_recovery")
        self.assertEqual(len(data), 32)
        self.assertEqual(len(table("window_verified")), 32)
        for r in data:
            self.assertNotEqual(r["seed"], "open")
            self.assertGreater(float(r["least_margin"]), 0)
            self.assertLess(
                float(r["cost"]), 1.47 if r["sample"] == "des_step" else 3.49
            )
            x = np.array(
                [
                    float(r[c])
                    for c in ["h", *[f"p{j}" for j in range(1, 13)], "amplitude"]
                    if r[c]
                ]
            )
            ctr = np.log([float(r[f"target{i}"]) for i in range(1, 4)])
            m = MODELS[r["model"]]
            u = observable(m, x, n=80) - ctr
            if r["mode"] == "ratios":
                u -= u[0]
            self.assertLess(max(abs(u)), 2e-8)
            _, J = target(m, ctr, r["mode"])(x)
            expected = 0.0 if r["mode"] == "ratios" else 1.0
            np.testing.assert_allclose(J[:, -1] * x[-1], expected, atol=1.0e-9)


if __name__ == "__main__":
    unittest.main()
