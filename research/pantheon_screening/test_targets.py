"""Independent checks for the host bound and the field-width counterexamples."""

from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import os
from pathlib import Path
import unittest

import numpy as np
from scipy.optimize import linprog

from targets import (
    ANCHORS,
    CONTROL,
    DEFAULT_SOURCE,
    HERE,
    LIMIT,
    MAXIMUM,
    PAIR_LIMIT,
    SINGLE_LIMIT,
    TARGET,
    collect,
    encode,
    predictions,
    responders,
    weight,
    weights,
)


class Boundaries(unittest.TestCase):
    def test_strict_equality_and_zero_width(self):
        fields = {a: (0, 0, 0) for a in ANCHORS}
        fields.update(equal=(0, 0, 0), low=(-1, 0, 2), change=(0, 1, 1))
        hosts = {"equal", "low", "change"}
        self.assertEqual(responders(fields, hosts), {"low"})
        self.assertEqual(responders(fields, hosts, after=True), {"low", "change"})
        self.assertEqual(responders(fields, hosts, {"low"}), set())

    def test_magnitude_enclosures(self):
        with localcontext() as precision:
            precision.prec = 70
            for x, interval in [("1.032", LIMIT), ("1.15", MAXIMUM)]:
                y = F(D("11.25") * D(x).log10())
                self.assertLess(interval[0], y)
                self.assertLess(y, interval[1])

    def test_require_positive_host_weights(self):
        with self.assertRaises(ValueError):
            weights(list(range(37)), [F(1, 36)] * 36 + [0])
        with self.assertRaises(ValueError):
            weights(list(range(37)), [F(1, 37)] * 36 + [F(1, 36)])


class Targets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = Path(os.environ["PP_INPUTS"])
        source = Path(os.environ.get("PLUMB_SOURCE", DEFAULT_SOURCE))
        cls.data = collect(directory, source)
        cls.rows, cls.masks, cls.fields, cls.cases, cls.pairs, cls.table = cls.data

    def test_wide_tie(self):
        self.assertEqual(encode(self.rows), (HERE / "target_bounds.csv").read_text())
        self.assertEqual(len(self.rows), 75)
        case = self.fields["curvature_0_4"]
        hosts = set(self.cases["positional"])
        for scale, h, off in [
            (SINGLE_LIMIT, "N1015", [TARGET]),
            (PAIR_LIMIT, "N976A", self.pairs),
        ]:
            low, mid, _ = case[h]
            _, base, high = case[TARGET]
            self.assertEqual(mid - scale * (mid - low), base + scale * (high - base))
            limit = responders(case, hosts, off, scale)
            self.assertNotIn(h, limit)
            self.assertEqual(
                responders(case, hosts, off, scale + F(1, 10**10)), limit | {h}
            )
            self.assertEqual(responders(case, hosts, off, scale, True), limit | {h})

    def test_attaining_corner(self):
        # Independent LP at the field corner. The sorted host response is
        # nonincreasing and becomes zero at the weakest anchor.
        k = "curvature_0_4"
        f = self.fields[k]
        w = self.cases["positional"]
        cap = min(f[a][2] for a in ANCHORS)
        z = {h: f[h][2 if h == TARGET else 0] for h in w}
        order = sorted(w, key=z.get)
        c = np.array([h == TARGET for h in order], dtype=float)
        cost = np.array([float(w[h]) for h in order])
        bounds = [(0, 11.25 * np.log10(1.15) if z[h] < cap else 0) for h in order]
        rules = np.diff(np.eye(len(w)), axis=0)
        tied = [i for i in range(len(order) - 1) if z[order[i]] == z[order[i + 1]]]
        rules = np.vstack([rules, -rules[tied]])
        ans = linprog(
            c,
            rules,
            np.zeros(len(rules)),
            cost[None, :],
            [11.25 * np.log10(1.032)],
            bounds=bounds,
        )
        self.assertTrue(ans.success)
        self.assertAlmostEqual(ans.fun, 0.03684438545856, places=11)
        self.assertTrue(all(ans.x[order.index(h)] == 0 for h in CONTROL))

    def test_hidden_at_any_small_width(self):
        for f in self.fields.values():
            all_hosts = set(self.cases["positional"])
            for width in [F(1), SINGLE_LIMIT, PAIR_LIMIT]:
                candidates = {
                    h
                    for h in all_hosts - {TARGET}
                    if all(
                        f[h][1] + width * (f[h][0] - f[h][1])
                        < f[a][1] + width * (f[a][2] - f[a][1])
                        for a in (*ANCHORS, TARGET)
                    )
                }
                self.assertLessEqual(candidates.intersection(self.pairs), {"N5643"})
                for w in self.cases.values():
                    if width <= SINGLE_LIMIT:
                        self.assertLess(weight(w, candidates) * MAXIMUM[1], LIMIT[0])
                    self.assertLess(
                        weight(w, candidates - set(self.pairs)) * MAXIMUM[1], LIMIT[0]
                    )
                    self.assertLess(weight(w, candidates) * F(".56"), LIMIT[0])

    def test_paired_contrast(self):
        *_, d, cov = self.table
        pos = {name: self.pairs.index(name) for name in [TARGET, "N4424", "N4639"]}
        contrast = np.zeros(len(d))
        controls = [pos["N4424"], pos["N4639"]]
        w = np.linalg.solve(cov[np.ix_(controls, controls)], np.ones(2))
        contrast[controls] = -w / sum(w)
        contrast[pos[TARGET]] = 1
        self.assertAlmostEqual(sum(contrast), 0)
        self.assertAlmostEqual(contrast @ d, 0.01441047837)
        self.assertAlmostEqual(np.sqrt(contrast @ cov @ contrast), 0.16160907454)
        # Exact boundary of the best residual score for one displaced row.
        i = self.pairs.index("N5643")
        best = cov[:, i] * (d[i] + 0.56) / cov[i, i]
        self.assertAlmostEqual(best[i], 0.56 - 0.091)
        self.assertGreater(best @ np.linalg.solve(cov, best), 18)
        scores = predictions(self.data)
        np.testing.assert_allclose(
            scores["weak"], [8.77870296, 5.05970985], rtol=0, atol=5e-9
        )
        np.testing.assert_allclose(
            scores["wide"], [0.03005073, 5.05970985], rtol=0, atol=5e-9
        )
        np.testing.assert_allclose(
            scores["first"], [0.03005073, 62.17065642], rtol=0, atol=5e-9
        )


if __name__ == "__main__":
    unittest.main()
