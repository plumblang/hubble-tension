"""Independent checks for the three-comparison step construction."""

from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy import linalg
from scipy.stats import norm

from anchors import PANEL, SHARE
from median import (
    HERE,
    MASS,
    check_steps,
    design,
    equations,
    membership,
    report,
    stage,
    two_scores,
)


@unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 files required")
class MedianTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["R22_INPUTS"])
        cls.sample, cls.data, cls.weights, cls.bands, cls.gap = design(cls.root)
        cls.q = cls.weights.astype(float) * cls.sample.sign

    def test_external_qr_and_frozen_summary(self):
        for j in range(3):
            bands, raw, b = equations(self.data, j)
            a = raw / np.max(abs(raw), axis=1)[:, None]
            w = self.weights[j, bands > 0].astype(float)
            active = w > 0
            x, _, rank, _ = linalg.lstsq(
                a[:, active], b.astype(float), lapack_driver="gelsd"
            )
            self.assertEqual(rank, 16)
            np.testing.assert_allclose(x, w[active], rtol=0, atol=2e-13)
            dual = linalg.lstsq(a[:, active].T, x, lapack_driver="gelsy")[0]
            self.assertLess(max(a[:, ~active].T @ dual), 1e-12)
        self.assertEqual(
            report(self.root, self.sample, self.weights, self.gap),
            (HERE / "median.csv").read_text(),
        )

    def test_original_coordinates_and_prescribed_host_sums(self):
        obs = self.sample
        for h in PANEL:
            self.assertTrue(np.all(self.q[:, obs.host == h] >= 0))
            np.testing.assert_allclose(
                self.q[:, obs.host == h].sum(1), SHARE[h], atol=2e-15, rtol=0
            )
        np.testing.assert_allclose(self.q[:, obs.sign < 0].sum(1), -1, atol=2e-15)
        np.testing.assert_allclose(self.q @ obs.features, 0, atol=2e-15)
        self.assertEqual(int(sum(np.any(self.q != 0, axis=0))), 324)
        self.assertTrue(np.all(np.linalg.norm(self.q, axis=1) < 0.291))

    def test_every_step_for_all_reorders_of_the_lmc(self):
        z = self.sample.metal
        lmc = self.sample.host == "LMC"
        cuts = np.unique(z[(~lmc) & (z >= -0.31) & (z <= -0.27)])
        grid = np.r_[-0.31, cuts, -0.27]
        # Include every exact tie as well as a point in each open cell.
        for value in np.r_[grid, (grid[:-1] + grid[1:]) / 2]:
            moved = np.where(lmc, value, z)
            atom = np.unique(moved)
            terms = (moved[None, :] <= atom[:, None]) @ self.q.T
            self.assertTrue(np.all(np.sum(abs(terms) > 1.0e-12, axis=1) <= 1))
            for height in [-100.0, 0.0, 100.0]:
                actual = np.median(height * terms, axis=1)
                np.testing.assert_allclose(actual, 0, atol=5.0e-13)

    def test_one_step_with_heterogeneity_and_host_bias(self):
        n = 2000
        rng = np.random.default_rng(108234)
        h, _, _, _, z = self.data
        # The lower signal uses the worst per-star response in each target.
        g = rng.uniform(0, 0.1, (n, 13))
        g[:, 9:] = 0
        floor = 4.11 * (g[:, :9] @ np.array(MASS[:9], float))
        star = g[:, h - 1] * rng.uniform(4.11, 5.17, (n, len(h)))
        slopes = rng.normal(size=(n, 3)) @ self.sample.features.T
        bias = rng.uniform(-0.003, 0.003, (n, 13))[:, h - 1]
        step = (z <= rng.choice(z, (n, 1))) * rng.uniform(-1, 1, (n, 1))
        alt = np.median((slopes + star + bias + step) @ self.q.T, axis=1)
        null = np.median((slopes + bias + step) @ self.q.T, axis=1)
        self.assertTrue(np.all(alt >= floor - 0.006 - 1.0e-12))
        self.assertTrue(np.all(abs(null) <= 0.006 + 1.0e-12))

    def test_two_step_counterexample_and_alias_for_pairs(self):
        delta = F("0.0146") * F("4.11") / F("4.61591115") - 4 * F("0.003")
        z, edges = membership(self.data)
        self.assertEqual(sum(abs(edges)), 13)
        atom = np.searchsorted(z, -2491080960)
        self.assertGreater(
            sorted(F(".062") * (self.gap[atom - 1] - self.gap[atom]))[1], F(".013")
        )
        for j in (0, 1, 2):
            for k in (0, 1, 2):
                pair = self.gap[:, [j, k]]
                (i, a), (m, b) = two_scores(edges, pair)
                self.assertLess(max(abs(a), abs(b)), F(".062"))
                np.testing.assert_array_equal(a * pair[i], delta + b * pair[m])
        # Include nearly collinear comparisons, not only disjoint supports.
        for r in (F(1, 2), F(1, 10**18)):
            pair = self.gap[:, [0, 1]].copy()
            pair[:, 1] = r * pair[:, 1] + (1 - r) * pair[:, 0]
            (i, a), (m, b) = two_scores(edges, pair)
            np.testing.assert_array_equal(a * pair[i], delta + b * pair[m])

    def test_size_and_power(self):
        z0, z1 = norm.isf(0.005 / 2), norm.isf(0.1 / 2)
        for floor, ind, any_cov in (
            (0.01261472, 0.00047450, 0.00006904),
            (0.03677167, 0.01912, 0.002782),
        ):
            for sigma, scale in ((ind, 0.291), (any_cov, 2)):
                self.assertLess((z0 + z1) * sigma * scale + 4 * 0.003, floor)
                self.assertGreaterEqual(
                    1 - 2 * norm.cdf(z0 - (floor - 0.012) / (sigma * scale)), 0.90
                )

    def test_rejects_reuse_of_a_band_or_changed_catalogue(self):
        w = self.weights.copy()
        w[1] = w[0]
        with self.assertRaisesRegex(ValueError, "contaminates"):
            check_steps(self.data, w)
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            args = (folder, self.sample, self.data, self.weights, self.bands)
            stage(*args, False)
            path = folder / "data" / "weights.csv"
            path.write_text(path.read_text().replace("c2_r22_", "c1_r22_", 1))
            with self.assertRaisesRegex(ValueError, "unreviewed design"):
                stage(*args, True)


if __name__ == "__main__":
    unittest.main()
