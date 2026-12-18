"""Regression checks for the independent reductions and continuous-parameter certificates."""

import json
import unittest
from collections import Counter, defaultdict

from cover_proof import covering
from family import PANELS
from releases import HERE, MODELS
from test_study import OUT, item, table


class Reductions(unittest.TestCase):
    def test_supplement_controls(self):
        c = table("chain_check")
        self.assertEqual(len(c), 112)
        self.assertEqual(
            sum(int(r["rows"]) for r in c if r["tracer"] == "lrg_z0"), 174901
        )
        self.assertLess(max(float(r["sum_gap"]) for r in c), 1.1e-6)
        self.assertLess(max(float(r["recovered_max"]) for r in c), 5e-5)
        external = [r for r in c if (r["family"], r["chain"]) != ("base_w_wa", "1")]
        eq2 = [r for r in external if (r["group"], r["tracer"]) == ("rebin", "eq2")]
        self.assertEqual(len(eq2), 7)
        self.assertGreater(min(float(r["nominal_rms"]) for r in eq2), 0.06)
        self.assertLess(max(float(r["recovered_rms"]) for r in eq2), 3e-6)
        self.assertAlmostEqual(
            float(item("chain_ratio", input="reported")["R"]),
            float(item("ratios", data="dr2_narrow")["R"]),
            places=9,
        )
        self.assertAlmostEqual(
            float(item("chain_ratio", input="recovered")["R"]), 0.672249884, places=8
        )

    def test_reserved_seven(self):
        for pre, expected in [
            ("", [12, 2, 0, 3, 0, 0]),
            ("chain_", [10, 1, 1, 4, 0, 0]),
        ]:
            r = table(pre + "reserved_wins")
            self.assertEqual({t["model"] for t in r}, set(MODELS))
            self.assertEqual(
                [
                    sum(int(t[k]) for t in r)
                    for k in (
                        "common",
                        "offset",
                        "both",
                        "joint_both",
                        "plus_no_bao",
                        "all",
                    )
                ],
                expected,
            )
        self.assertEqual(
            [r["model"] for r in table("chain_reserved_wins") if r["both"] == "1"],
            ["b4_05_12345"],
        )
        t = {
            (v["model"], v["code"]): float(v["forest"])
            for v in table("bin_changes")
            if v["sample"] == "des_step"
        }
        for i in (0, 8, 15):
            self.assertEqual(t["lcdm", str(i)] > t["b4_05_12345", str(i)], i > 0)
        d = table("decisions")
        self.assertEqual(
            Counter(r["radial"] for r in d),
            Counter(still_over=2323, within=1136, recovered=797),
        )
        self.assertEqual(len({(r["sample"], r["model"]) for r in d}), 2 * len(MODELS))
        for r in d:
            self.assertAlmostEqual(
                float(r["total"]),
                float(r["residual"]) + float(r["training_loss"]),
                delta=1e-5,
            )

    def test_alternatives_are_not_combined(self):
        for stem in ("reserved_", "chain_reserved_", "radial_"):
            rows = table(stem + "checks")
            self.assertEqual(
                [r for r in rows if r["batch"].startswith("selected_")],
                table(stem + "selected"),
            )
            blocked = Counter(r["result"] for r in rows if r["model"] == "control")
            self.assertEqual(
                blocked,
                Counter(incompatible_conditioning=2, unknown_dataset_dependence=2),
            )
            self.assertEqual(len(rows), 8516 if stem == "radial_" else 17028)

    def test_pair_and_vector_sets(self):
        rows = table("family_pair")
        bad = {
            k: {r["model"] for r in rows if int(r[k])}
            for k in ("table", "table_any", "chain", "chain_any")
        }
        self.assertEqual([len(s) for s in bad.values()], [469, 426, 469, 422])
        self.assertEqual(len(set.intersection(*bad.values())), 421)
        self.assertTrue(
            bad["table_any"] <= bad["table"] and bad["chain_any"] <= bad["chain"]
        )
        rows = table("family")
        self.assertEqual(
            Counter(r["result"] for r in rows),
            Counter(separated=5798, witness=2698, slope=16),
        )
        flags = {(r["model"], r["data"]): r["result"] for r in rows}
        self.assertEqual(len(flags), 4 * len(MODELS))
        for r in rows:
            if r["result"] == "witness":
                self.assertLess(float(r["witness_chi2"]), float(r["limit"]))
            else:
                self.assertGreater(float(r["lower_bound"]), float(r["limit"]))
        common = table("common")
        self.assertEqual(
            Counter(r["result"] for r in common),
            Counter(common=627, depends=85, excluded=1416),
        )
        whoset = {
            r["model"] for r in table("common_fits") if float(r["max_fraction"]) <= 1
        }
        self.assertEqual(
            {r["model"] for r in common if r["result"] == "common"}, whoset
        )
        for r in common:
            failed = [p for p in PANELS if flags[r["model"], p] != "witness"]
            self.assertEqual("|".join(failed), r["outside"])
        rays = table("rays")
        self.assertEqual(len(rays), 5206)
        self.assertEqual({r["result"] for r in rays}, {"compared"})
        self.assertEqual(
            {(r["test"][7:], r["model"]) for r in rays if r["sample"] == "shared"},
            {(p, k) for p in PANELS for k in whoset},
        )
        self.assertEqual(
            {(r["sample"], r["model"]) for r in rays if r["sample"] != "shared"},
            {(p, k) for (k, p), v in flags.items() if v == "witness"},
        )

    def test_cover_and_omissions(self):
        cuts = table("family")
        groups = defaultdict(list)
        for r in table("certificates"):
            groups[r["data"], r["family"]].append(r["model"])
        self.assertEqual(len(groups), 1029)
        ids = Counter(
            (k, member) for (k, _), members in groups.items() for member in members
        )
        self.assertEqual(
            ids,
            Counter(
                (r["data"], r["model"]) for r in cuts if r["result"] == "separated"
            ),
        )
        for (_, parent), members in groups.items():
            covering(parent, members)
        with self.assertRaises(ValueError):
            covering("p1_1", ["p1_148"])
        for panel in PANELS:
            gap = item("bend", data=panel, rule="strict", test="constant")
            drop = item("bend_drop", data=panel, removed="2.33")
            self.assertGreater(float(gap["lower_chi2"]), float(gap["budget"]))
            self.assertLess(float(drop["lower_chi2"]), float(drop["point95"]))

    def test_archive_consistency(self):
        base = OUT / "proofs" if (OUT / "proofs").is_dir() else HERE / "native"

        def verify(name, rows, key):
            doc = json.loads((base / name / "proof/receipt.json").read_text())
            self.assertEqual(len(rows), len(doc["body"]["findings"]))
            self.assertEqual({v[key] for v in rows}, {doc["envelope"]["body_sha256"]})

        for folder, csv_name in [
            ("canonical", "canonical"),
            ("field", "field"),
            ("bend", "bend_proof"),
            ("boxes", "boxes"),
            *(("cover/" + t, "cover_" + t) for t in PANELS),
        ]:
            verify(folder, table(csv_name), "body_sha256")
        for name in (
            "rays",
            "reserved_selected",
            "chain_reserved_selected",
            "radial_selected",
        ):
            groups = defaultdict(list)
            for r in table(name):
                groups[r["batch"]].append(r)
            for k, rows in groups.items():
                verify(("rays/" if name == "rays" else "") + k, rows, "sha256")
