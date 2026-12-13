"""Numerical checks of signs, model coverage and correlated fit sensitivities."""

import itertools
import unittest

import numpy as np

from model_figures import tick_axis
from recheck import screened
from stellar_response import grid, limits, mass_proxy, response


class Response(unittest.TestCase):
    def test_domain_and_strict_gr_limit(self):
        self.assertEqual(response(0., 3.85), 0.)
        self.assertEqual(screened(0.), 0.)
        self.assertGreater(response(.032, 3.85), 0.)
        self.assertAlmostEqual(screened(.032)+response(.032, 3.85), -.0161810, places=6)
        for x in (-.001, .15001, .35):
            with self.assertRaisesRegex(ValueError, "simulation interval"):
                response(x, 3.85)

    def test_hull_includes_exact_knots_and_both_crossings(self):
        data = {5: (4.21, 3.67), 6: (4.52, 3.61), 7: (4.45, 3.79)}
        both, a, b = grid(np.array([5, 6.25, 7]), data)
        np.testing.assert_allclose(both[1], .75*np.array(data[6])+.25*np.array(data[7]))
        np.testing.assert_allclose(a, [3.67, 3.61, 3.79])
        np.testing.assert_allclose(b, [4.21, 4.52, 4.45])
        with self.assertRaisesRegex(ValueError, "outside"):
            grid(np.array([4.99, 6.5]), data)
        self.assertAlmostEqual(mass_proxy(10.), 10**.7705)

    def test_signed_gls_extrema(self):
        op = np.array([[.7, -.1, .4], [.2, 1., -.2]])
        lo, hi = np.array([3., 2., 4.]), np.array([4., 4., 5.])
        corners = np.array(list(itertools.product(*zip(lo, hi, strict=True))))
        a, b = limits(op, lo, hi)
        np.testing.assert_allclose(a, (corners@op.T).min(0))
        np.testing.assert_allclose(b, (corners@op.T).max(0))
        with self.assertRaisesRegex(ValueError, "inverted"):
            limits(op, hi, lo)

    def test_bad_figure_axis(self):
        self.assertEqual(tick_axis([(2., 1.), (1., .5), (0., 1.)], 2), (0., 2.))
        with self.assertRaisesRegex(ValueError, "spacing"):
            tick_axis([(0., 1.), (1., 1.), (3., 1.)], 3)


if __name__ == "__main__":
    unittest.main()
