"""Numerical controls for plot extraction and radial change detection."""

import unittest

import numpy as np
from scipy.ndimage import gaussian_filter

from cmd_figures import ellipse_fit
from cmd_matches import isolated, projected, ring_score, split


class PlotTests(unittest.TestCase):
    def test_rotated_ellipse_and_undefined_axes(self):
        angle = np.arctan(-.75)
        t = np.linspace(0, 2*np.pi, 700)
        x, y = .2*np.cos(t), .08*np.sin(t)
        pts = np.column_stack((x*np.cos(angle)-y*np.sin(angle)+1.4, x*np.sin(angle)+y*np.cos(angle)+24.))
        np.testing.assert_allclose(ellipse_fit(pts), [1.4, 24., .2, .08, -.75], atol=1e-10, rtol=0)
        with self.assertRaisesRegex(ValueError, "degenerate"):
            ellipse_fit(np.column_stack((x, x)))
        with self.assertRaisesRegex(ValueError, "work limit"):
            ellipse_fit(np.ones((100_000, 2)))

    def test_marker_detection_and_shift(self):
        y, x = np.indices((400, 480))
        r = np.hypot(x-330, y-250)
        image = gaussian_filter(((r > .7) & (r < 2.8)).astype(float), .5)
        pts = isolated(image)
        np.testing.assert_allclose(pts, [[330, 250]], rtol=0, atol=1e-9)
        self.assertGreater(ring_score(image, pts)[0], .15)
        self.assertEqual(ring_score(image, pts+[12, 0])[0], 0.)
        with self.assertRaisesRegex(ValueError, "empty"):
            isolated(image*0)

    def test_change_and_no_identification(self):
        order = np.random.default_rng(12880).permutation(500)
        v = (order >= 215).astype(float)
        np.testing.assert_allclose(split(order, v), [215., 0., 1., .43*.57])
        with self.assertRaisesRegex(ValueError, "unidentified"):
            split(order, np.zeros(len(order)))
        with self.assertRaisesRegex(ValueError, "work limit"):
            split(order[:5], v[:5])

    def test_gnomonic_deprojection(self):
        disk = ["12:00:00", "+45:00:00", "2", "1", "90"]
        sky = np.array([[180., 45.+1/60]])
        self.assertAlmostEqual(projected(sky, disk)[0], 2., places=6)


if __name__ == "__main__":
    unittest.main()
