"""Cross-check the metadata hypothesis without fitting a single magnitude."""

from dataclasses import replace
from decimal import Decimal as D
from itertools import permutations
import os
from pathlib import Path
import unittest

import numpy as np

from builder import old_quicksort
from order import N, Release, candidate, edge, graph, load, recover, rounding


class TestOrder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load(Path(os.environ["PP_INPUTS"]))
        cls.q = candidate()

    def test_inverse_and_identity_fail(self):
        for p, expected in [(range(N), 80), (np.argsort(self.q), 18), (self.q, 0)]:
            misses = [i for i, j in enumerate(p) if not edge(self.data, i, j)[-1]]
            self.assertEqual(len(misses), expected)
        groups = list(self.data.groups())
        self.assertEqual(sum(len(g) ** 2 for g in groups), 2335)
        self.assertEqual(sum(len(g) > 1 for g in groups), 175)
        self.assertEqual(sum(any(self.q[i] != i for i in g) for g in groups), 35)
        self.assertEqual(
            sum(
                self.data.rows[i]["IS_CALIBRATOR"] == "1" and i != j
                for i, j in enumerate(self.q)
            ),
            15,
        )
        self.assertEqual([self.q[i] for i in range(22, 27)], [25, 24, 26, 22, 23])

    def test_historical_tie_sort_and_direction(self):
        redshift = np.array([float(row["zHD"]) for row in self.data.rows])
        keys = [(r["CID"], r["IDSURVEY"]) for r in self.data.rows]
        self.assertEqual(len(set(keys)), N)
        p = old_quicksort(redshift)
        np.testing.assert_array_equal(p, self.q)
        builder = [keys[i] for i in np.argsort(self.q)]
        self.assertEqual([builder[j] for j in p], keys)
        inverse = [builder[j] for j in np.argsort(self.q)]
        self.assertEqual(sum(a != b for a, b in zip(inverse, keys, strict=True)), 18)
        self.assertEqual(sum(a != b for a, b in zip(builder, keys, strict=True)), 80)
        self.assertEqual(
            [k[0] for k in builder[22:27]],
            ["1992A", "2007on", "2007on", "2012fr", "2012fr"],
        )

    def test_plot_only_bijection(self):
        # Independent decimal square roots, nearest grid point and exhaustive
        # permutations. The second plotting column includes a 0.027 mag term.
        for column, extra in [
            ("m_b_corr_err_DIAG", D(0)),
            ("MU_SH0ES_ERR_DIAG", D(".027") ** 2),
        ]:
            for group in self.data.groups():
                matches = {}
                for i in group:
                    y = D(self.data.rows[i][column])
                    delta = D("5e-7") if y < 1 else D("5e-6")
                    matches[i] = set()
                    for j in group:
                        v = D(self.data.total[j]) / 10**8
                        s = max(y * y - v - extra, D(0)).sqrt().quantize(D("0.0001"))
                        if abs((s * s + v + extra).sqrt() - y) <= delta:
                            matches[i].add(j)
                valid = [
                    p
                    for p in permutations(group)
                    if all(j in matches[i] for i, j in zip(group, p, strict=True))
                ]
                self.assertEqual(valid, [tuple(self.q[i] for i in group)])

    def test_stat_only_assignment(self):
        for group in self.data.groups():
            for i in group:
                if self.data.rows[i]["IS_CALIBRATOR"] == "1":
                    continue
                lo, hi = rounding(self.data.rows[i])
                candidates = [
                    j
                    for j in group
                    if lo
                    <= 40000 * (self.data.total[self.q[i]] + self.data.stat[j])
                    <= hi
                ]
                self.assertEqual(candidates, [self.q[i]])

    def test_no_outcome_access(self):
        keys = {"zHD", "IS_CALIBRATOR", "m_b_corr_err_DIAG"}
        rows = [{k: v for k, v in row.items() if k in keys} for row in self.data.rows]
        reduced = replace(self.data, rows=rows, support=None)
        self.assertEqual(recover(reduced), (self.q, 0))
        self.assertEqual(recover(reduced, uncertain=True), (self.q, 0))
        self.assertEqual(
            recover(replace(reduced, stat=[0] * N), lattice_only=True), (self.q, 6)
        )

    def test_graph_support(self):
        self.assertEqual(
            graph(self.data, self.q),
            (0, 143, 0, [(231, 232), (294, 295), (294, 296), (483, 484)]),
        )
        self.assertEqual(graph(self.data, range(N))[:3], (4, 294, 155))
        self.assertEqual(graph(self.data, np.argsort(self.q))[:3], (2, 219, 78))

    def test_refuse_ambiguous_or_impossible_data(self):
        with self.assertRaisesRegex(ValueError, "redshift"):
            edge(self.data, 0, 2)
        row = self.data.rows[25]
        i = self.q[25]
        sample = Release(
            [row, row], [self.data.stat[i]] * 2, [self.data.total[i]] * 2, None
        )
        for test, pattern in [
            (sample, "got 2"),
            (replace(sample, total=[0, 0]), "got 0"),
        ]:
            with self.assertRaisesRegex(ValueError, pattern):
                recover(test)


if __name__ == "__main__":
    unittest.main()
