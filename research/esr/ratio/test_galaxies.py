"""Cross-check the spatial index and radial exposure against enumerated pairs."""

import unittest
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad

from galaxy_overlap import match, xyz
from galaxy_windows import (
    COUNTS,
    SEPARATIONS,
    WEIGHTS,
    cells,
    compile_counter,
    count,
    expansion,
)
from test_study import item, table

# isort: split
from observations import C


class Galaxies(unittest.TestCase):
    def test_counter(self):
        rng = np.random.default_rng(1793)
        z = np.linspace(0.4, 0.6, 81)
        n = 175
        x = rng.uniform(-6, 6, (4, n))
        x[0, :40] += 180
        x[0, 40:80] += 32
        x[2] = rng.uniform(0.4, 0.6, n)
        x[2, 1] = x[2, 2]
        x[3] = np.exp(x[3] / 4)
        om = 0.31

        def radius(v):
            return quad(lambda t: C / 100 / expansion(t, om), 0, v, epsabs=1.0e-10)[0]

        r = np.array([radius(q) for q in x[2]])
        p = xyz(*x[:2]) * r[:, None]
        g = np.array(list(map(radius, z)))
        with TemporaryDirectory() as d:
            actual = count(compile_counter(d), x, z, om)
        expected = np.zeros_like(actual)
        i, j = np.triu_indices(n, 1)
        sep = p[i] - p[j]
        total = p[i] + p[j]
        s = np.linalg.norm(sep, axis=1)
        mu = abs(np.sum(sep * total, axis=1)) / (s * np.linalg.norm(total, axis=1))
        for k in np.flatnonzero((s >= 25) & (s < 150)):
            l, h = i[k], j[k]
            m = (x[2, l] + x[2, h]) / 2
            w = x[3, l] * x[3, h]
            t = expected[np.searchsorted(SEPARATIONS, s[k]) - 1, int(mu[k] * 5)]
            t[:5] += [1, w, w * m, w * m * m, m]
            b = np.searchsorted(z, m) - 1
            t[5 + b] += w
            if r[h] == r[l]:
                t[85 + b] += w
            else:
                lo, hi = sorted([r[h], r[l]])
                t[85:] += w * np.diff(np.clip(g, lo, hi)) / (hi - lo)
        np.testing.assert_allclose(actual, expected, rtol=2e-9, atol=1e-9)

    def test_overlap(self):
        left = np.array([[0, 50, 50], [0, 2, 2], [0.6, 0.7, 0.7]])
        right = np.array([[359.9999, 50], [0, 2], [0.6, 0.7]])
        t = next(match(left, right, 0))
        self.assertEqual(t[5:9], [3, 3, 2, 1])
        self.assertEqual(next(match(left, right, 600))[5], 0)
        self.assertEqual(len(table("galaxy_overlap")), 204)
        for offset in ("0", "600", "-600"):
            r = item(
                "galaxy_overlap",
                left="boss2",
                right="lrg1",
                ra_shift_arcsec=offset,
                max_arcsec="1",
                max_km_s="1000",
            )
            if offset == "0":
                self.assertEqual(int(r["isolated"]), 138228)
            else:
                self.assertLess(int(r["isolated"]), 10)

    def test_published(self):
        self.assertEqual(len(table("galaxy_sources")), 18)
        for k, n in COUNTS.items():
            group = [r for r in table("galaxy_counts") if r["sample"] == k]
            self.assertEqual([r["cap"] for r in group], ["N", "S"])
            self.assertEqual(sum(int(r["N"]) for r in group), n)
        self.assertEqual(
            len(table("galaxy_windows")),
            len(WEIGHTS) * sum(len(cells(k)) - 1 for k in COUNTS),
        )
        self.assertEqual(len(table("galaxy_pairs")), len(WEIGHTS) * 3 * len(COUNTS))
        r = item("galaxy_pairs", sample="lrg16", mode="dr16", cap="both")
        self.assertAlmostEqual(float(r["weighted_midpoint"]), 0.698, places=3)
