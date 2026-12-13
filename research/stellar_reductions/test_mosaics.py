"""Offline numerical and refusal controls for the optional mosaic remeasurement."""

import unittest

from astropy.wcs import WCS
import numpy as np

from injections import N, dimming, grid_positions, match_peak, normalized_stars
from journal_masks import Overlay, paths, southern_corner
from manual_masks import register
from mosaic_data import Mosaic
from mosaic_photometry import detect, photometry, quality


class GeometricTests(unittest.TestCase):
    def test_registration_and_missing_correspondences(self):
        random = np.random.default_rng(491)
        opt = random.uniform(0., 1000., (400, 2))
        panel = (opt-499.5)*[.5, -.5]+[385., 355.]
        transform, n, residual = register(panel, opt, 2., 1000)
        np.testing.assert_allclose(opt@transform[:2]+transform[2], panel, rtol=0, atol=1e-8)
        self.assertEqual(n, len(opt))
        self.assertLess(max(residual), 1e-8)
        with self.assertRaisesRegex(ValueError, "insufficient"):
            register(panel, opt[:40], 2., 1000)

    def test_paths_and_margin_orientation(self):
        curve = paths('<path transform="matrix(2, 0, 0, 2, 2, 1)" d="M 0 0 L 1 0 C 1 1 1 2 1 3 Z M 0 0"/>')
        np.testing.assert_allclose(curve[[0, -1]], [[2, 1], [4, 7]])
        frame = np.array([[0, 0], [8, 0], [8, 8], [0, 8]])
        area = southern_corner(np.array([[1., 3.], [2., 3.], [4., 3.]]), frame)
        self.assertAlmostEqual(area.area, 40.)
        overlay = Overlay(WCS(naxis=2), np.array([[2., 0.], [0., 2.], [4., 4.]]), area, 1.)
        sky = overlay.coordinates(np.array([[4., 2.5], [4., 3.5], [4., 5.]]))
        np.testing.assert_array_equal(overlay.contains(sky, 0.), [False, True, True])
        np.testing.assert_array_equal(overlay.contains(sky, -1.), [True, True, True])
        np.testing.assert_array_equal(overlay.contains(sky, 1.), [False, False, True])
        with self.assertRaisesRegex(ValueError, "unexpected Figure"):
            paths('<path d="M 1 2 H 10"/>')


class PhotometryTests(unittest.TestCase):
    def setUp(self):
        self.image = Mosaic("F115W", WCS(naxis=2), np.zeros((90, 90), dtype="f4"),
                            2.29e-8, .7682604, np.array([1., 1.44, 2.39]),
                            np.array([2.5, 2.006, 1.437]), 8., 13., np.empty((0, 10)))
        self.xy = np.array([[100.1, 200.01], [40.7, 42.39], [165., 12.], [280.49, 230.49]])
        y, x = np.mgrid[-10:11, -10:11]
        self.kernel = np.exp(-(x*x+y*y)/2.)

    def test_known_signal_and_empty_positions(self):
        im = self.image
        star = normalized_stars(im, self.kernel, self.xy)
        initial = grid_positions(self.xy)
        mags = []
        bg = np.full((len(initial), 25), 3.)
        rms = np.ones_like(bg)*.01
        for delta in (0., dimming(), .2):
            data = 3.+im.brightness(24.+delta)*star
            m = photometry(im, initial, data)[1]
            np.testing.assert_allclose(m, 24.+delta, rtol=0, atol=1.e-5)
            mags.append(m)
            detected, _ = match_peak(data, initial, bg, rms)
            self.assertTrue(detected.all())
        np.testing.assert_allclose(mags[1]-mags[0], .016181, atol=1e-5, rtol=0)
        empty, _ = match_peak(np.full_like(star, 3.), initial, bg, rms)
        self.assertFalse(empty.any())

    def test_bad_flux_bad_shape_and_work_limits(self):
        m = photometry(self.image, np.array([[41., 40.], [0., 0.]]))
        self.assertTrue(np.isnan(m).all())
        data = np.array([[25., 25., 25., np.nan], [25., 25.25, 25.26, 25.]])
        np.testing.assert_array_equal(quality(data, data), [True, True, False, False])
        with self.assertRaisesRegex(ValueError, "empty detection"):
            detect(self.image)
        with self.assertRaisesRegex(ValueError, "work limit"):
            normalized_stars(self.image, self.kernel, np.ones((N+1, 2)))
        with self.assertRaisesRegex(ValueError, "invalid reference"):
            normalized_stars(self.image, np.zeros_like(self.kernel), self.xy)


if __name__ == "__main__":
    unittest.main()
