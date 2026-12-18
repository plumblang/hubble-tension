"""Reconstruct the low-z population contrasts independently of the headline rate."""

from collections import Counter
from pathlib import Path
from types import SimpleNamespace
import unittest

import numpy as np
from scipy.integrate import quad

from injection import mass_weighted
from observations import K
from pooled import cone, necessary, weights
from test_results import one
from test_search import CACHE, OUT, rows
from wang import COUNT, recover


def bins():
    return np.array(
        [[float(r[k]) for r in rows("wang_bins")] for k in ("z4", "t4", "s4")]
    )


class Population(unittest.TestCase):
    @unittest.skipUnless(CACHE, "provide EXPANSION_CACHE for the PDF reduction")
    def test_recover(self):
        g, vec = recover(SimpleNamespace(cache=Path(CACHE), offline=True))
        ix = g.groups()
        np.testing.assert_array_equal(list(map(len, ix)), COUNT)
        np.testing.assert_array_equal(np.sort(np.concatenate(ix)), np.arange(3429))
        np.testing.assert_allclose(g.summarize(ix), bins().T, rtol=1e-9)
        self.assertLess(abs(vec - g.summarize(ix)).max(), 6e-5)
        r = rows("wang_markers")
        self.assertEqual([int(x["index"]) for x in r], list(range(3429)))
        for key, col in zip(
            (
                "z",
                "age_Gyr",
                "log_mass",
                "tau_Gyr",
                "metallicity_solar",
                "dispersion_rank",
            ),
            (g.z, g.age, g.mass, g.tau, g.metal, g.rank),
            strict=True,
        ):
            np.testing.assert_allclose([float(x[key]) for x in r], col, rtol=1e-9)

    def test_estimator(self):
        z, t, s = bins()
        i = np.array([0, 1, 4, 5])
        g = K * (z[i + 2] - z[i]) / (1 + (z[i] + z[i + 2]) / 2)
        dt = t[i] - t[i + 2]
        w = dt**4 / (g**2 * (s[i] ** 2 + s[i + 2] ** 2))
        self.assertAlmostEqual(np.average(g / dt, weights=w), 71.32603, places=5)
        self.assertAlmostEqual(w.sum() ** -0.5, 3.45013, places=5)
        values = [r for r in rows("wang_pairs") if r["source"] == "figure4"]
        np.testing.assert_allclose(
            w / w.sum(), [float(r["weight"]) for r in values], atol=1e-8
        )
        self.assertLess(w[-1] / w.sum(), 0.075)
        for name, sd in [("within", 7.654), ("reselect", 7.797)]:
            row = one("wang_bootstrap", method=name, value="H_weighted")
            self.assertEqual(row["draws"], "4096")
            self.assertAlmostEqual(float(row["sd"]), sd, places=3)

    def test_shape(self):
        z, t, s = bins()
        f, coef = necessary(z)
        self.assertLess(f, 0.222)
        self.assertAlmostEqual(coef @ t, 0.455489, places=6)
        np.testing.assert_allclose(coef.reshape(2, 4).sum(axis=1), 0, atol=1e-15)
        u = np.log1p(z)
        for name, cov in weights(OUT, s):
            for shape in [-u, np.exp(-3 * u), np.maximum(0.15 - u, 0)]:
                age = shape + np.array([6.0, 10.0]).repeat(4)
                self.assertLessEqual(coef @ age, 1e-12)
                self.assertLess(cone(z, age, cov, True)[0], 1e-18)
            loose = cone(z, t, cov, False)[0]
            strict = cone(z, t, cov, True)[0]
            self.assertLess(loose, strict)
            self.assertGreaterEqual(
                strict, (coef @ t) ** 2 / (coef @ cov @ coef) - 1e-6
            )
            self.assertAlmostEqual(
                strict,
                float(one("wang_cone", noise=name, monotone=1)["minimum_chi2"]),
                places=5,
            )
            self.assertEqual(strict > 9, name == "published")

    def test_matches(self):
        markers = rows("wang_markers")
        totals = Counter()
        used = set()
        for r in rows("wang_matches"):
            tag, group = r["selection"], r["group"]
            totals[tag, group] += 1
            a, b = [markers[int(r[k + "_index"])] for k in ("near", "far")]
            self.assertTrue(
                0.08 <= float(a["z"]) < 0.12 and 0.16 <= float(b["z"]) < 0.20
            )
            for point in a, b:
                self.assertEqual(int(point["bin"]) >= 4, group == "high")
                identity = tag, point["index"]
                self.assertNotIn(identity, used)
                used.add(identity)
            for key, limit in [
                ("log_mass", 0.05),
                ("dispersion_rank", 0.10),
                ("metallicity_solar", 0.20),
                ("tau_Gyr", 0.10),
            ][: 2 if tag == "mass_rank" else 4]:
                self.assertLessEqual(abs(float(a[key]) - float(b[key])), limit + 1e-8)
        self.assertEqual(
            totals,
            {
                ("mass_rank", "low"): 307,
                ("mass_rank", "high"): 481,
                ("mass_rank_sps", "low"): 265,
                ("mass_rank_sps", "high"): 348,
            },
        )
        self.assertGreater(
            float(
                one("wang_gap", selection="mass_rank", statistic="mean")[
                    "low_minus_high"
                ]
            ),
            0.36,
        )
        self.assertLess(
            abs(
                float(
                    one("wang_gap", selection="mass_rank_sps", statistic="mean")[
                        "low_minus_high"
                    ]
                )
            ),
            0.04,
        )

    def test_injected_clock(self):
        for t, tau in ((8, 0.8), (1.2, 1.0), (12.0, 0.12)):

            def sfr(u):
                return u * np.exp(-u / tau)

            expected = quad(lambda u: (t - u) * sfr(u), 0, t)[0] / quad(sfr, 0, t)[0]
            self.assertAlmostEqual(mass_weighted(t, tau), expected, places=10)
        r = one("wang_injection", sample="synchronized", method="reweighted")
        self.assertEqual(r["n"], "4096")
        self.assertLess(float(r["bias"]), -2.9)
        self.assertLess(float(r["cover_196"]), 0.64)
        a = one("wang_injection", sample="synchronized", method="age_scale")
        self.assertLess(abs(float(a["bias"])), 0.6)

    def test_all_histories(self):
        predictions = rows("wang_predictions")
        self.assertEqual(len(predictions), 4256)
        for panel in "des", "des_step":
            keys = [
                r["model"]
                for prefix in ("fits/", "roots/")
                for r in rows(prefix + panel)
            ]
            self.assertEqual(
                Counter(keys),
                Counter(r["model"] for r in predictions if r["panel"] == panel),
            )
        self.assertLess(max(float(r["interpolation_error"]) for r in predictions), 1e-7)
        self.assertGreater(min(float(r["published_eight"]) for r in predictions), 24.44)

    def test_receipt_controls(self):
        checks = {r["case"]: r for r in rows("wang_audits")}
        self.assertEqual(len(checks), 24)
        self.assertEqual(checks["identity"]["status"], "identities")
        self.assertEqual(checks["overlap"]["status"], "incomplete")
        for mode in "published", "reselect":
            self.assertEqual(
                checks["ordered_" + mode]["status"],
                "contradicted" if mode == "published" else "consistent",
            )
            self.assertEqual(checks["unlinked_" + mode]["status"], "incomplete")
            shifted = checks["free_formation_" + mode]
            self.assertEqual(shifted["status"], "consistent")
            self.assertAlmostEqual(
                float(shifted["prediction"])
                - float(checks["clock_lcdm_" + mode]["prediction"]),
                float(shifted["witness_shift"]),
                places=7,
            )
            for r in checks.values():
                if r["noise"] != mode or not r["chi2"]:
                    continue
                chi = (
                    (float(r["measured"]) - float(r["prediction"])) / float(r["sigma"])
                ) ** 2
                self.assertAlmostEqual(chi, float(r["chi2"]), places=5)
                self.assertEqual(
                    r["status"], "contradicted" if chi > 9 else "consistent"
                )
