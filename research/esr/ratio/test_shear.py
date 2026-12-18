"""Replay geometry and nuisance eliminations independently of the fit code."""

import unittest
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.integrate import quad

from geometry import calc
from joint import Bench, ratio
from lenses import ZL, ZS, template
from projective_margin import minimax
from projective_proof import BUDGETS, CELLS, WEIGHTS, measurements
from shear_data import load
from shear_degeneracy import LCDM, Orbit, beta
from shear_geometry import coeff, extremes, ratios, transfer
from shear_score import Contrast, remove
from test_study import CACHE, OUT, STD, item, table


def gls(y, c, design):
    L = np.linalg.cholesky(c)
    v = np.linalg.solve(L, y)
    u = np.linalg.solve(L, design)
    e = v - u @ np.linalg.lstsq(u, v, rcond=None)[0]
    return e @ e


class Shear(unittest.TestCase):
    def test_contrast(self):
        rng = np.random.default_rng(840)
        j = np.array([0, 0, 0, 1, 1])
        a = rng.normal(size=(10, 13))
        p = Contrast(rng.normal(size=10), a @ a.T, j)
        for v in ([0.0, 0.0], [-1.0, 3.0], [0.88, 0.78]):
            m = np.vstack([np.diag(np.array(v)[j]), np.eye(len(j))])
            self.assertAlmostEqual(p.evaluate(v), gls(p.y, p.c, m), places=11)
            self.assertLess(p.evaluate(v, m @ rng.normal(size=5)), 1.0e-24)

    def test_tomography(self):
        rng = np.random.default_rng(199)
        j = np.array([0, 0, 1, 1, 1])
        g, h = rng.normal(size=(2, 2, 4))
        a = rng.normal(size=(20, 25))
        c = a @ a.T
        y = rng.normal(size=20)

        def matrix(v):
            return np.einsum("ab,ac->acb", np.eye(5), v[j]).reshape(20, 5)

        M = matrix(g)
        both = np.c_[M, matrix(h)]
        self.assertAlmostEqual(remove((y, c, j), g), gls(y, c, M), places=11)
        self.assertAlmostEqual(remove((y, c, j), g, h), gls(y, c, both), places=11)
        v = both @ rng.normal(size=10)
        self.assertGreater(remove((v, c, j), g), 0.001)
        self.assertLess(remove((v, c, j), g, h), 1.0e-24)
        with self.assertRaises(ValueError):
            remove((y, c, j), g, g)

    @unittest.skipUnless(CACHE, "requires survey FITS files")
    def test_response(self):
        a = SimpleNamespace(cache=Path(CACHE), offline=True)
        rng = np.random.default_rng(99)
        src = []
        for key, n in [("maglim", 6), ("redmagic", 5)]:
            d = load(a, key)
            src.append(d.response)
            self.assertEqual(d.values.size, n * 80)
            self.assertLess(np.min(d.response), 0)
            self.assertLess(np.max(np.sum(d.response, axis=1)), 1)
            tr = transfer(d, LCDM, [70.0, 0.30])
            lower, upper = extremes(tr, d)
            r = ratios(coeff(tr, d))
            self.assertTrue(np.all((r >= lower - 1.0e-12) & (r <= upper + 1.0e-12)))
            for _ in range(10):
                t = np.sort(rng.random(np.sum(~d.valid)))[::-1]
                l = tr.kernel.copy()
                l[:, ~d.valid] += tr.tail[:, None] * (1 - t)
                y = ratios(l @ d.response.T)
                self.assertTrue(np.all((y >= lower - 1.0e-12) & (y <= upper + 1.0e-12)))
            p = Contrast.read(d, "small")
            m = np.vstack([np.diag(r[p.group]), np.eye(len(p.group))])
            self.assertAlmostEqual(p.evaluate(r), gls(p.y, p.c, m), places=9)
        np.testing.assert_array_equal(*src)

    def test_complete_and_ordered(self):
        def key(d):
            return d["law"], d["sample"], d["model"]

        base = set(map(key, table("local_summary")))
        self.assertEqual(len(base), 498)
        for name in ("maglim", "redmagic"):
            rows = [r for r in table("shear_predictions") if r["selection"] == name]
            self.assertEqual(len(rows), len(base))
            self.assertEqual(set(map(key, rows)), base)
            for r in rows:
                for j in "12":
                    self.assertLessEqual(float(r["lo" + j]), float(r["beta" + j]))
                    self.assertLessEqual(float(r["beta" + j]), float(r["hi" + j]))
                self.assertGreaterEqual(float(r["above_free"]), -1.0e-7)
            for j in "12":
                y = item("shear_ratios", selection=name, angles="small", lens=j)
                self.assertLess(float(y["lower"]), float(y["best"]))
                self.assertLess(float(y["best"]), float(y["upper"]))
        for r in table("shear_tomography"):
            self.assertLessEqual(float(r["with_overlap"]), float(r["cost"]) + 1.0e-6)

    def test_paired_draws(self):
        draws = table("shear_draws")
        self.assertEqual(len(draws), 8000)

        def extract(data, model):
            rows = [r for r in data if r["model"] == model]
            self.assertEqual([int(r["realization"]) for r in rows], list(range(1000)))
            return np.array([r["beta2"] for r in rows], float)

        for key in ("maglim", "redmagic"):
            x = [r for r in draws if r["selection"] == key and r["mode"] == "central"]
            k = "b4_05_12345"
            y = extract(x, k)
            d = extract(x, "lcdm")
            ref = item(
                "shear_calibration",
                selection=key,
                law="continued",
                sample="des_step",
                model=k,
                lens="2",
                mode="central",
            )
            self.assertAlmostEqual(np.std(y), float(ref["sd"]), places=10)
            self.assertAlmostEqual(np.std(y - d), float(ref["paired_sd"]), places=10)
            self.assertLess(np.std(y - d), 0.01 * np.std(y))
        self.assertEqual(len(table("shear_checks")), 215)


class Degeneracy(unittest.TestCase):
    def test_analytic(self):
        for w, b in ((0.01, -0.25), (0.95, 0.25), (0.331, -0.02)):
            t = [70.0, w, b]
            z = np.r_[ZL, ZS, 2.81]
            r, d = Orbit.evaluate(z, t)
            u = np.array(
                [
                    quad(lambda z, w=w: 1 / np.sqrt(1 + w * ((1 + z) ** 3 - 1)), 0, y)[
                        0
                    ]
                    for y in z
                ]
            )
            np.testing.assert_allclose(d, u / (1 + b * u), rtol=1.0e-12)
            np.testing.assert_allclose(
                r,
                1 / np.sqrt(1 + w * ((1 + z) ** 3 - 1)) / (1 + b * u) ** 2,
                rtol=1.0e-12,
            )
            self.assertAlmostEqual(beta(w, ratio(Orbit, t)), b, places=11)
            np.testing.assert_allclose(
                template(Orbit, t)[:, 1], template(LCDM, t[:2])[:, 1], rtol=1.0e-12
            )
        for z in (-0.01, 2.811):
            with self.assertRaises(ValueError):
                Orbit.evaluate([z], [70.0, 0.3, 0])
        with self.assertRaises(ValueError):
            Orbit.evaluate([2.5], [70.0, 0.3, -2.0])

    def test_budgets(self):
        for floor in ([0.0, 0.0], [0.1, 5.0], [2.0, 0.0]):
            u = np.array([[1.0, 3.0], [2.0, 3.0], floor])
            v, q = minimax(u, 1.0)
            x = np.linspace(2, 3, 10001)
            y = np.max((x[:, None] - u[1]) ** 2 * u[0] + u[2], axis=1)
            self.assertLessEqual(max(q), min(y) + 1.0e-12)
            self.assertAlmostEqual(v[0], v[1])
        self.assertEqual((CELLS[0], CELLS[-1]), (0.01, 0.95))
        self.assertTrue(np.all(np.diff(CELLS) > 0))
        self.assertEqual(len(table("projective_checks")), 65)
        for key in ("des", "des_step"):
            r = item("projective", sample=key, case="shifted")
            self.assertLess(float(r["R"]), 0.6233)
            self.assertGreater(int(r["failed"]), 16)
            self.assertEqual(item("projective", sample=key, case="free")["failed"], "0")
            q = item(
                "projective_margin", target=key, geometry="projection", scale="common"
            )
            self.assertGreater(float(q["radius"]), 1.008)
        self.assertLess(
            float(
                item(
                    "projective_margin",
                    target="des_step",
                    geometry="projection",
                    scale="chain003",
                )["radius"]
            ),
            1,
        )
        self.assertGreater(
            float(
                item(
                    "projective_margin",
                    target="des_step",
                    geometry="full",
                    scale="free",
                )["radius"]
            ),
            1,
        )

    @unittest.skipUnless(CACHE, "requires survey data")
    def test_continuous_certificate(self):
        b = Bench(SimpleNamespace(cache=Path(CACHE), out=OUT, offline=True, std=STD))
        x, y = measurements(b)
        self.assertEqual((len(x.z), len(y.z)), (12, 8))
        obs = 0.0
        for group, cut, v in zip(
            (x, y), BUDGETS, np.split(np.array(WEIGHTS), [12]), strict=True
        ):
            obs += v @ group.y - 1.008 * np.sqrt(cut * (v @ group.cov @ v))
        self.assertGreater(obs, 470)
        for w in np.linspace(0.01, 0.95, 35):
            edge = beta(w, 0.6233)
            for v in (edge, edge + 0.03, edge + 0.10):
                t = [70.0, w, v]
                g = np.concatenate([calc(d, *Orbit.evaluate(d.z, t)) for d in (x, y)])
                self.assertLess(g @ WEIGHTS, 0)

    def test_concrete_pairs(self):
        self.assertEqual(len(table("projective_restarts")), 15)
        q = table("projective_contacts")
        self.assertEqual(len(q), 181 * 6)
        self.assertGreater(min(float(d["slack"]) for d in q), 2.5e-6)
        r = table("projective_pair")
        for a, b in zip(r[::2], r[1::2], strict=True):
            self.assertEqual(a["omega"], b["omega"])
            self.assertEqual(a["h"], b["h"])
            if a["case"] != "new_scale":
                self.assertEqual(a["scale"], b["scale"])
            if a["case"] != "geometry":
                for m in ("dcommon", "doffset"):
                    self.assertLess(max(float(a[m]), float(b[m])), 3.84)
            self.assertAlmostEqual(
                float(b["R"]) - float(a["R"]), float(b["span"]), places=9
            )
            self.assertGreater(float(b["span"]), 0.0067)
        for x in table("projective_kernels"):
            self.assertLess(float(x["error"]), 1.0e-12)
            self.assertEqual(x["cost_first"], x["cost_mapped"])

    def test_time_delays(self):
        for d in table("projective_distances"):
            if d["hmode"] == "fixed":
                self.assertAlmostEqual(
                    float(d["Ddt_low"]) / float(d["Ddt_high"]), 1, places=9
                )
                self.assertGreater(float(d["Dd_high"]), float(d["Dd_low"]))
                if d["use_deflector"] == "0":
                    self.assertLess(abs(float(d["delta"])), 1.0e-10)
        for d in table("projective_lenses"):
            self.assertLess(float(d["max_delay_shape_error"]), 1.0e-12)
            self.assertLess(abs(float(d["delta"])), 0.20)
            self.assertAlmostEqual(float(d["delta"]), float(d["delta_fine"]), places=6)
            self.assertGreater(float(d["width_all"]), 25 * float(d["width_kept"]))
        self.assertEqual(len(table("pair_checks")), 18)

    def test_one_reduction(self):
        rows = table("projective_cost")
        self.assertEqual(len(rows), 39)
        for r in rows:
            self.assertAlmostEqual(
                float(r["cost_high"]) - float(r["cost_low"]),
                float(r["delta"]),
                places=5,
            )
        s = [q for q in rows if q["case"] == "both"]
        common, step = s[:2]
        self.assertLess(float(step["d2"]), float(common["d2"]))
        self.assertLess(float(step["delta"]), 0)
        self.assertGreater(float(common["delta"]), 3)
        for r in table("projective_refit"):
            self.assertGreaterEqual(float(r["excess"]), -1.0e-6)
            self.assertAlmostEqual(
                float(r["chi"]),
                sum(float(r[j]) for j in ("sn", "clocks", "geometry")),
                places=5,
            )
            if r["target"] != "free":
                self.assertAlmostEqual(
                    float(r["R"]),
                    float(item("projective_pair", case="both", side=r["target"])["R"]),
                    places=8,
                )
