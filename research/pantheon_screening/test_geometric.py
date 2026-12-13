"""Independent geometry, optimization and noise checks for the eleven-host design."""

from fractions import Fraction as F
import itertools
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.optimize import minimize
from scipy.special import ndtr, ndtri

import geometric as g


class Geometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        base = Path(os.environ["PP_INPUTS"])
        source = Path(os.environ.get("PLUMB_SOURCE", g.DEFAULT_SOURCE))
        cls.fields = g.read_fields(base)
        cls.cases, _, _ = g.reductions(base, source)
        cls.hosts = list(cls.cases["positional"])
        cls.weights = np.array(
            [[float(w[h]) for h in cls.hosts] for w in cls.cases.values()]
        )
        cls.family = g.support(cls.fields, cls.cases)
        cls.t, cls.dual = g.optimize(cls.family)

    def test_sweep_by_largest_active_low_field(self):
        # For each possible last active host force everyone with upper
        # edge <= its lower edge to respond. Vary only the panel bits.
        largest = {}
        for f in self.fields.values():
            m, n = g.WIDTH.as_integer_ratio()
            edges = {}
            for h in set(self.hosts) | set(g.ANCHORS):
                a, b, c = [int(v * 100000) for v in f[h]]
                edges[h] = (b * n - (b - a) * m, b * n + (c - b) * m)
            cap = min(edges[h][1] for h in g.ANCHORS)
            for last in self.hosts:
                v = edges[last][0]
                if v >= cap:
                    continue
                required = {h for h in self.hosts if edges[h][1] <= v} | {last}
                allowed = {h for h in self.hosts if edges[h][0] <= v}
                self.assertFalse(allowed & g.CONTROL)
                optional = sorted((allowed - required) & set(g.PANEL))
                for bits in itertools.product((0, 1), repeat=len(optional)):
                    omit = {h for h, i in zip(optional, bits, strict=True) if not i}
                    active = allowed - omit
                    key = "".join(str(int(h in active)) for h in g.PANEL)
                    idx = [i for i, h in enumerate(self.hosts) if h in active]
                    w = self.weights[:, idx].sum(axis=1).max()
                    largest[key] = max(w, largest.get(key, 0))
        self.assertNotIn("000000000", largest)
        self.assertEqual(largest.keys(), self.family.keys())
        for s, w in largest.items():
            self.assertAlmostEqual(w, float(self.family[s].mass), places=13)

    def test_direct_constrained_minimum(self):
        # Optimize all eleven coefficients, allowing signed target weights
        # and unequal control weights.
        masks = np.array([p.bits + (0, 0) for p in self.family.values()])
        goal = np.array([float(p.mass) for p in self.family.values()])
        result = minimize(
            lambda x: x @ x,
            np.zeros(11),
            jac=lambda x: 2 * x,
            method="SLSQP",
            options={"ftol": 1.0e-12},
            constraints=[
                dict(type="eq", fun=np.sum, jac=lambda x: np.ones_like(x)),
                dict(type="ineq", fun=lambda x: masks @ x - goal, jac=lambda x: masks),
            ],
        )
        self.assertTrue(result.success)
        self.assertEqual(sum(abs(masks @ result.x - goal) < 1e-10), 7)
        expected = np.array(self.t + [-sum(self.t) / 2] * 2, float)
        np.testing.assert_allclose(result.x, expected, rtol=0, atol=2e-8)
        self.assertAlmostEqual(np.linalg.norm(expected), 0.72011731997, places=10)
        larger = dict(self.family)
        larger.pop("111111111")
        with self.assertRaisesRegex(ValueError, "incomplete"):
            g.optimize(larger)
        with self.assertRaisesRegex(ValueError, "dependent"):
            g.solve([[1, 1], [1, 1]], [F(1), F(1)])

    def test_every_continuous_response_on_sampled_fields(self):
        rng = np.random.default_rng(3583)
        hosts = self.hosts + list(sorted(g.ANCHORS))
        targets = [hosts.index(h) for h in g.PANEL]
        scores = np.array(g.ROUNDED) / g.SCALE
        for f in self.fields.values():
            endpoints = np.array([g.interval(f[h], g.WIDTH) for h in hosts], float)
            draws = rng.uniform(
                endpoints[:, 0], endpoints[:, 1], size=(256, len(hosts))
            )
            margin = draws[:, 37:].min(axis=1, keepdims=True) - draws[:, :37]
            response = 0.68 * (
                1 - np.exp(-np.maximum(margin, 0) * rng.uniform(0.01, 300, (256, 1)))
            )
            difference = (response[:, targets] @ scores)[
                :, None
            ] - response @ self.weights.T
            self.assertGreaterEqual(difference.min(), -1e-15)

    def test_tight_laws_and_bias(self):
        t = np.array(self.t, float)
        coeff = np.r_[t / t.sum(), -0.5, -0.5]
        self.assertAlmostEqual(coeff.sum(), 0)
        k = ndtri(0.995) + ndtri(0.9)
        self.assertAlmostEqual(k, 3.857380869094, places=11)
        # One rank-one shared noise with opposite signs in the two groups.
        direction = np.r_[np.ones(9), -1.0, -1.0]
        worst = np.outer(direction, direction)
        self.assertAlmostEqual(coeff @ worst @ coeff, 4)
        g0 = float(g.FLOOR) / t.sum()
        for bias in (0, 0.003):
            delta = g0 - 4 * bias
            for scale in (np.linalg.norm(coeff), 2):
                sigma = delta / (k * scale)
                self.assertAlmostEqual(
                    ndtr(delta / (sigma * scale) - ndtri(0.995)), 0.90
                )
                self.assertLess(
                    ndtr(delta / ((sigma + 1e-7) * scale) - ndtri(0.995)), 0.90
                )
        self.assertLess(g0, 4 * 0.012)
        for mask in g.TIGHT:
            p = self.family[mask]
            for c in (0.0427, 0.048):
                step = c / float(p.mass)
                self.assertLess(step, 11.25 * np.log10(1.15))
                self.assertAlmostEqual(t @ p.bits * step, c)

    def test_when_a_new_singleton_enters(self):
        f = self.fields["curvature_1_4"]
        self.assertEqual(
            g.interval(f["N5861"], g.WIDTH)[0], g.interval(f["N7250"], g.WIDTH)[1]
        )
        with self.assertRaisesRegex(ValueError, "unseen positive layer"):
            g.support(self.fields, self.cases, g.WIDTH + F(1, 10**18))
        interval = {
            h: g.interval(f[h], F("1.033")) for h in self.hosts + list(g.ANCHORS)
        }
        split = min(b for h, (_, b) in interval.items() if h != "N5861")
        cap = min(interval[h][1] for h in g.ANCHORS)
        p = [
            interval[h][0] if h == "N5861" else max(split, interval[h][0])
            for h in self.hosts
        ]
        self.assertTrue(
            all(x <= interval[h][1] for h, x in zip(self.hosts, p, strict=True))
        )
        low, mid = (
            np.array([a < split for a in p]),
            np.array([split <= a < cap for a in p]),
        )
        self.assertEqual(low.sum(), 1)
        w = self.weights[0]
        a = (0.048 - 0.6 * w[low].sum()) / w[mid].sum()
        shifts = 0.6 * low + a * mid
        self.assertAlmostEqual(w @ shifts, 0.048)
        self.assertGreater(0.6, a)
        observed = shifts[[self.hosts.index(h) for h in g.PANEL]]
        self.assertAlmostEqual(
            np.average(observed, weights=g.ROUNDED), 0.04627951554, places=10
        )

    def test_reject_modified_weights(self):
        data = {"patterns": (g.HERE / "geometric.csv").read_text()}
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "fresh"
            g.stage(root, data)
            path = root / "data/patterns.csv"
            path.write_text(path.read_text().replace(",1,", ",0,", 1))
            with self.assertRaisesRegex(ValueError, "unreviewed design table"):
                g.stage(root, data, True)


if __name__ == "__main__":
    unittest.main()
