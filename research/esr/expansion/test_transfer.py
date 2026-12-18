"""Regression checks for the exploratory comparisons after selection."""

import unittest

from forecasts import Forecast
from monotone import forms
from test_search import rows
import numpy as np


class Retrospective(unittest.TestCase):
    def test_omissions(self):
        table = rows("transfer")
        self.assertEqual(len(table), 2128)
        self.assertEqual(len({row["model"] for row in table}), len(table))
        for row in table:
            gains = []
            for key in ("des", "des_step"):
                losses = [
                    float(row[key + "_" + block]) for block in ("sn", "clocks", "lya")
                ]
                gains.extend(losses)
                self.assertGreaterEqual(max(losses), -1e-5)
            self.assertAlmostEqual(max(gains), float(row["worst"]), places=5)
            self.assertEqual(float(row[row["where"]]), float(row["worst"]))
            if 1e-5 < float(row["worst"]) <= 1:
                for key in ("des", "des_step"):
                    self.assertLess(float(row[key + "_chi2"]), 0)
                    self.assertGreater(float(row[key + "_Q"]), 0)

    def test_interactive_series(self):
        from explore import LABELS, data
        from test_search import OUT

        expected = {r["model"]: r for r in rows("transfer")}
        for panel, key in zip(data(OUT), ("des", "des_step"), strict=True):
            for entry, label in zip(panel, LABELS, strict=True):
                self.assertEqual(entry["name"], LABELS[label])
                self.assertEqual(len(entry["rate"]), 251)
                spans = np.asarray(entry["spans"])
                self.assertEqual(spans.shape, (3, 3, 2))
                widths = spans[:, :, 1] - spans[:, :, 0]
                self.assertTrue(np.all(widths > 0))
                self.assertTrue(np.all(np.diff(widths, axis=0) < 0))
                if label == "lcdm" and key == "des":
                    np.testing.assert_allclose(
                        spans[0, 1:], [[595.27, 678.72], [622.76, 661.01]], atol=0.005
                    )
                    np.testing.assert_allclose(
                        spans[2, 2], [634.07, 648.27], atol=0.005
                    )

                self.assertGreater(min(entry["rate"]), 0)
                row = expected[label]
                self.assertAlmostEqual(
                    entry["age"] / 1000, float(row[key + "_dt_Gyr"]), places=9
                )
                for field, col in (("chi", "chi2"), ("Q", "Q"), ("lya", "lya")):
                    self.assertAlmostEqual(
                        entry[field] - panel[0][field],
                        float(row[key + "_" + col]),
                        delta=2e-6,
                    )
                for r in rows("heldout"):
                    if r["panel"] == key and r["model"] == label and r["omit"] == "lya":
                        self.assertAlmostEqual(
                            entry["lya"], float(r["conditional_chi2"]), delta=2e-6
                        )

    def test_clock_plot(self):
        from explore import LABELS, clocks
        from test_search import OUT

        for panel, (n, anchored, refitted) in zip(
            clocks(OUT), ((180, 8, 151), (203, 53, 176)), strict=True
        ):
            self.assertEqual(len(panel), n)
            self.assertCountEqual([r[0] for r in panel if r[0]], LABELS.values())
            with_disks = 0
            for _, h, t, best, w, lo, hi, found in panel:
                required = h * t / 680
                self.assertTrue(40 <= required <= 110)
                self.assertLess(w * ((required - best) ** 2 - (h - best) ** 2), 3.55)
                if lo <= required <= hi:
                    with_disks += 1
                    self.assertTrue(found)
            self.assertEqual(with_disks, anchored)
            self.assertEqual(sum(r[-1] for r in panel), refitted)

    def test_profiles(self):
        summaries = rows("near_profiles")
        self.assertEqual(len(summaries), 240)
        labels = {r["model"] for r in rows("transfer") if 1e-5 < float(r["worst"]) <= 1}
        self.assertEqual({r["model"] for r in summaries}, labels | {"lcdm"})

        def index(r):
            return (
                r["panel"],
                r["model"],
                r["observable"],
                r["z"],
                r["end"],
                r["budget"],
            )

        table = {index(r): r for r in summaries}
        for row in rows("forecasts"):
            if row["model"] == "lcdm":
                self.assertEqual(table[index(row)], row)
        for row in rows("near_fits"):
            if row["model"] != "p1_148":
                self.assertAlmostEqual(
                    float(row["delta_chi2"]) + float(row["cost_to_exact_lcdm"]),
                    0,
                    places=7,
                )
                if row["panel"] == "des_step":
                    self.assertLess(float(row["cost_to_exact_lcdm"]), 0.35)
                else:
                    self.assertEqual(row["active"], "p2_17")
            else:
                self.assertEqual(
                    row["active"], "p1_48" if row["panel"] == "des" else "p1_18"
                )
        models = forms()
        witnesses = rows("near_points")
        self.assertEqual(len(witnesses), 480)
        for r in witnesses:
            t = table[index(r)]
            self.assertEqual(t[r["edge"]], r["value"])
            self.assertLessEqual(float(r["cost"]), float(r["budget"]) + 1e-5)
            if r["model"] != "lcdm":
                m = models[r["model"]]
                params = np.array(
                    [float(r[k]) for k in ("h", "p1", "p2", "p3") if r[k]]
                )
                q = Forecast(r["observable"], float(r["z"]), float(r["end"]))
                value, _ = q.operator(m)(params)
                self.assertAlmostEqual(value, float(r["value"]), delta=1e-6)
        for row in summaries:
            name, m, kind, z, end, budget = index(row)
            if m == "p1_148" and kind == "H_ratio" and z == "0.7":
                ref = table[("des_step", "lcdm", kind, z, end, budget)]
                self.assertEqual(float(row["lo"]) > float(ref["hi"]), budget == "1")

    def test_radial_pairs(self):
        forecasts = rows("root_pairs")
        self.assertEqual(len(forecasts), 6 * 520)
        self.assertEqual(len({(v["training"], v["model"]) for v in forecasts}), 6 * 520)
        for v in forecasts:
            if v["sample"] == "eboss":
                self.assertFalse(v["above_lcdm"])
                self.assertFalse(v["conditional_full_pair_chi2"])
            elif v["model"] == "p2_1":
                self.assertAlmostEqual(float(v["above_lcdm"]), 0, delta=1e-6)
            elif v["model"] == "p1_148":
                self.assertEqual(float(v["above_lcdm"]) < 0, v["sample"] == "desi")

    def test_offset_cases(self):
        def passed(files):
            return {
                r["model"]
                for f in files
                for r in rows(f)
                if r["status"] == "consistent"
            }

        common = passed(["menu_audits", "monotone_audits"])
        shifted = passed(["offset_audits"])
        self.assertEqual(
            (len(common), len(shifted), len(common & shifted)), (180, 203, 177)
        )
        offset = rows("offset_audits")
        self.assertEqual(
            {r["model"] for r in offset}, set(r["model"] for r in rows("transfer"))
        )
        for r in offset:
            self.assertEqual(len(r["body_sha256"]), 64)
            self.assertLess(float(r["max_score_diff"]), 1e-5)
            self.assertEqual(r["status"] == "consistent", not r["first_conflict"])
        for r in rows("transfer"):
            if float(r["worst"]) <= 1:
                self.assertIn(r["model"], common & shifted)

    def test_radial_reductions(self):
        expected = {
            (r["training"], r["extraction"], r["model"]): r for r in rows("eboss")
        }
        native = rows("dr16_audits")
        self.assertEqual(len(expected), 2 * 2 * 2128)
        self.assertEqual(len(native), len(expected))
        failures = set()
        for r in native:
            key = (r["training"], r["extraction"], r["model"])
            e = expected.pop(key)
            chi = float(e["radial_chi2"])
            self.assertLessEqual(float(e["min_abs_pull"]), abs(float(e["pull_zero"])))
            self.assertLessEqual(abs(float(e["pull_zero"])), float(e["max_abs_pull"]))
            self.assertAlmostEqual(chi, float(e["pull_zero"]) ** 2, delta=2e-6)
            self.assertLessEqual(chi, float(e["joint_chi2"]) + 1e-6)
            self.assertEqual(chi > 9, r["outcome"] == "conflict")
            for k in ("lower", "upper"):
                self.assertAlmostEqual(float(r[k]), chi, delta=1e-5)
            if chi > 9:
                failures.add(r["model"])
        self.assertEqual(len(failures), 1490)
        self.assertEqual(len({r["body_sha256"] for r in native}), 134)
        refits = rows("eboss_refits")
        self.assertEqual(len(refits), 72)
        for r in refits:
            self.assertLessEqual(float(r["radial_chi2"]), float(r["budget"]) + 1e-6)
            self.assertGreaterEqual(float(r["cost"]), -1e-5)

    def test_repaired(self):
        from histories import menu
        from recovery import ratio

        models = {**menu(), **forms()}
        before = {
            (r["training"], r["model"])
            for r in rows("dr16_audits")
            if r["outcome"] == "conflict"
        }
        after = {
            (r["training"], r["model"], r["extraction"]): r
            for r in rows("dr16_recovered")
        }
        self.assertEqual(len(after), 3942)
        recovered = rows("eboss_recovery")
        self.assertEqual(len(recovered), 4256)
        passed = {
            r["model"]
            for r in rows("menu_audits") + rows("monotone_audits")
            if r["status"] == "consistent"
        }
        passed &= {
            r["model"] for r in rows("offset_audits") if r["status"] == "consistent"
        }
        spent = dict.fromkeys(passed, 0)
        for r in recovered:
            key = (r["training"], r["model"])
            self.assertEqual(key in before, r["status"] != "inside")
            if r["status"] in ("outside_box", "fixed_shape"):
                self.assertNotIn(r["model"], passed)
                continue
            if r["status"] == "refit":
                for source in ("bao", "plus"):
                    check = after.pop((*key, source))
                    self.assertEqual(check["outcome"], "compared")
                    self.assertAlmostEqual(
                        float(check["upper"]), float(r[source + "_chi2"]), places=5
                    )
            m = models[r["model"]]
            a, b, _ = m.box()
            t = np.array(
                [float(r["h"]), *[float(r[f"p{i}"]) for i in range(1, len(a))]]
            )
            self.assertTrue(np.all((a <= t) & (t <= b)))
            self.assertAlmostEqual(ratio(m, t), float(r["new_ratio"]), places=8)
            self.assertLess(abs(float(r["direct_error"])), 1e-5)
            if r["model"] in passed:
                spent[r["model"]] = max(spent[r["model"]], float(r["training_cost"]))
        self.assertFalse(after)
        self.assertEqual(
            [sum(v > x for v in spent.values()) for x in (0, 1, 9)], [65, 3, 0]
        )
        self.assertAlmostEqual(max(spent.values()), 3.39445, places=5)

    def test_box_certificates(self):
        from dr16 import Z
        from histories import menu
        from itertools import product
        from observations import HERE
        import json
        from radial import endpoints

        table = rows("box_failures")
        names = set(r["model"] for r in table)
        self.assertEqual(len(names), 448)
        for name in ("des_late", "des_late_step"):
            self.assertEqual(
                names,
                {
                    r["model"]
                    for r in rows("eboss_recovery")
                    if r["training"] == name and not r["new_ratio"]
                },
            )
        checks = rows("box_checks")
        self.assertEqual(len(checks), 454)
        self.assertEqual(
            {
                r["claim"].removeprefix("exclude_")
                for r in checks
                if r["claim"].startswith("exclude_")
            },
            names,
        )
        models = {**menu(), **forms()}
        ratios = {}
        for key in names:
            m = models[key]
            lo, hi, _ = m.box()
            # Positive linear-fractional maps or their powers reach extrema
            # at corners. Independent check using the fitted model API.
            self.assertLessEqual(len(lo), 4)
            values = []
            for t in product(*zip(lo, hi, strict=True)):
                x = m.evaluate(Z, np.array(t))[0]
                values.append(x[1] / x[0])
            ratios[key] = np.array([min(values), max(values)])
        for key, zero, wide in (("plus", 447, 317), ("bao", 354, 263)):
            folder = HERE / "dr16" / "selected"
            v = json.loads((folder / (key + ".table.json")).read_text())["rows"]
            y = np.array([float(e["values"]["value"]) for e in v[::-1]])
            cov = np.array(
                json.loads((folder / (key + ".cov.json")).read_text())["entries"], float
            )[::-1, ::-1]
            self.assertEqual(int(np.count_nonzero(cov)), 2)
            a, b = np.sqrt(np.diag(cov))
            for label, n, (lo, hi) in (
                ("zero", zero, endpoints(y, cov, 9)),
                (
                    "wide",
                    wide,
                    ((y[0] - 3 * a) / (y[1] + 3 * b), (y[0] + 3 * a) / (y[1] - 3 * b)),
                ),
            ):
                flagged = {r["model"] for r in table if r[key + "_" + label] == "1"}
                self.assertEqual(len(flagged), n)
                self.assertEqual(
                    flagged, {k for k, (u, v) in ratios.items() if u > hi or v < lo}
                )

    def test_scalar_completions(self):
        from nested import Rolling
        from types import SimpleNamespace

        self.assertEqual(len(rows("nested_proof")), 8)
        self.assertEqual(len(rows("nested_quasar")), 12)
        for name in ("des", "des_step"):
            r = next(v for v in rows("roots/" + name) if v["model"] == "p2_17")
            h, m, b = [float(r[k]) for k in ("h", "b1", "b2")]
            f = SimpleNamespace(model=forms()["p2_17"], theta=np.array([h, m, b]))
            bg = Rolling("p2_17", f, m)
            for v in rows("nested_field"):
                if v["panel"] != name:
                    continue
                z = float(v["z"])
                F, om, s, u, g, mass, V, P = bg.coefficients(-np.log1p(z))
                self.assertAlmostEqual(
                    F**-0.5, f.model.evaluate([z], f.theta)[0][0], places=11
                )
                self.assertAlmostEqual(mass, float(v["mass2_H2"]), places=7)
                self.assertAlmostEqual(P, b / (3 * (1 + z)), places=10)
                self.assertAlmostEqual(P + 2 * V, 2 * float(v["rho"]), places=8)
                self.assertAlmostEqual((0.5 + s + 3 - s) * u + g, 0.0, places=9)
            with self.assertRaises(ValueError):
                Rolling("p2_17", f, m + 0.01).coefficients(0.0)
        modes = rows("nested_modes")
        self.assertEqual(len(modes), 384)
        self.assertLess(
            max(
                abs(float(r["relative_change"]))
                for r in modes
                if float(r["k_h_Mpc"]) >= 0.01
            ),
            0.00038,
        )
        for expected in rows("quasar")[:3]:
            reported = next(
                r
                for r in rows("nested_quasar")
                if r["panel"] == "des"
                and r["model"] == "lcdm"
                and r["initial_f"] == expected["initial_f"]
            )
            self.assertEqual(reported["pull"], expected["pull"])
