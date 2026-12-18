"""Recheck the simultaneous survey screens, witnesses and experimental design."""

import json
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.stats import chi2

from accommodate import Bounds
from cross_survey import TRAINING, intersect, limits, piecewise, terms
from joint import MAIN, Bench
from releases import HERE, MODELS
from ruler_profile import Geometry
from test_study import CACHE, OUT, STD, item, table


class Extended(unittest.TestCase):
    def test_pins(self):
        files = []
        for name, n in (
            ("sources", 2072),
            ("additional_sources", 6),
            ("candle_sources", 28),
            ("cluster_sources", 4020),
        ):
            source = table(name)
            self.assertEqual(len(source), n)
            for r in source:
                self.assertRegex(r["sha256"], "^[0-9a-f]{64}$")
                files.append(r["file"])
        self.assertEqual(len(files), len(set(files)))

    def test_allowed_intervals(self):
        self.assertEqual(
            piecewise(np.arange(5.0), np.array([1, 0, 1, 0, 1]), 0.5),
            [(0.5, 1.5), (2.5, 3.5)],
        )
        self.assertEqual(intersect([(0, 1), (2, 5)], [(1, 3)]), [(1, 1), (2, 3)])
        p, q, y = np.array([1.0, 0]), np.array([0.0, 4]), np.array([2.0, 2.0])
        a, c, possible = limits(p, q, y, 1.0)
        self.assertAlmostEqual(a, 2.0)
        self.assertAlmostEqual(c, 0.0)
        for end in possible[0]:
            self.assertAlmostEqual(np.linalg.norm(p * end + q / end - y), 1.0)
        a, c, region = limits(0 * p, 0 * q, y, 1.0)
        self.assertIsNone(a)
        self.assertEqual(region, [])

    def test_no_independent_votes(self):
        judgements = table("shared")
        self.assertEqual(len(judgements), 2 * len(TRAINING) * len(MODELS))
        masks = {}
        for s, expected in zip(
            MAIN, [[4, 35, 176, 228, 228], [53, 46, 209, 262, 261]], strict=True
        ):
            data = [x for x in judgements if x["sample"] == s]
            for k, n in zip(TRAINING, expected, strict=True):
                successes = {
                    r["model"]
                    for r in data
                    if r["training"] == k and r["status"] == "witness"
                }
                self.assertEqual(len(successes), n)
                masks[s, k] = successes
            for row in data:
                if row["status"] == "witness":
                    self.assertLessEqual(float(row["low"]), float(row["shared"]))
                    self.assertGreaterEqual(float(row["high"]), float(row["shared"]))
                else:
                    self.assertTrue(row["original_fail"])
        self.assertEqual(
            masks["des", "absent_rulers"] & masks["des_step", "absent_rulers"],
            {"b2_10_a", "b2_12_c"},
        )
        self.assertFalse(set.intersection(*masks.values()))

    def test_overlapping_bands(self):
        r = table("marginal_fit")
        self.assertEqual(len(r), 5 * len(MODELS))
        self.assertNotIn("open", {x["result"] for x in r})
        counts = Counter(x["group"] for x in r if x["result"] != "witness")
        self.assertEqual(
            counts,
            Counter(official=1292, narrow=1254, expanded=1272, chain=1267, survey=1417),
        )
        self.assertEqual(sum(t["group"] == "survey" for t in table("marginal_box")), 33)
        a = table("atlas")
        self.assertEqual(len(a), 4256)
        self.assertEqual(
            sum(x["marginal_excluded_in"].count("|") == 4 for x in a), 2 * 1247
        )
        self.assertEqual(sum(int(x["pair_excluded_both_any_rho"]) for x in a), 2 * 421)
        self.assertFalse(any(x["table_wins_both"] == "1" for x in a))
        self.assertEqual(
            {x["model"] for x in a if x["chain_wins_both"] == "1"}, {"b4_05_12345"}
        )

    def test_shared_fit(self):
        q = table("accommodation")
        self.assertEqual(len(q), 24)
        self.assertEqual({x["result"] for x in q}, {"witness"})
        for x in q:
            self.assertGreaterEqual(float(x["loss"]), -1.0e-6)
            self.assertAlmostEqual(
                float(x["chi2"]) - float(x["old_chi2"]), float(x["loss"]), places=5
            )
            self.assertGreater(float(x["margin"]), 0)
        for s in MAIN:
            data = [r for r in q if r["sample"] == s]
            self.assertEqual(min(data, key=lambda r: float(r["Q"]))["model"], "lcdm")
        ref = item("ruler_profile", scale="any", case="common")
        self.assertGreater(float(ref["forest_min"]), float(ref["gaussian_max"]))
        for rule, v, delta in [("any", 0.0954, 0.00556), ("low", 1.20927, 0.01989)]:
            self.assertAlmostEqual(
                float(
                    item("ruler_profile", scale=rule, case="common_refit")[
                        "change_common"
                    ]
                ),
                v,
                places=4,
            )
            self.assertAlmostEqual(
                float(
                    item("ruler_profile", scale=rule, case="step_transition")["shift"]
                ),
                delta,
                places=4,
            )

    def test_approximation(self):
        spec = item("approximation", fit="table_des_step_scaled")
        self.assertLess(float(spec["upper"]), 0.00055)
        self.assertGreater(float(spec["lower"]), 0.000548)
        self.assertAlmostEqual(float(spec["cost"]), 3.359057, places=5)
        for true, rival, sig in [
            ("lcdm", "b4_05_12345", 0.00021385),
            ("b4_05_12345", "lcdm", 0.01038068),
        ]:
            row = item(
                "window_design",
                source="table",
                design="uniform",
                weights="equal",
                truth=true,
                rival=rival,
            )
            self.assertEqual(int(row["used"]), 12)
            self.assertAlmostEqual(float(row["per_bin"]), sig, places=7)

    def test_claims(self):
        root = OUT / "proofs" if (OUT / "proofs").is_dir() else HERE / "native"
        for sub, stem in [
            ("grids", "grids"),
            ("shared", "shared_native"),
            ("approximation", "approximation_proof"),
            ("transition", "transition"),
            *(
                ("bands/" + key, "bands_" + key)
                for key in ("chain", "official", "narrow", "expanded", "survey")
            ),
        ]:
            f = json.loads((root / sub / "proof/receipt.json").read_text())
            rows = table(stem)
            self.assertEqual(len(rows), len(f["body"]["findings"]))
            field = "sha256" if "sha256" in rows[0] else "body_sha256"
            self.assertEqual({r[field] for r in rows}, {f["envelope"]["body_sha256"]})
        self.assertEqual(
            Counter(x["result"] for x in table("grids")),
            Counter(compared=149, conflict=18, domain_violation=13),
        )
        rows = table("shared_native")
        self.assertEqual(len(rows), 644)
        self.assertEqual(
            sum(x["kind"] == "refit" and x["result"] == "compared" for x in rows), 552
        )
        self.assertEqual(
            [
                x["test"]
                for x in rows
                if x["kind"] == "frozen"
                and x["model"] == "lcdm"
                and x["result"] == "conflict"
            ],
            ["lya"],
        )


@unittest.skipUnless(CACHE, "needs the input releases")
class Derivatives(unittest.TestCase):
    def test_geometry(self):
        args = SimpleNamespace(out=OUT, cache=Path(CACHE), std=STD, offline=True)
        g = Geometry(Bench(args))
        bounds = Bounds(g)
        for k in ("lcdm", "b4_05_12345", "p1_148"):
            model = MODELS[k]
            x = np.r_[model.box()[2], 29.78532]
            f = bounds.pool.at(model)

            def observed(t, f=f):
                return bounds.scores(t, f)[0]

            data, j = bounds.scores(x, f)
            eps = 5.0e-7
            approx = np.array(
                [
                    (observed(x + d) - observed(x - d)) / (2 * eps)
                    for d in eps * np.eye(len(x))
                ]
            ).T
            np.testing.assert_allclose(approx, j, rtol=2.0e-5, atol=1.0e-5)
            r, d = model.evaluate(g.z, x[:-1])
            for a, (key, v, h, cut) in zip(data[:19], g.tests, strict=True):
                p, q, y = terms(key, v, r[h], d[h])
                self.assertAlmostEqual(
                    np.linalg.norm(x[-1] * p + q / x[-1] - y) ** 2,
                    cut * (1.0 - a),
                    places=5,
                )
                self.assertAlmostEqual(
                    chi2.sf(cut, len(v.y)), 0.00269979606326, places=9
                )
