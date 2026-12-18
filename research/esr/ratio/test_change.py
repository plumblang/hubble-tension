"""Verify the sign, calibration and covariance assumptions of the change-of-sign comparisons."""

import unittest
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.stats import norm

from acceleration import MAG, TAIL, centered, primitive
from depth import directions, geometry_budget, protect
from sn_calibration import catalogs
from test_study import CACHE, OUT, STD, item, table


class Kinematics(unittest.TestCase):
    def test_finite_menu(self):
        rows = table("acceleration")
        high = table("deceleration")
        self.assertEqual((len(rows), len(high)), (132, 40))
        for r in [*rows, *high]:
            self.assertEqual(int(r["count"]), 86)
            self.assertAlmostEqual(
                86 * norm.sf(float(r["cutoff"])),
                TAIL if r["level"] == "family9973" else 0.05,
                places=8,
            )
        self.assertLess(160 * norm.sf(4.2), TAIL)
        self.assertEqual(
            160,
            86
            + len(table("release_check"))
            + len(table("selection_check"))
            + len(table("orthogonal"))
            + 2 * len(table("depth_check")),
        )
        for r in high:
            l, h = float(r["low"]), float(r["high"])
            d = np.log1p(h) - np.log1p(l)
            v = np.exp(-float(r["q_lower"]) * d)
            e, s = v * float(r["sigma_left"]), float(r["sigma_right"])
            chi = (v * float(r["left"]) - float(r["right"])) / np.sqrt(
                e * e + s * s - 2 * e * s * float(r["rho"])
            )
            self.assertAlmostEqual(chi, float(r["cutoff"]), places=6)
        early = item(
            "deceleration",
            low="0.706",
            high="2.33",
            sample="official",
            level="family9973",
            covariance="unknown",
        )
        self.assertGreater(float(early["q_lower"]), 0.04)
        short = item(
            "deceleration",
            low="0.706",
            high="1.49",
            sample="expanded",
            level="family9973",
            covariance="panel",
        )
        self.assertLess(float(short["q_lower"]), 0)

    def test_every_contrast(self):
        fields = ("sample", "nuisance", "low", "high")
        by = defaultdict(list)
        for row in table("acceleration_weights"):
            by[tuple(row[f] for f in fields)].append(row)
        self.assertEqual(len(by), 66)
        for r in table("acceleration"):
            vals = by[tuple(r[f] for f in fields)]
            x, w, y, h = map(
                np.array,
                [
                    [float(v[k]) for v in vals]
                    for k in ("z", "weight", "magnitude", "hel")
                ],
            )
            g = np.array([v["group"] for v in vals])
            self.assertEqual(len(vals), int(r["rows"]))
            for group in np.unique(g):
                sub = g == group
                self.assertLess(abs(sum(w[sub])), 1e-12)
                self.assertGreater(
                    np.min(np.cumsum(w[sub][np.argsort(x[sub])][::-1])), -1.0e-12
                )
            val = w @ (
                y
                - MAG
                * (np.log1p(h) + np.log(primitive(np.log1p(x), float(r["q_upper"]))))
            )
            self.assertAlmostEqual(
                val, float(r["sigma"]) * float(r["cutoff"]), places=8
            )

    def test_synthetic_orders(self):
        z = np.linspace(0.05, 0.7, 75)
        groups = np.arange(len(z)) % 3
        w = centered(z, np.ones(len(z)), np.ones(len(z), bool), groups)
        t = np.log1p(z)
        for q in [-0.4, 0, 0.4]:
            residual = MAG * np.log(primitive(t, q) / t)
            self.assertAlmostEqual(w @ residual, w @ (residual + groups))
            if q == 0:
                self.assertLess(abs(w @ residual), 1.0e-12)
            else:
                self.assertLess(q * (w @ residual), 0)

    def test_release_and_depth(self):
        matched = item("release_check", case="dovekie_matched")
        earlier = item("release_check", case="y5_reweighted")
        self.assertEqual(int(matched["n"]), 1301)
        self.assertEqual(matched["delta_t"], earlier["delta_t"])
        self.assertAlmostEqual(
            float(matched["contrast"]) - float(earlier["contrast"]),
            0.013435986,
            places=7,
        )
        self.assertEqual(len(table("calibration_noise")), 26 * 24)
        for r in table("orthogonal"):
            if r["case"] != "base":
                self.assertLess(abs(float(r["bias_column"])), 1.0e-10)
            self.assertGreater(float(r["Z"]), 4.2)
        r = item("depth_check", width="0.02", split="0.4", single="0")
        self.assertLess(float(r["f95_lo"]), 0)
        self.assertGreater(float(r["f95_hi"]), 1)
        c = item("curvature", case="all", upper="0.5")
        self.assertGreater(float(c["Z"]), float(c["cutoff"]))
        self.assertLess(float(c["Z"]), 4.2)


@unittest.skipUnless(CACHE, "needs full supernova inputs")
class Releases(unittest.TestCase):
    def test_cancellation(self):
        _, d = catalogs(
            SimpleNamespace(cache=Path(CACHE), std=STD, out=OUT, offline=True)
        )
        field = d.column("FIELD", str)
        deep = np.array(["C3" in s or "X3" in s for s in field])
        for k, labels, X in directions(d, field, deep):
            w = protect(d, labels, X)
            c, s, _, _ = d.contrast(w)
            r = item("orthogonal", case=k)
            self.assertAlmostEqual(float(r["contrast"]), c, places=8)
            self.assertAlmostEqual(float(r["sigma"]), s, places=8)
            if k == "distinct_props":
                for f in set(field):
                    ix = field == f
                    self.assertLess(abs(sum(w[ix])), 1.0e-11)
                    self.assertLess(abs(w[ix] @ d.column("biasCor_mu")[ix]), 1.0e-11)
                self.assertGreater(w @ d.z, 0)
        w = np.zeros(len(d.z))
        for row in table("depth_members"):
            if row["case"] == "matched":
                w[int(row["row"])] = float(row["weight"])
        w[np.argmax(abs(w))] -= w.sum()
        low, high = geometry_budget(d, w)
        t = np.log1p(d.z)
        for q in (-1, -0.25, 0, 1):
            correction = MAG * w @ np.log(primitive(t, q) / d.z)
            self.assertGreaterEqual(correction, low - 1e-9)
            self.assertLessEqual(correction, high + 1e-9)
