"""Check recovery, scale geometry, overlap and witnesses on the raw DR1 count profiles."""

import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import RegularGridInterpolator

from accommodate import FOCUS
from cluster_fit import Q, bilinear, convention, segments, surfaces
from cluster_peaks import BASELINES, CATALOGS, SETS, TRIALS, baseline, limit
from cluster_refit import Peaks
from joint import MAIN, Bench
from releases import MODELS
from ruler_profile import Geometry
from test_study import CACHE, OUT, STD, item, table


class Piecewise(unittest.TestCase):
    def test_quadratic_pieces(self):
        def single(func):
            return segments(
                np.array([0.0, 1.0]), *[np.array([func(x)]) for x in [0, 0.5, 1]]
            )

        self.assertEqual(single(lambda x: x - 0.5), [(0, 0.5)])
        self.assertEqual(single(lambda x: (x - 0.5) ** 2), [(0.5, 0.5)])
        self.assertEqual(single(lambda x: (x - 0.5) ** 2 - 1 / 16), [(0.25, 0.75)])
        self.assertEqual(
            single(lambda x: 1 / 16 - (x - 0.5) ** 2), [(0, 0.25), (0.75, 1)]
        )
        self.assertEqual(single(lambda x: 1 + x**2), [])
        self.assertEqual(single(lambda x: 0), [(0, 1)])
        self.assertEqual(single(lambda x: x * (1 - x)), [(0, 0), (1, 1)])

    def test_interpolator(self):
        # Distinguish internal cells, corners, clipped grid and empty directions.
        rng = np.random.default_rng(148)
        for g in surfaces(OUT):
            spline = RegularGridInterpolator((Q, Q), g.grid)
            self.assertEqual(bilinear(g.grid, 0.75, 1.25), g.grid[0, -1])
            with self.assertRaises(ValueError):
                bilinear(g.grid, 0.74, 1)
            self.assertEqual(g.allowed(0.4, 1, 4), [])
            for ratio in np.r_[1, rng.uniform(0.8, 1.2, 9)]:
                x, y = g.domain(1, ratio)
                loc = np.linspace(x + 1e-9, y - 1e-9, 3341)
                points = np.stack([loc, loc * ratio], axis=-1)
                allowed = g.allowed(1, ratio, 4)
                inside = np.zeros(len(loc), bool)
                for a, b in allowed:
                    inside |= (loc >= a) & (loc <= b)
                np.testing.assert_array_equal(inside, spline(points) <= g.cuts[4])

    def test_counts_and_validation(self):
        count = table("cluster_observables")
        self.assertEqual(len(count), 7 * 3 * 45)
        self.assertEqual(
            len({(r["tracer"], r["ell"], r["s"]) for r in count}), len(count)
        )
        peaks = table("cluster_peaks")
        self.assertEqual(len(peaks), len(CATALOGS) * len(BASELINES))
        self.assertTrue(
            all(
                float(r["max_difference"]) < 1e-14 and float(r["quadrature_gap"]) < 1e-5
                for r in peaks
            )
        )
        rows = table("cluster_mocks")
        self.assertEqual(len(rows), len(CATALOGS) * TRIALS)
        for tag in CATALOGS:
            mocks = [r for r in rows if r["tracer"] == tag]
            self.assertEqual([int(r["mock"]) for r in mocks], list(range(501, 1001)))
            base = item("cluster_peaks", tracer=tag, fit="base")
            self.assertEqual(base["mock_match"] == "1", tag in SETS["aligned"])
            for n in (4, 6):
                empirical = limit(np.array([float(r["joint_loss"]) for r in mocks]), n)
                self.assertEqual(empirical, float(base["cut" + str(n)]))
            if tag in ("lrg2", "qso"):
                old = item(
                    "peak_templates",
                    fit="base",
                    tracer="QSO" if tag == "qso" else "LRG",
                )
                self.assertEqual(old["qpar"], base["parallel"])
                self.assertEqual(old["qper"], base["transverse"])
                self.assertEqual(old["centre"], base["centre"])
        for r in table("cluster_injections"):
            self.assertEqual(int(r["n"]), TRIALS)
            ref = item("cluster_peaks", tracer=r["tracer"], fit=r["fit"])
            self.assertAlmostEqual(
                float(r["transverse"]) / float(r["parallel"]) * float(ref["F_fid"]),
                float(r["minimum"]),
                places=7,
            )
            self.assertAlmostEqual(
                float(r["transverse"]) ** 2 * float(r["parallel"]),
                float(r["scale"]) ** 3,
                places=7,
            )

    def test_across_scales(self):
        scales = table("cluster_scales")
        self.assertEqual(
            len(scales), len(SETS) * len(MAIN) * (len(MODELS) + len(FOCUS))
        )
        peak_sets = {g.tag: g for g in surfaces(OUT)}
        rows = table("cluster_joint")
        old = [
            r
            for r in table("shared")
            if r["training"] == "absent_rulers" and r["status"] == "witness"
        ]
        self.assertEqual(len(rows), len(SETS) * (len(old) + len(MAIN) * len(FOCUS)))
        for panel, names in SETS.items():
            z = np.array([peak_sets[k].z for k in names])
            fid = np.array(baseline(z))
            indices = {
                k: RegularGridInterpolator((Q, Q), peak_sets[k].grid) for k in names
            }
            for sample in MAIN:
                from checks import points

                trained = points(OUT, sample, "absent_rulers")
                for r in scales:
                    if (
                        r["panel"] != panel
                        or r["sample"] != sample
                        or r["training"] != "no_rulers"
                    ):
                        continue
                    if r["status"] != "witness":
                        self.assertFalse(r["witness"])
                        continue
                    t = trained[r["model"]]
                    coords = (
                        float(r["witness"])
                        * np.array(t.model.evaluate(z, t.theta))
                        / fid
                    ).T
                    for k, p in zip(names, coords, strict=True):
                        self.assertLessEqual(
                            indices[k](p).item(), peak_sets[k].cuts[len(names)] + 1e-5
                        )

    def test_refitted(self):
        anchors = table("cluster_anchors")
        new = table("cluster_rechecked")
        fits = table("cluster_refit")
        self.assertEqual(len(anchors), 240)
        self.assertEqual(len(fits), 48)
        n = Counter((r["panel"], r["sample"], r["model"]) for r in new)
        for r in fits:
            key = r["panel"], r["sample"], r["model"]
            if r["result"] == "witness":
                self.assertEqual(n[key], len(SETS[r["panel"]]))
                self.assertGreater(float(r["margin"]), 0)
                self.assertGreater(float(r["loss"]), -1e-5)
            else:
                self.assertEqual(r["result"], "open")
                self.assertEqual(n[key], 0)
        self.assertTrue(all(float(r["loss"]) < float(r["cut"]) for r in new))
        self.assertEqual(len(table("cluster_checks")), 8 + 24 * 7 + len(new))
        checks = table("cluster_shared_native")
        self.assertEqual(len(checks), 23 * len(n))
        self.assertEqual({r["result"] for r in checks}, {"compared"})
        self.assertEqual(
            len(table("cluster_variants")), len(BASELINES) * (len(anchors) + len(new))
        )
        self.assertEqual(len(table("cluster_methods")), len(BASELINES) * 7)


@unittest.skipUnless(CACHE, "needs survey observations")
class Live(unittest.TestCase):
    def test_joint_jacobian(self):
        args = SimpleNamespace(out=OUT, cache=Path(CACHE), std=STD, offline=True)
        g = Geometry(Bench(args))
        catalog = {r.tag: r for r in surfaces(OUT)}
        a = convention(args)[2][2]
        for name in SETS:
            box = Peaks(g, name, catalog, a)
            x = np.array([69, 0.309271, 30.012])
            model = box.pool.at(MODELS["lcdm"])
            v, J = box.scores(x, model)
            self.assertEqual(len(v), len(box.labels))
            for e, d in zip(1e-7 * np.eye(3), J.T, strict=True):
                est = (box.scores(x + e, model)[0] - box.scores(x - e, model)[0]) / 2e-7
                np.testing.assert_allclose(
                    est[-5 * box.n :], d[-5 * box.n :], rtol=2e-6, atol=1e-6
                )


if __name__ == "__main__":
    unittest.main()
