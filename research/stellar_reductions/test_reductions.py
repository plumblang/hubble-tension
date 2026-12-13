"""Small controls which require no network or data cache."""

import csv
import unittest

import numpy as np

from apertures import band_bounds, candidates as match_sky, spatial_limit
from archive import exposure_time, hst_name, read_pins
from cepheids import Star, candidates, periodogram
from edges import edge_1d, edge_2d, ell_radius, in_ellipse
from inputs import HERE, HOSTS, verify
from ladder import covariance_modes, gls
from optical import gradient, pl_fit, radius, z94
from pixels import aperture_weights, spectrum
from registration import translate
from recheck import contrast_covariance, host_rows, scores, screened
from selection import period_interval
from tips import common_extra_error, null_weights


class EdgeTests(unittest.TestCase):
    def test_band_bounds_enclose_rotated_tip(self):
        t = np.linspace(0, 2*np.pi, 40001)
        p = dict(m115=24., colour=1.5, field_slope=-.72, ellipse_a=.2, ellipse_b=.05, E_BV=.1)
        sw, lw = band_bounds(p)
        a = .2*np.cos(t)/np.hypot(.72, 1)
        b = .05*np.sin(t)/np.hypot(.72, 1)
        m = 24-.72*a+b
        c = 1.5+a+.72*b
        np.testing.assert_allclose(sw, [m.min()+.086, m.max()+.086], atol=1e-8, rtol=0)
        np.testing.assert_allclose(lw, [(m-c).min(), (m-c).max()+.086], atol=1e-8, rtol=0)
        with self.assertRaisesRegex(ValueError, "invalid photometric"):
            band_bounds(p, -.1)

    def test_match_does_not_count_a_blend_twice(self):
        x = np.array([[0., 0.], [.04, 0.], [1., 0.]])/3600
        y = np.array([[.01, 0.], [2., 0.]])/3600
        i, j, d, offset = match_sky(x, y)
        np.testing.assert_array_equal([i, j], [[0], [0]])
        np.testing.assert_allclose([d[0], *offset[0]], [.01, .01, 0])
        self.assertEqual(spatial_limit(x, y, .5), 1)
        self.assertEqual(spatial_limit(x, y[:0], .5), 0)
        self.assertEqual(spatial_limit(x, y, .005), 0)

    def test_synthetic_tip_shift_and_limits(self):
        rng = np.random.default_rng(945)
        c = rng.normal(1.5, .08, 25000)
        m = 24.2-.5*(c-1.5)+rng.uniform(0., .9, len(c))
        p = edge_2d(m, c, .055, 97.)
        common = edge_2d(m+.05, c, .055, 97.)
        self.assertAlmostEqual(common[1]-p[1], .05, places=3)
        self.assertLess(p[4], 0)
        self.assertLess(abs(edge_1d(m, c, .055, 1.5, -.5)-24.2), .01)
        with self.assertRaisesRegex(ValueError, "no positive"):
            edge_2d(m+4, c, .055, 97.)
        with self.assertRaisesRegex(ValueError, "work limit"):
            edge_2d(m, c, .055, 97., step=1.e-9)

    def test_disk_axes_and_tilted_ellipse(self):
        sky = np.array([[30., 30.+1/60], [30.+1/(60*np.cos(np.radians(30))), 30.]])
        disk = ["02:00:00", "+30:00:00", "2", "1", "0"]
        np.testing.assert_allclose(ell_radius(sky, disk), [1, 2])
        np.testing.assert_allclose(ell_radius(sky, disk, True), [2, 1])
        params = dict(m115=24., colour=1.5, field_slope=-1, ellipse_a=.2, ellipse_b=.05)
        keep, offset = in_ellipse(np.array([23.9, 24.1]), np.array([1.6, 1.6]), params)
        np.testing.assert_array_equal(keep, [True, False])
        self.assertGreater(offset[1], 0)


class OpticalTests(unittest.TestCase):
    def test_rest_period_factor_only_with_unchanged_measurements(self):
        periods = np.array([10., 20., 35.])
        fit = np.log10(periods/10.)
        observed = periods*1.005
        _, n, lo, hi = period_interval(observed, fit)
        self.assertEqual(n, 3)
        self.assertTrue(lo <= .005 <= hi)
        observed[1] += .1
        _, n, lo, hi = period_interval(observed, fit)
        self.assertEqual(n, 2)
        self.assertLess(hi, lo)
        with self.assertRaisesRegex(ValueError, "invalid period"):
            period_interval(np.zeros(3), fit)

    def test_distance_and_logarithm(self):
        self.assertAlmostEqual(radius(15*(12+18/60+57.5/3600), 47+18/60+14.3/3600), 0)
        self.assertAlmostEqual(z94(1.), 9.265)
        self.assertAlmostEqual(z94(10.), 8.193)
        with self.assertRaisesRegex(ValueError, "positive"):
            z94(0.)

    def test_plr_and_abundance_regression(self):
        x = np.arange(10.)
        y = 26-3.1*x
        a, _, b, _, rms = pl_fit(x, y, np.ones_like(x), None)
        np.testing.assert_allclose([a, b, rms], [-3.1, 26., 0.], atol=1e-12)
        b, a, _, s = gradient(x, 8.7-.014*x, np.full_like(x, .05))
        np.testing.assert_allclose([a, b, s], [-.014, 8.7, 0.], atol=1e-12)
        with self.assertRaisesRegex(ValueError, "insufficient gradient"):
            gradient(x, x, np.zeros_like(x))


class ArchiveTests(unittest.TestCase):
    def test_registration_sign_and_partial_overlap(self):
        rng = np.random.default_rng(42)
        grid = rng.normal(size=(121, 121))
        y, x = np.indices(grid.shape)
        ref = (x > 12) & (x < 105) & (y > 12) & (y < 105)
        xy = np.column_stack((x[ref], y[ref]))
        target = 2*np.roll(grid, (-4, 9), axis=(0, 1)) + 7
        shift, peak, other, n = translate(grid[ref], xy, target, (60, 60), limit=12, width=60)
        self.assertEqual(shift, (9, -4))
        self.assertAlmostEqual(peak, 1)
        self.assertLess(other, peak)
        self.assertEqual(n, len(xy))
        with self.assertRaisesRegex(ValueError, "insufficient field"):
            translate(grid[ref][:100], xy[:100], target, (60, 60), limit=12, width=60)

    def test_aperture_and_period_limits(self):
        good = np.array([True, True, False, True, True])
        a = aperture_weights(np.array([.1, .2, .15, .27, .7]), good)
        np.testing.assert_array_equal(a, [1, 1, 0, -1, -1])
        self.assertEqual(a @ np.full(5, 23.), 0)
        with self.assertRaisesRegex(ValueError, "missing source"):
            aperture_weights(np.ones(5), good)
        t = 75*np.linspace(0, 1, 18)**1.37
        y = 10 + np.cos(2*np.pi*t/8.63)
        periods = np.array([8.63, 23.])
        best, _, test = spectrum(t, y, periods)
        self.assertLess(abs(best-8.63), .002)
        self.assertGreater(test[0], test[1])
        for bad in (np.zeros(len(t)), t[:4]):
            with self.assertRaisesRegex(ValueError, "distinct epochs"):
                spectrum(bad, y[:len(bad)], periods)
        with self.assertRaisesRegex(ValueError, "work limit"):
            spectrum(t, y, periods, work=1)

    def test_pinned_inventory(self):
        names = read_pins()
        self.assertEqual(len(names), 1646)
        for suffix, total in (("_asn", 74), ("_flc", 172), ("_flt", 200), ("_cal", 1200)):
            self.assertEqual(sum(name.endswith(suffix + ".fits") for name in names), total)
        self.assertEqual(hst_name("MESSIER-106-13-COPY-REDO"), "N4258")
        self.assertEqual(hst_name("NGC4038-39-JH-1"), "N4038")
        self.assertIsNone(hst_name("N1015"))

    def test_simultaneous_exposures(self):
        rows = [dict(detector=f"NRC{m}{c}", filter="F356W" if c == "LONG" else "F115W", effexptm=25)
                for m in "AB" for c in ("1", "2", "3", "4", "LONG")]
        self.assertEqual(exposure_time(rows, "F356W"), 25)
        for bad in (rows[:-1], rows + [rows[0]], rows[:-1] + [dict(rows[-1], effexptm=10)]):
            with self.assertRaises(ValueError):
                exposure_time(bad, "F356W")
        with self.assertRaises(ValueError):
            exposure_time(rows, "F444W")


class PairedTests(unittest.TestCase):
    def setUp(self):
        self.events = [(h, sn, 1, 2, True) for h, events in HOSTS.items() for sn in events]

    def test_equal_geometry_cancels(self):
        a = np.array([0.03, 0.05])
        b = np.array([0.02, 0.04])
        for geom in [0, 0.032, 10]:
            cov = contrast_covariance(a, b, geom, .025, .025, 0)
            np.testing.assert_allclose(cov, np.diag(a*a + b*b) + .00125, atol=1e-17, rtol=0)
        self.assertEqual(screened(0), 0)

    def test_only_one_row_per_distance(self):
        self.assertEqual(len(host_rows(self.events)), 10)
        for events in [self.events[:-1], self.events + [self.events[-2]], self.events[::-1]]:
            with self.assertRaises(ValueError):
                host_rows(events)
        self.events[-2] = ("N5643", "2017cbv", 2, 2, True)
        with self.assertRaisesRegex(ValueError, "conflicting"):
            host_rows(self.events)

    def test_conditional_scores_and_fixed_point_conflict(self):
        with (HERE / "pairs.csv").open() as f:
            rows = list(csv.DictReader(f))
        anchor = (.032, .025, .025)
        mean, se, chi2 = scores(rows, anchor)
        self.assertAlmostEqual(mean, -.031545814859, places=11)
        self.assertAlmostEqual(se, .047108985487, places=11)
        np.testing.assert_allclose(list(chi2.values()), [5.059709852, 13.258812758, 7.851699107],
                                   atol=1e-9, rtol=0)
        self.assertLess(chi2[.032], 18)
        _, _, hypothetical = scores(rows, anchor, rho=.5)
        self.assertGreater(hypothetical[.032], 18)
        self.assertLess(hypothetical[0], 18)

    def test_invalid_inputs(self):
        with self.assertRaisesRegex(ValueError, "unknown dependence"):
            contrast_covariance(np.ones(1), np.ones(1), .032, .025, .025, None)
        with self.assertRaisesRegex(ValueError, "domain"):
            screened(.351)
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            verify(HERE / "pairs.csv", "0" * 64)

    def test_slope_and_colour_shift_cancel_jointly_at_fixed_centroids(self):
        x = np.array([-.10, -.21, -.05, -.13])
        filt = np.array([1., 0., 0., 1.]) - .725
        u = null_weights(np.array([1., 2., 3., 1.]), x, filt)
        self.assertLess(min(u), 0)
        for beta, shift in [(-.86, .042), (.3, -.10), (0., .08)]:
            self.assertAlmostEqual(u @ (.18 + beta*(x + shift*filt)), .18)
        with self.assertRaisesRegex(ValueError, "unidentified"):
            null_weights(np.ones(4), x, np.ones(4))

    def test_rounded_uncertainty_budget(self):
        lo, hi = common_extra_error([[.03, .04]], [.05])
        self.assertEqual(lo, 0)
        self.assertLess(hi, .02)
        with self.assertRaisesRegex(ValueError, "no single"):
            common_extra_error([[.03, .04], [.03, .04]], [.05, .07])

    def test_multiple_candidates_are_visible(self):
        source = [Star(20, "old", 180., 45., 20., .95)]
        current = [Star(32, "one", 180.00001, 45., 20., .95),
                   Star(48, "two", 180.00002, 45., 19.9, .92),
                   Star(91, "three", 180., 45., 10., .95)]
        _, near, match, *_ = candidates(current, source)
        self.assertEqual(near.sum(), 3)
        self.assertEqual(match.sum(), 2)

    def test_period_recovery_and_limits(self):
        t = np.linspace(0, 1, 80)**1.35 * 730
        b = np.where(np.arange(len(t)) % 2, "r", "i")
        e = np.linspace(.03, .1, len(t))
        y = 24 + .5*(b == "r") + .3*np.cos(2*np.pi*t/19.4)
        p, alt, power, other, _ = periodogram(t, b, y, e)
        self.assertLess(abs(p - 19.4), .02)
        self.assertGreater(abs(1/alt - 1/p), 1/730)
        self.assertGreater(power, other)
        with self.assertRaisesRegex(ValueError, "work limit"):
            periodogram(t, b, y, e, limit=2)
        with self.assertRaisesRegex(ValueError, "magnitude error"):
            periodogram(t, b, y, -e)

    def test_covariance_modes_and_additional_shared_photometry(self):
        labels = np.repeat(["M", "N", "A"], 4)
        z = np.linspace(.002, .024, 12)
        z[6:10] *= -1
        h = np.linspace(.05, .25, 12)
        cov = np.eye(12)*.01 + np.outer(z, z) + (labels[:, None] == labels)*np.outer(h, h)
        common, local, noise, *_ = covariance_modes(cov, labels)
        np.testing.assert_allclose(common, z)
        np.testing.assert_allclose(local, h)
        np.testing.assert_allclose(noise, .1)
        same_photo = np.zeros(12)
        same_photo[[2, 8]] = .03
        with self.assertRaisesRegex(ValueError, "extra covariance"):
            covariance_modes(cov + np.outer(same_photo, same_photo), labels)

    def test_linear_response_and_repeated_rows(self):
        obs = np.array([3., 1., 3., 4.])
        a = np.array([[1., 1.], [1., 0.], [1., 0.], [1., 1.]])
        cov = np.eye(4) + .1
        p, op, v, _, _ = gls(obs, a, cov, np.arange(4))
        np.testing.assert_allclose(p, [2., 1.5])
        np.testing.assert_allclose(v, [[.6, -.5], [-.5, 1.]])
        np.testing.assert_allclose(op @ (obs + a @ [.1, -.2]), [2.1, 1.3])
        with self.assertRaisesRegex(ValueError, "repeated release"):
            gls(obs, a, cov, np.array([0, 0, 1, 2]))


if __name__ == "__main__":
    unittest.main()
