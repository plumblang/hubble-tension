"""Numerical invariants and regressions for the late expansion menu."""

from collections import Counter
import csv
import os
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest

import numpy as np
from scipy.integrate import quad

from histories import Model, menu, Evaluator, PIVOTS, ZMAX
from observations import HERE, HUBBLE, Supernovae
from search import Study, PANELS
from validation import results

OUT = Path(os.environ.get("EXPANSION_OUT", HERE / "results"))
CACHE = os.environ.get("EXPANSION_CACHE")


def approx_derivative(f, x):
    parts = []
    for d in np.eye(len(x)) * 1e-5:
        parts.append((f(x + d) - f(x - d)) / (2e-5))
    return np.stack(parts, axis=1)


def rows(name):
    with (OUT / (name + ".csv")).open() as src:
        return list(csv.DictReader(src))


class Histories(unittest.TestCase):
    def test_menu_code(self):
        self.assertEqual(len(menu()), 1608)
        self.assertEqual(len({r.label for r in menu().values()}), 1608)
        self.assertAlmostEqual(
            sum(np.exp(-m.code()) for m in menu().values() if m.n), 1.0, places=11
        )
        for m in menu().values():
            low, high, t = m.box()
            self.assertTrue(np.all((low <= t) & (t <= high)))
            r, d = m.evaluate([0.0, ZMAX], t)
            self.assertAlmostEqual(r[0], 1.0)
            self.assertTrue(r[-1] > 0 and d[-1] > 0 and d[0] == 0)

    def test_outside_domain(self):
        for m in (Model("lcdm"), menu()["b4_05_12345"]):
            for z in (-0.001, 2.501, np.nan):
                with self.assertRaises(ValueError):
                    m.evaluate([z], m.box()[2])
        with self.assertRaises(ValueError):
            menu()["b2_02_12"].evaluate([1.0], np.array([70.0, 1.0, 0.0]))

    def test_integrals_and_jacobians(self):
        z = np.array([0.12, 0.65, 2.33])
        pool = Evaluator(z)
        trial = [Model("bernstein", p, 12, (2, 8, 11)) for p in PIVOTS]
        for m in [*trial, *(m for m in menu().values() if not m.n)]:
            t = m.box()[2]
            r, d, J, A = pool.at(m)(t)
            exact = quad(lambda a: m.evaluate([a], t)[0][0], 0, z[-1])[0]
            self.assertAlmostEqual(d[-1], exact, places=10)
            np.testing.assert_allclose(
                np.r_[r, d], np.concatenate(m.evaluate(z, t)), rtol=1e-11
            )
            check = approx_derivative(lambda x: np.concatenate(m.evaluate(z, x)), t)
            np.testing.assert_allclose(np.vstack([J, A]), check, rtol=1e-5, atol=1e-7)

    def test_marginalize_precision(self):
        z = np.array([0.01, 0.1, 0.2, 0.6])
        X = np.eye(4) + np.arange(16).reshape(4, 4) / 16
        cov = X @ X.T
        W = np.linalg.inv(X)
        sn = Supernovae(z, z, z, W, z, z, z > 1, z > 1)
        mask = np.array([True, False, True, True])
        v = sn.subset(mask).W
        np.testing.assert_allclose(v.T @ v, np.linalg.inv(cov[np.ix_(mask, mask)]))

    def test_complete_panels(self):
        for name in PANELS:
            sample = rows("fits/" + name)
            self.assertEqual(
                Counter(r["model"] for r in sample), Counter(menu().keys())
            )
            for r in sample:
                self.assertAlmostEqual(
                    float(r["chi2"]) + float(r["continuous"]) + float(r["discrete"]),
                    float(r["Q"]),
                    delta=max(2e-6, 2e-9 * float(r["chi2"])),
                )
        score = {
            r["panel"]: r["model"] for r in rows("summary") if r["criterion"] == "score"
        }
        self.assertEqual(
            (score["des"], score["des_step"], score["des_only"]),
            ("cpl", "lcdm", "lcdm"),
        )
        self.assertTrue(
            all(
                r["increasing"] == "0"
                for r in rows("summary")
                if r["criterion"] == "raw"
            )
        )


@unittest.skipUnless(CACHE, "set EXPANSION_CACHE to a populated offline cache")
class Unbinned(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = tempfile.TemporaryDirectory()
        cls.addClassCleanup(out.cleanup)
        cls.study = Study(
            SimpleNamespace(
                cache=Path(CACHE),
                out=Path(out.name),
                std=Path(os.environ.get("PLUMB_STD", HUBBLE.parent / "plumb/std")),
                offline=True,
            )
        )

    def test_membership(self):
        s = self.study
        self.assertEqual(
            [len(s.sn[k].z) for k in ("des", "pp", "hoyt", "ladder")],
            [1820, 1298, 1298, 1375],
        )
        self.assertEqual(len(set(s.sn["des"].cid) & set(s.sn["pp"].cid)), 223)
        self.assertEqual((len(s.cc.z), len(s.extra.z), len(s.bao.z)), (15, 17, 13))
        self.assertEqual(sum(s.sn["ladder"].cal), 77)

    def test_profiled_jacobian(self):
        for name in ["des", "des_step", "des_ap", "pp_ceph", "des_late"]:
            p = self.study.panel(PANELS[name])
            for key in ["cpl", "b4_05_12345"]:
                m = menu()[key]
                f = p.predictor(m)
                t = m.box()[2]
                vec, J = f(t)
                numerical = approx_derivative(lambda x: f(x)[0], t)
                np.testing.assert_allclose(numerical, J, rtol=1e-5, atol=1e-6)
                r = p.result(m, t)
                self.assertAlmostEqual(r.chi, vec @ vec, places=7)
                exact, mag = p.sn.direct(m, t)
                self.assertAlmostEqual(exact, r.sn, places=6)
                self.assertAlmostEqual(mag[0], r.intercept, places=8)

    def test_recover_full_fit(self):
        p = self.study.panel(PANELS["des"])
        ref = next(r for r in results(OUT, "des", p) if r.model.name == "lcdm")
        self.assertAlmostEqual(ref.chi, 1651.507662, places=5)
        self.assertAlmostEqual(ref.model.elapsed(ref.theta), 0.641056058, places=7)
        self.assertAlmostEqual(p.fit(ref.model).chi, ref.chi, places=6)


if __name__ == "__main__":
    unittest.main()
