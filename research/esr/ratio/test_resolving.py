"""Future bin design, calibration degeneracy and numerical enclosure regressions."""

import unittest
from collections import Counter
from itertools import combinations
from types import SimpleNamespace

import numpy as np

from joint import MAIN
from releases import MODELS
from resolving import cover, depth
from resolving_simplex import clock, harmonic, logs_at, training
from resolving_tiles import hull, perimeter
from test_study import item, table


class Discrimination(unittest.TestCase):
    def test_stage_breakdown(self):
        rows = table("scorecard")
        self.assertEqual(len(rows), 4256)
        self.assertEqual(
            Counter(r["stage"] for r in rows),
            {
                "no_57_point": 3758,
                "no_61_point": 72,
                "training_cost": 86,
                "cluster_cost": 2,
                "within": 338,
            },
        )
        retained = {r["model"] for r in rows if r["paired_calibrations"] == "1"}
        self.assertEqual(len(retained), 155)
        for s in MAIN:
            group = [r for r in rows if r["sample"] == s]
            self.assertEqual({r["model"] for r in group}, set(MODELS))
            within = {r["model"] for r in group if r["stage"] == "within"}
            self.assertTrue(retained <= within)
            self.assertEqual(
                retained, {r["model"] for r in table("retained") if r["sample"] == s}
            )

    def test_disjoint_cover_with_ties(self):
        rng = np.random.default_rng(314159)
        for _ in range(50):
            l, u = np.sort(rng.integers(0, 18, (2, 8)), axis=0)
            ids = range(len(l))
            groups = cover(l, u, ids)
            self.assertEqual(depth(l, u), max(np.sum((l <= x) & (x <= u)) for x in l))
            self.assertEqual(sorted(q for _, _, p in groups for q in p), list(ids))

            def distinct(p, l=l, u=u):
                return all(u[i] < l[j] or u[j] < l[i] for i, j in combinations(p, 2))

            self.assertTrue(distinct([j for j, _, _ in groups]))
            self.assertFalse(
                any(distinct(t) for t in combinations(ids, len(groups) + 1))
            )
            for _, hit, p in groups:
                self.assertTrue(all(l[i] <= hit <= u[i] for i in p))
        with self.assertRaises(ValueError):
            cover(np.array([2]), np.array([1]), [0])

    def test_pairs_and_triples(self):
        pairs = [r for r in table("resolving_pairs") if r["log_bound"] == "0.005"]
        self.assertEqual(len(pairs), 300)
        for choice, bins, counts in [
            ("target", ("0.7", "1.5"), (5, 103, 31, 0)),
            ("most", ("1.9", "2.6"), (11, 70, 80, 27)),
        ]:
            r = item("resolving_choice", choice=choice, log_bound="0.005")
            self.assertEqual((r["low"], r["high"]), bins)
            self.assertEqual(
                tuple(
                    int(r[k])
                    for k in (
                        "disjoint",
                        "max_overlap",
                        "misses_frozen_lcdm",
                        "misses_any_lcdm",
                    )
                ),
                counts,
            )
        triples = [r for r in table("resolving_triples") if r["log_bound"] == "0.005"]
        self.assertEqual(len(triples), 2024)
        self.assertEqual(max(int(t["separated"]) for t in triples), 101)
        row = item("resolving_front", choice="most", log_bound="0.005")
        self.assertEqual((row["low"], row["mid"], row["high"]), ("0.3", "1.7", "2.7"))
        self.assertEqual(len(table("resolving_checks")), 4551)

    def test_joint_synthetic_injections(self):
        rows = table("resolving_joint")
        self.assertEqual(len(rows), 620)
        self.assertEqual(len({(r["mock"], r["sample"], r["model"]) for r in rows}), 620)
        for r in rows:
            self.assertLessEqual(float(r["training"]), 3.84)
            self.assertLessEqual(float(r["flow"]), 11.0705)
            self.assertGreater(float(r["margin"]), 0)
            self.assertLessEqual(float(r["max_cluster"]), 3.84)
            if r["embedded"] == "1":
                self.assertLess(float(r["bound"]), 1e-9)
            ratios = [
                float(r["scale"]) * float(r["pred_" + p]) / float(r[p])
                for p in ("low", "mid", "high")
            ]
            self.assertAlmostEqual(
                float(r["bound"]), max(abs(np.log(ratios))), delta=4.0e-9
            )
        r = item("resolving_totals", rule="matches", mock="des_step")
        self.assertEqual(
            [
                int(r[k])
                for k in (
                    "embedded",
                    "before_any",
                    "any",
                    "both",
                    "recovered_among_separated",
                    "open",
                )
            ],
            [41, 40, 118, 107, 65, 0],
        )
        self.assertEqual(
            sum(int(r[k]) for k in ("cone", "simplex", "screen", "tiles")), 37
        )
        partial = item(
            "resolving_status", mock="des", rule="matches", model="b1_03_123"
        )
        self.assertEqual(partial["status"], "open")
        self.assertGreater(float(partial["common_bound"]), 0.005)
        self.assertEqual(len(table("resolving_match_checks")), 4972)

    def test_synthetic_enclosures(self):
        rng = np.random.default_rng(492)
        for _ in range(120):
            mix = rng.dirichlet(np.ones(4))
            x = np.exp(rng.normal(size=(4, 7, 8)) * 0.2)
            w = rng.dirichlet(np.ones(8))
            U = np.einsum("j,jkl->kl", mix, x)
            avg = (1 / U) @ w
            _, l, u = logs_at(x, w)
            self.assertTrue(
                np.all(
                    (mix @ l <= np.log(avg) + 1.0e-12)
                    & (np.log(avg) <= mix @ u + 1.0e-12)
                )
            )
            L, H = harmonic(x, w)
            self.assertTrue(
                np.all((mix @ L <= 1 / avg + 1.0e-12) & (1 / avg <= mix @ H + 1.0e-12))
            )
            A = rng.normal(size=(9, 7))
            y = rng.normal(size=9)
            bound = training((A, y), np.zeros(7), l, u)
            self.assertLessEqual(
                mix @ bound, np.linalg.norm(A @ np.log(avg) - y) ** 2 + 1.0e-10
            )
            v = A @ (1 / avg)
            c = clock(A, y, 1 / avg, L, H)
            self.assertLessEqual(mix @ c, y @ y - (v @ y) ** 2 / (v @ v) + 1.0e-10)

    def test_bilinear_hull_contains_feasible_pixels(self):
        grid = np.linspace(0, 1, 65)
        x, y = np.meshgrid(grid, grid, indexing="ij")
        for z in [
            np.array([[1.0, -2.0], [-3.0, 4.0]]),
            np.array([[-1.0, 4.0], [3.0, 2.0]]),
        ]:
            tile = SimpleNamespace(
                grid=[np.array([0.0, 1.0])] * 2, factors=[1, 1], budget=0, values=z
            )
            h = hull(perimeter(tile, 8))
            u = (1 - x) * ((1 - y) * z[0, 0] + y * z[0, 1]) + x * (
                (1 - y) * z[1, 0] + y * z[1, 1]
            )
            feasible = np.array([x[u <= 0], y[u <= 0]])
            self.assertGreaterEqual(
                (h[:, :2] @ feasible - h[:, 2, None]).min(), -1.0e-12
            )
        rows = table("resolving_audit")
        self.assertEqual(len(rows), 684)
        self.assertTrue(
            all(
                r["depths"] == "4"
                and min(
                    float(r[k])
                    for k in ("geometry", "training_gap", "gas_gap", "bin_gap")
                )
                >= -2.0e-7
                for r in rows
            )
        )


if __name__ == "__main__":
    unittest.main()
