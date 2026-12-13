"""Numerical controls for the optional F160W replay. No archive access."""

import unittest

from astropy.wcs import WCS
import numpy as np
from scipy.ndimage import gaussian_filter

from infrared import aggregate
from ir_frames import Frame
from ir_photometry import geometry, measure, setup
from ir_registration import correlate, peak


class RegistrationTests(unittest.TestCase):
    def test_integer_translation_and_split_peaks(self):
        points = np.random.default_rng(108).integers(18, 220, (700, 2))
        image = np.zeros((256, 256))
        x, y = (points+[9, -11]).T
        np.add.at(image, (y, x), 1.)
        estimates = correlate(gaussian_filter(image, .7), points, limit=17)
        np.testing.assert_allclose(estimates[:, :2], np.tile([9, -11], (3, 1)), atol=.03)
        self.assertTrue(np.all(estimates[:, 2]-estimates[:, 3] > 4))

    def test_no_registration(self):
        with self.assertRaisesRegex(ValueError, "no usable"):
            peak(np.zeros((17, 17)), np.ones((17, 17), bool), 3)


class FluxTests(unittest.TestCase):
    def setUp(self):
        w = WCS(naxis=2)
        w.wcs.crval = [180., 45.]
        w.wcs.crpix = [501, 501]
        w.wcs.cd = np.array([[-.12, .02], [.03, .14]])/3600
        w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
        unit = np.ones((1014, 1014))
        self.f = Frame({}, w, 24., unit*4., unit, np.zeros_like(unit, dtype=int))
        self.area = np.linspace(.96, 1.04, unit.size).reshape(unit.shape)
        self.xy = np.array([[500., 500.], [400., 400.], [10., 10.]])
        self.ee = np.array([.50, .74, .83])

    def flux(self):
        return measure(self.f, setup(self.f, self.area), self.xy, self.ee)

    def test_area_angular_scale_and_signed_flux(self):
        f = self.f
        f.sci[500, 500] += 3/self.area[500, 500]
        f.sci[400, 400] -= .5/self.area[400, 400]
        bg, flux = self.flux()
        np.testing.assert_allclose(bg[:2], 4.)
        np.testing.assert_allclose(flux[0]*self.ee[:, None], 3., atol=1e-5)
        np.testing.assert_allclose(flux[1]*self.ee[:, None], -.5, atol=1e-5)
        self.assertTrue(np.all(np.isnan(flux[2])))
        with self.assertRaisesRegex(ValueError, "unexpected FLT scale"):
            geometry(np.eye(2)[None, :, :])

    def test_background_skew_and_bad_area(self):
        self.f.sci[500, 512] += 1000.
        bg, flux = self.flux()
        self.assertGreater(bg[0, 0], bg[0, 1])
        np.testing.assert_allclose(bg[0, 1:], 4.)
        self.assertTrue(np.all(flux[0, :, 0] < 0))
        self.f.dq[500, 500] = 4
        self.assertTrue(np.isnan(self.flux()[1][0]).all())

    def test_no_good_frames(self):
        r = aggregate([])
        self.assertEqual((r["n"], r["usable"], r["n_control"]), (0, 0, 0))
        self.assertTrue(np.isnan(r["f13_ratio"]))


if __name__ == "__main__":
    unittest.main()
