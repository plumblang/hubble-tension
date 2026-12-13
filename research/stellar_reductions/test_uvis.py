"""Numerical controls for optical variability, coverage, aliasing and time dilation."""

import unittest

import numpy as np

from uvis_blends import area_fraction, locate
from uvis_periods import phase_gain, power, scan
from uvis_positions import EAST, NORTH, cut, localize, shift
from uvis5643 import colours, compare_ir
from cepheids import Equation


class Positions(unittest.TestCase):
    def test_find_without_period_and_reject_missing_cells(self):
        sky = np.array([[135., 56.], [170., -30.], [145., 33.]])
        field = np.zeros((10, len(sky), EAST.size))
        k, = np.where((EAST.ravel() == .12) & (NORTH.ravel() == -.04))
        field[:, 0, k[0]] = np.sin(np.arange(10))
        field[0, 0, k[0]+1] = 1000.
        field[:3, 1] = np.nan
        field[:, 2, k[0]] = -np.cos(np.arange(10))
        field[:2, 2, k[0]] = np.nan
        recovered, valid, offset = localize(field, sky)
        np.testing.assert_array_equal(valid, [True, False, True])
        self.assertTrue(np.all(np.isnan(recovered[1])))
        np.testing.assert_allclose(offset[[0, 2], :2], [[.12, -.04], [.12, -.04]])
        np.testing.assert_allclose(recovered[[0, 2]], shift(sky[[0, 2]], .12, -.04))
        recovered, valid, offset = localize(np.zeros_like(field), sky)
        self.assertFalse(valid.any())
        self.assertTrue(np.isnan(recovered).all() and np.isnan(offset[:, 2]).all())

    def test_chip_and_boundary(self):
        frame = np.ones((11, 12))
        sample = cut(frame, np.array([4, 11, -7]), np.array([5, 0, 3]), 3)
        np.testing.assert_array_equal(sample.sum((1, 2)), [49, 16, 0])


class Periods(unittest.TestCase):
    def test_paired_search_and_unresolved_pair(self):
        np.testing.assert_allclose(area_fraction(np.array([0., .12, .24, .3]), .12),
                                   [1., 2/3-np.sqrt(3)/(2*np.pi), 0., 0.])
        t = self.t[:10]
        p = self.p[:2]
        y = np.zeros((10, EAST.size))
        y[:, 0] = 50*np.cos(2*np.pi*t/p[1])
        y[:, 42] = 2*np.sin(2*np.pi*t/p[0])
        y[:, 43] = 1.e3*np.sin(2*np.pi*t/p[0])
        y[0, 43] = np.nan
        x, y0, amplitude, _ = locate(t, p, y)
        np.testing.assert_allclose([x, y0, amplitude], [EAST.ravel()[42], NORTH.ravel()[42], 2.])
        with self.assertRaisesRegex(ValueError, "unresolved"):
            locate(t, np.repeat(p[0], 2), y)

    def setUp(self):
        self.t = np.array([0., 2.9, 6.1, 11.3, 16.9, 23.4, 33.1, 44.5, 60., 80.3,
                           135.7, 187., 255.3, 351.2, 389.3, 783.2])
        self.p = np.array([18.2, 27.1, 38.3, 41.4, 56.8, 77.3])
        self.z = .004
        phi = np.arange(len(self.p))
        self.y = 3+np.cos(2*np.pi*self.t[None, :]/(self.p[:, None]*(1+self.z))+phi[:, None])

    def test_profile_and_alias_controls(self):
        self.y[2, [0, 7, 15]] = np.nan
        rows, results, profile = scan(self.t, self.y, self.p, self.z, "rate", True)
        self.assertEqual(len(profile), 1501)
        self.assertEqual(results[0]["within1"], len(self.p))
        self.assertEqual(results[0]["scrambled1_max"], 0)
        self.assertAlmostEqual(results[0]["phase_grid_max"], self.z)
        self.assertAlmostEqual(results[0]["power_grid_max"], self.z)
        self.assertTrue(all(abs(r["gain_hel"]-1) < 1.e-10 for r in rows))
        self.assertTrue(all(r["gain_rest"] < r["gain_hel"] for r in rows))

    def test_direct_least_squares_and_no_late_epochs(self):
        y = self.y[0]+np.linspace(.1, -.4, 16)
        p = self.p[[0, 1, 5]]
        ref = []
        gain = []
        for trial in p:
            a = 2*np.pi*self.t/trial
            x = np.column_stack((np.ones(len(y)), np.sin(a), np.cos(a)))
            beta = np.linalg.lstsq(x, y, rcond=None)[0]
            ref.append(1-np.var(y-x@beta)/np.var(y))
            early = np.linalg.lstsq(x[:10], y[:10], rcond=None)[0]
            mse = np.mean((y[10:]-x[10:]@early)**2)
            flat = np.mean((y[10:]-np.mean(y[:10]))**2)
            gain.append((flat-mse)/(flat+mse))
        np.testing.assert_allclose(power(self.t, y, p), ref, atol=1.e-12)
        np.testing.assert_allclose(phase_gain(self.t, y, p), gain, atol=1.e-12)
        y[10:] = np.nan
        with self.assertRaisesRegex(ValueError, "phase information"):
            phase_gain(self.t, y, p)
        with self.assertRaisesRegex(ValueError, "invalid time series"):
            power(self.t, np.ones(16), p)

    def test_retention_and_comparison(self):
        stars = [Equation(i, str(i), 0., 0., 20., .8, index=i) for i in range(3)]
        data = np.array([[1., 1., 1., 1.], [1., np.nan, 3., 3.], [-1., -1., 2., 2.]])
        cal = {("F555W", 1): (25.8,), ("F814W", 1): (25.,)}
        vals, report = colours(data, np.array(["F555W", "F555W", "F814W", "F814W"]), cal, stars)
        self.assertTrue(np.isnan(vals["vi"][1:]).all())
        self.assertEqual(report["n_color"], 1)
        self.assertEqual(report["nonpositive_V"], 1)
        data[1, :2] = np.nan
        vals, report = colours(data, np.array(["F555W", "F555W", "F814W", "F814W"]), cal, stars)
        self.assertTrue(np.isnan(vals["f555"][1]))
        flux = [dict(equation0=i, radius=r, refined=2., common=1., reflected=0., raw=v, q=2.)
                for i, v in enumerate([0., np.nan, -1.]) for r in (.13, .26)]
        rows, diag = compare_ir(stars, flux)
        self.assertEqual(rows[1]["ir13_n"], 0)
        self.assertEqual(diag[0]["matched"], 2)
        self.assertEqual(diag[1]["raw_nonpos"], 2)
        self.assertAlmostEqual(diag[1]["p50"], .5)


if __name__ == "__main__":
    unittest.main()
