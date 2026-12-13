"""Focused numerical controls for the synthetic catalogue response."""

import unittest
from unittest.mock import patch
import numpy as np
import analyze
import recon_probe as r


class ReconstructionControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fid = r.load("fid")
        cls.ede = r.load("ede")
        cls.peaks = r.rec.extrema(cls.fid, r.FID_PARAMS)

    def test_paint_mass_periodicity_and_uniform_lattice(self):
        n, length = 12, 48.0
        q = np.indices((n,) * 3, dtype=np.float32).reshape(3, -1).T * 4
        self.assertTrue(np.allclose(r.paint(q, n, length), 1, atol=1e-6))
        self.assertTrue(
            np.allclose(r.paint(q + np.array([0.7, 1.3, 2.1]), n, length), 1, atol=1e-6)
        )
        points = np.array([[0.25, 4.5, 9.0], [47.9, 0.1, 24.7]], dtype=np.float32)
        a = r.paint(points, n, length)
        self.assertAlmostEqual(float(a.sum()), len(points), places=5)
        self.assertTrue(np.allclose(a, r.paint(points + length, n, length), atol=1e-5))

    def test_published_dilation_axes(self):
        expected = (
            (0.9854505, None),
            (0.9881727, 1.0053458),
            (0.9902394, 1.0067250),
            (0.9921733, 1.0078375),
            (0.9945401, 1.0088525),
            (0.9952802, 1.0090636),
        )
        for i, (iso, ap) in enumerate(expected):
            geom = [self.ede.dm[i] / self.fid.dm[i], self.ede.dh[i] / self.fid.dh[i]]
            actual = r.rec.dilations(*geom) * [self.fid.rd / self.ede.rd, 1]
            self.assertAlmostEqual(actual[0], iso, places=6)
            if ap is not None:
                self.assertAlmostEqual(actual[1], ap, places=6)

    def test_exact_template_and_wrong_ruler(self):
        for i in range(len(r.rec.TRACERS)):
            r.TRACER_INDEX = i
            split = r.rec.Split(self.fid, r.FID_PARAMS, i, self.fid, self.peaks)
            test = r.rec.Experiment(r.rec.Grid(), split)
            data = test.template_vector(
                1.0, 1.0, test.bias, 1.0, 2.0, 3.0, test.parallel
            )
            fitted = test.fit(np.array([1.0, 1.0]), data)
            self.assertLess(abs(fitted.shift[0]), 1e-5)
            if i:
                self.assertLess(abs(fitted.shift[1]), 1e-5)
            wrong = r.rec.Fit(np.array([1 / 1.01, 1.0]), fitted.fitted, fitted.cost)
            self.assertTrue(wrong.flagged(i == 0))

    def test_rec_sym_cancels_same_catalogues(self):
        n, length = 24, 96.0
        rng = np.random.default_rng(42)
        points = rng.random((30000, 3), dtype=np.float32) * length
        pre, post = r.reconstruct(points, points.copy(), n, length, 2.0, 0.83, 15.0)
        self.assertTrue(np.allclose(post, 0, atol=1e-6))
        self.assertAlmostEqual(float(pre.sum()), 0.0, places=3)

    def test_post_response_survives_pre_fit_refusal(self):
        fitted = {
            "fid_pre": {"refused": "dilation at prior boundary"},
            "ede_pre": {"refused": "dilation at prior boundary"},
            "fid_post": {"truth": [1.0, 1.0], "fitted": [1.0, 1.0]},
            "ede_post": {"truth": [1.0, 1.0], "fitted": [0.99, 1.01]},
        }
        with patch.object(r, "fit_means", return_value=fitted):
            response, _, refused = analyze.calculate(
                {"fid_post": np.zeros((2, 1))}, np.arange(2), self.fid
            )
        self.assertIn("post", response)
        self.assertNotIn("reconstruction_only", response)
        self.assertEqual(len(refused), 2)


if __name__ == "__main__":
    unittest.main()
