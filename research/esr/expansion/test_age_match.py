"""The common-duration comparison must use every passing history and no new rows."""

import unittest

from scipy.integrate import quad
import numpy as np

from histories import menu
from monotone import forms
from observations import K
from test_search import rows


class Scale(unittest.TestCase):
    def test_intersections(self):
        allowed = {
            (k, r["model"])
            for k, sources in (
                ("des", ["menu_audits", "monotone_audits"]),
                ("des_step", ["offset_audits"]),
            )
            for stem in sources
            for r in rows(stem)
            if r["status"] == "consistent"
        }
        rows_by_key = {(r["panel"], r["model"]): r for r in rows("age_matches")}
        self.assertEqual(set(rows_by_key), allowed)
        self.assertEqual(len(allowed), 383)
        for point in rows_by_key.values():
            self.assertLess(float(point["null_cost"]), 6.24)
            self.assertLess(float(point["reverse_cost"]), 8.51)
        for r in rows("age_common"):
            name = r["selection"]
            entries = [
                v
                for v in rows_by_key.values()
                if (v["both"] == "1" if name == "both" else v["panel"] == name)
            ]
            self.assertEqual(len(entries), int(r["n"]))
            self.assertEqual(max(float(v["low9"]) for v in entries), float(r["low9"]))
            self.assertEqual(min(float(v["high9"]) for v in entries), float(r["high9"]))
            for k in ("lower", "upper"):
                v = rows_by_key[r[k + "_panel"], r[k + "_model"]]
                # The two active constraints must touch on opposite sides.
                h, scale, weight, t = map(
                    float, (v["H0"], v["optimum"], v["clock_weight"], v["dt_Gyr"])
                )
                implied = h * t / float(r["dt_Gyr"])
                self.assertEqual(implied > scale, k == "lower")
                self.assertAlmostEqual(
                    weight * ((implied - scale) ** 2 - (h - scale) ** 2),
                    float(r["cost"]),
                    places=6,
                )
        for v in rows("age_witnesses"):
            r = rows_by_key[v["panel"], v["model"]]
            h, centre, w = map(float, (r["H0"], r["optimum"], r["clock_weight"]))
            self.assertAlmostEqual(
                float(v["H0"]) * float(v["dt_Gyr"]), h * float(r["dt_Gyr"]), places=7
            )
            self.assertAlmostEqual(
                w * ((float(v["H0"]) - centre) ** 2 - (h - centre) ** 2),
                float(v["cost"]),
                places=6,
            )
            self.assertLess(float(v["clock_chi2"]), 25)

    def test_matches(self):
        models = {**menu(), **forms()}
        fits = {}
        for key in ("des", "des_step"):
            for series, prefix in (("fits", "p"), ("roots", "b")):
                for r in rows(series + "/" + key):
                    fits[key, r["model"]] = [
                        float(r[prefix + str(i)]) for i in range(1, int(r["k"]))
                    ]
        points = rows("age_native")
        self.assertEqual(len(points), 383)
        self.assertEqual(
            {(p["panel"], p["model"]) for p in points},
            {(p["panel"], p["model"]) for p in rows("age_matches")},
        )
        for p in points:
            key = p["panel"], p["model"]
            m = models[key[1]]
            t = np.array([float(p["H0"]), *fits[key]])
            self.assertTrue(40 <= t[0] <= 110)
            self.assertLess(float(p["cost"]), 3.55)
            self.assertAlmostEqual(float(p["clock_chi2"]), float(p["low"]), places=6)
            self.assertAlmostEqual(float(p["clock_chi2"]), float(p["high"]), places=6)

            def dt(z):
                return float(m.evaluate([z], t)[0][0]) / (1 + z)

            age = quad(dt, 1.8, 2.2, epsabs=1e-13)[0] * K / t[0]
            self.assertAlmostEqual(age, 0.68, places=9)


if __name__ == "__main__":
    unittest.main()
