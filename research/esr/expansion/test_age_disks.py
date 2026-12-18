"""Guard the conditioning of the disk comparisons and two independent numerical routes."""

from collections import Counter
import os
from pathlib import Path
from types import SimpleNamespace
import unittest

import numpy as np

from age_disks import Anchored, INNER
from age_shape import area
from audits import compare_bins
from disk_bound import weights
from disk_refit import CUT
from external import disks
from histories import menu
from monotone import panel_for, forms
from observations import C, K, Library, HUBBLE
from search import Study
from test_search import OUT, CACHE, approx_derivative, rows

STD = Path(os.environ.get("PLUMB_STD", HUBBLE.parent / "plumb/std"))


class Anchor(unittest.TestCase):
    def test_scope(self):
        points = rows("age_disk_points")

        def key(r):
            return r["panel"], r["model"], r["stage"]

        by_key = {key(r): r for r in points}
        self.assertEqual(len(points), len(by_key))
        self.assertEqual(
            Counter(r["stage"] for r in points),
            Counter(original=383, scale=383, refit=277, anchor=11, contrast=2),
        )
        native = rows("age_disk_audits")
        self.assertEqual(len(native), len(points))
        self.assertEqual({key(r) for r in native}, set(by_key))
        for r in native:
            self.assertLess(float(r["max_error"]), 1e-5)
            self.assertAlmostEqual(
                float(r["flow"]), float(by_key[key(r)]["flow"]), places=7
            )
        for r in points:
            panel, model, stage = key(r)
            if stage == "anchor":
                self.assertLess(float(r["training_cost"]), 0.70)
                self.assertLess(float(r["flow"]), CUT)
            if stage == "contrast":
                self.assertEqual(model, "lcdm")
                self.assertLess(float(r["flow"]), CUT)
                self.assertLess(float(r["training_cost"]), 9)
                self.assertEqual(float(r["compressed_sn"]) > 27, panel == "des")
            if stage in ("refit", "scale", "contrast"):
                self.assertAlmostEqual(float(r["dt_Gyr"]), 0.680)
            if stage == "refit":
                for name, budget in (
                    ("geometry", 25),
                    ("clocks", 25),
                    ("compressed_sn", 27),
                    ("flow", CUT),
                ):
                    self.assertLessEqual(float(r[name]), budget)
        summary = rows("age_disks")
        self.assertEqual(len(summary), 383)
        self.assertEqual(
            Counter(r["status"] for r in summary),
            Counter(scale=61, refit=266, expensive=11, unresolved=45),
        )
        for r in summary:
            k = r["panel"], r["model"]
            self.assertEqual(float(r["flow_original"]) > CUT, (*k, "anchor") in by_key)
            self.assertEqual(float(r["flow_scale"]) <= CUT, r["status"] == "scale")
            self.assertEqual(
                float(r["time_lo"]) <= 0.68 <= float(r["time_hi"]),
                r["status"] == "scale",
            )
            if r["status"] == "unresolved":
                self.assertFalse(r["training_cost"])
                continue
            self.assertEqual(float(r["training_cost"]) > 9, r["status"] == "expensive")
            self.assertLess(float(r["numerical_error"]), 1e-5)

    def test_bound_inputs(self):
        lib = Library(STD)
        sn = lib.block("dovekie_split")
        self.assertTrue(np.all(np.diff(sn.z) > 0))
        self.assertEqual(
            list(sn.role == "sn.dovekie_legacy_modulus"), [True] * 6 + [False] * 16
        )
        w = np.array(weights(sn))
        self.assertEqual(w.sum(), 0)
        self.assertEqual(w[:6].sum(), -288)
        self.assertTrue(np.all(np.cumsum(w[::-1]) >= 0))
        self.assertLess(w @ sn.cov @ w, 29.12)
        for m in (0.01, 0.10, 0.2, 0.29):
            # Use the separate reference model and its own quadrature.
            _, dist = menu()["lcdm"].evaluate(sn.z, np.array([70.0, m]))
            score = w @ (5 * np.log10((1 + sn.z) * dist) - sn.y)
            self.assertGreater(score, 29.74)
            self.assertGreater((score - 288 * 0.005) ** 2 / (w @ sn.cov @ w), 27)
        hosts = list(disks(lib))[3:5]
        self.assertEqual([h for h, _ in hosts], ["ngc5765b", "cgcg074064"])
        for m in (0.29, 0.31, 0.95, 1.0, 50.0):
            h = K * area(2.2, m, start=1.8)[0] / 0.68
            for (_, (_, high, v, s)), cut in zip(hosts, (2, 2.75), strict=True):
                z = (v - cut * np.hypot(s, 250)) / C
                dist = C / h * area(z, m, clock=False)[0] / (1 + z)
                self.assertGreater(dist, high + 0.1)
        self.assertGreater(2**2 + 2.75**2, CUT)
        self.assertEqual(len(rows("age_disk_limit")), 8)

    @unittest.skipUnless(CACHE, "requires warmed study inputs")
    def test_constrained_refit(self):
        study = Study(
            SimpleNamespace(out=OUT, cache=Path(CACHE), std=STD, offline=True),
            write_overlap=False,
        )
        hosts = list(disks(study.lib))[:5]
        sn = study.lib.block("dovekie_split")
        for panel in ("des", "des_step"):
            p = panel_for(study, panel)
            for model in (menu()["lcdm"], menu()["b4_05_12345"], forms()["p2_17"]):
                base = p.result(model, model.box()[2])
                a = Anchored(p, base, sn, hosts)
                x = a.initial(base.theta[1:])
                point = a.point(base.theta[1:])
                obj, j, cond, g = a.arrays(x)
                self.assertAlmostEqual(obj * 10, point.chi - base.chi)
                np.testing.assert_allclose(
                    cond[2:5] + INNER,
                    [27 - compare_bins(sn, point), 25 - point.clocks, 25 - point.bao],
                    atol=1e-7,
                )

                def values(t):
                    f, _, c, _ = a.arrays(t)
                    return np.r_[f, c]

                num = approx_derivative(values, x)
                np.testing.assert_allclose(np.vstack([j, g]), num, rtol=1e-5, atol=2e-6)


if __name__ == "__main__":
    unittest.main()
