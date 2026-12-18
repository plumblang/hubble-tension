"""Regress the archived or freshly generated science tables. Never write to the archive."""

import csv
import json
import os
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from allknots import Full
from direct import P95, ShapePair, samples
from joint import CASES, MAIN, MODELS, Bench, remove
from predictions import FOREST_CUT
from releases import HERE, LOW

OUT = Path(os.environ.get("RATIO_OUT", HERE / "results"))
CACHE = os.environ.get("RATIO_CACHE")
STD = Path(os.environ.get("PLUMB_STD", HERE.parents[3] / "plumb/std"))


def table(name):
    with (OUT / (name + ".csv")).open() as src:
        rows = csv.DictReader(src)
        if len(rows.fieldnames) != len(set(rows.fieldnames)):
            raise ValueError(name)
        data = list(rows)
        if any(None in r or None in r.values() for r in data):
            raise ValueError(("row length", name))
        return data


def item(name, **query):
    found = [r for r in table(name) if all(r[k] == v for k, v in query.items())]
    if len(found) != 1:
        raise ValueError((name, query, len(found)))
    return found[0]


class Study(unittest.TestCase):
    def test_sources(self):
        inputs = table("sources")
        self.assertEqual(len(inputs), 2072)
        self.assertEqual(len({r["file"] for r in inputs}), len(inputs))
        for r in inputs:
            self.assertRegex(r["sha256"], "^[0-9a-f]{64}$")

    def test_native_versus_target(self):
        r = item("ratios", data="dr2_narrow")
        self.assertAlmostEqual(float(r["R"]), 13.029 / 19.45534918)
        self.assertAlmostEqual(float(r["lo95"]), 0.625736402, places=7)
        self.assertAlmostEqual(float(r["target0to2_lo95"]), 0.616381914, places=7)
        self.assertEqual(r["z_high"], "1.49")
        r = item("ratios", data="dr2")
        self.assertAlmostEqual(float(r["R"]), 0.65879052)
        raw = item("ratios", data="dr1_vac")
        approx = item("ratios", data="dr1_fs_bao")
        self.assertLess(abs(float(raw["R"]) - float(approx["R"])), 0.00001)
        ap = item("ap_limits", sample="eq2", endpoints="target", inputs="centres")
        self.assertAlmostEqual(float(ap["lower"]), 0.66015209)
        joint = item(
            "contrast",
            pair="narrow",
            sample="pp",
            log_radius="0.32",
            cancel_surveys="0",
            mode="local",
        )
        self.assertAlmostEqual(float(joint["centre"]), 0.70464853)

    def test_fits(self):
        self.assertEqual(len(MODELS), 2128)
        for sample in MAIN:
            for case in CASES:
                data = table(f"fits/{case}_{sample}")
                self.assertEqual(
                    Counter(r["model"] for r in data), Counter(MODELS.keys())
                )
                for r in data:
                    self.assertLess(float(r["direct_gap"]), 1.0e-5)
                    self.assertTrue(float(r["amp"]) > 0 and float(r["R"]) > 0)
                    self.assertTrue(
                        np.isclose(
                            float(r["chi2"]),
                            sum(float(r[k]) for k in ("sn", "cc", "geometry")),
                            rtol=5.0e-9,
                        )
                    )
            fits = table("fits/expanded_" + sample)
            self.assertEqual(
                min(fits, key=lambda r: float(r["Q"]))["model"],
                "lcdm" if sample == "des_step" else "cpl",
            )
        c = item("fits/expanded_des_step", model="cpl")
        self.assertAlmostEqual(float(c["p1"]), 0.01, places=6)
        lcdm = item("fits/expanded_des_step", model="lcdm")
        self.assertAlmostEqual(
            float(lcdm["chi2"]) - float(c["chi2"]), 0.73246, places=4
        )
        self.assertAlmostEqual(float(lcdm["step"]), 0.03464937, places=6)
        for s in MAIN:
            w = item(
                "step_limit",
                geometry_set="expanded",
                cap="0" if s == "des" else "0.08",
                model="lcdm",
            )
            self.assertAlmostEqual(
                float(w["chi2"]),
                float(item("fits/expanded_" + s, model="lcdm")["chi2"]),
                places=4,
            )

    def test_restored(self):
        found = {}
        for s in MAIN:
            found[s] = {
                r["model"]
                for r in table("recovery")
                if r["panel"] == s and r["first"] == "none"
            }
        self.assertEqual([len(found[s]) for s in MAIN], [81, 54])
        self.assertEqual(len(found["des"] & found["des_step"]), 39)
        for r in table("forest_refit"):
            self.assertGreaterEqual(float(r["training_loss"]), -0.0001)
            self.assertLessEqual(float(r["total_increase"]), float(r["frozen"]) + 0.001)
        for k in ("p1_148", "b4_05_12345"):
            f = item("forest_refit", panel="des_step", model=k)
            self.assertGreater(float(f["frozen"]), FOREST_CUT)
            self.assertLess(float(f["total_increase"]), 2.0)

    def test_receipts(self):
        rows = table("comparisons")
        self.assertEqual(
            Counter(r["result"] for r in rows),
            Counter(
                compared=7626,
                conflict=22166,
                incompatible_conditioning=2,
                unknown_dataset_dependence=2,
            ),
        )
        subset = [r for r in rows if r["batch"].startswith("selected_")]
        self.assertEqual(subset, table("selected"))
        actual = {
            (r["sample"], r["model"], r["training"], r["test"]): r["result"]
            for r in rows
        }
        self.assertEqual(len(actual), len(rows))
        for s in MAIN:
            self.assertEqual(
                actual[s, "constant", "absent_pair", "radial_pair"], "conflict"
            )
            self.assertEqual(
                actual[s, "lcdm", "absent_pair", "radial_pair"], "compared"
            )
        base = OUT / "proofs" if (OUT / "proofs").is_dir() else HERE / "native"
        for name, group in [
            (k, [r for r in subset if r["batch"] == k])
            for k in ("selected_des", "selected_des_step")
        ] + [("bounds", table("bounds"))]:
            receipt = json.loads((base / name / "proof/receipt.json").read_text())
            self.assertEqual(len(group), len(receipt["body"]["findings"]))
            self.assertEqual(
                {r.get("sha256", r.get("body_sha256")) for r in group},
                {receipt["envelope"]["body_sha256"]},
            )

    def test_survey_splits(self):
        peak = table("peak_validation")
        self.assertEqual(len(peak), 2000)
        self.assertEqual({int(r["mock"]) for r in peak}, set(range(501, 1001)))
        self.assertLess(
            max(float(r["count_gap"]) for r in table("peak_templates")), 1e-14
        )
        self.assertEqual(item("peak_ratio", fit="base")["clipped3p84"], "1")
        self.assertEqual(item("peak_extend", fit="base")["hit3p84"], "1")
        self.assertAlmostEqual(
            float(item("lens_reference", quantity="H0")["q50"]), 73.333, places=2
        )
        self.assertEqual(
            sum(r["paper_cut"] == "retained" for r in table("frb_overlap")), 95
        )
        self.assertEqual(
            sum(r["prefer_a118"] == "1" for r in table("gamma_overlap")), 156
        )
        self.assertEqual(len(table("draws")), 1536)
        for name, n in [("no_step", 108), ("missed_step", 389), ("profiled", 443)]:
            self.assertEqual(
                int(item("optimism", scenario=name, metric="raw_gain")["count"]), n
            )

    def test_witnesses_and_forecast(self):
        a = item("witnesses", sample="des_step", imitate="b4_05_12345", low_share="0")
        self.assertLess(float(a["d2"]), 1.36)
        self.assertEqual(float(a["d2_sn"]), 0.0)
        self.assertGreater(float(a["optimal_error"]), 0.279)
        self.assertTrue(float(a["min_null"]) < 0 < float(a["max_null"]))
        for r in table("precision"):
            c = float(r["refit_sigma"])
            diff = abs(float(r["revised"]) - float(r["actual"]))
            d = float(r["training_excess"])
            self.assertLessEqual(c, float(r["frozen_sigma"]) + 1e-7)
            if c == 0:
                self.assertLess(diff, 1e-6)
                self.assertLessEqual(d, 9.0)
            else:
                self.assertAlmostEqual(d + (diff / c) ** 2, 9.0, delta=0.0002)
        q = item(
            "precision",
            truth="lcdm",
            tested="b4_05_12345",
            kind="H_ratio",
            z="0.7",
            end="1.5",
            sample="des_step",
        )
        self.assertEqual(float(q["refit_sigma"]), 0.0)
        self.assertLess(float(q["training_excess"]), 3.0)


@unittest.skipUnless(CACHE, "Set RATIO_CACHE to check original inputs")
class Real(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.args = SimpleNamespace(out=OUT, cache=Path(CACHE), std=STD, offline=True)
        cls.b = Bench(cls.args)

    def test_shape_projection(self):
        for p in samples(self.args):
            if isinstance(p, ShapePair):
                for R in p.bounds(P95):
                    score, y = p.project(R)
                    v, a, w, b = y
                    self.assertAlmostEqual(score, P95)
                    self.assertAlmostEqual(
                        R, w / v * np.cbrt((b / a) ** 2 * p.z[0] / p.z[1])
                    )
                    d = p.y - y
                    self.assertAlmostEqual(d @ np.linalg.solve(p.c, d), score)

    def test_omission(self):
        for k, zs in [("absent_pair", [LOW, 1.49]), ("absent_forest", [2.33])]:
            d = self.b.blocks["narrow"]
            cut = self.b.blocks[k]
            np.testing.assert_array_equal(cut.cov, remove(d, zs).cov)
            self.assertFalse(np.any(np.isin(cut.z, zs)))
            self.assertEqual(len(cut.z), len(d.z) - 2 * len(zs))

    def test_full_history_derivative_and_replay(self):
        entries = table("full_paths")
        for sample in ("des_step", "pp", "union18"):
            p = Full(self.b, sample)
            t = p.initial(0.89)
            v = np.random.default_rng(31).normal(size=len(t))
            e = 1e-5
            numerical = (p.state(t + e * v)[0] - p.state(t - e * v)[0]) / (2 * e)
            self.assertAlmostEqual(numerical, p.state(t)[1] @ v, delta=0.0003)
            for x in table("full_shape"):
                if x["sample"] != sample:
                    continue
                rows = [
                    r
                    for r in entries
                    if r["sample"] == sample and r["target"] == x["target"]
                ]
                self.assertEqual(len(rows), p.n)
                np.testing.assert_allclose([float(r["z0"]) for r in rows], p.z[:-1])
                w = np.array([r[k] for k in ("mean_slope", "mix") for r in rows], float)
                state = p.state(w, True)
                p.audit(state)
                self.assertAlmostEqual(float(x["chi2"]), state.cost, places=5)
                self.assertAlmostEqual(float(x["R"]), state.R, places=8)
