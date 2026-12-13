"""Independent checks of the filter assignment, integration and signed response."""

import csv
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr

from calibration_figures import anchored_residual, line_stats, markers, signed_axes
from calibration_points import compare_external, linear, match
from colour_fit import difference, posterior, sep_distance
from inputs import HERE, HOSTS
from ladder import calibration_paths, gls, without_rows
from recheck import inferred_shifts
from tips import FIELDS


def adaptive_cdf(k, y, s, q, lo, hi):
    """Whiten and refit at each abscissa, independently of the centred analytic grid."""
    g = y/s

    def density(z, slope):
        a = np.column_stack((np.ones(len(k)), k+z*q))/s[:, None]
        cov = np.linalg.inv(a.T@a)
        theta = np.linalg.lstsq(a, g, rcond=None)[0]
        p = np.sqrt(np.linalg.det(cov))*np.exp(-.5*np.sum((g-a@theta)**2))
        return p if slope is None else p*ndtr((slope-theta[1])/np.sqrt(cov[1, 1]))

    def mass(upper=hi, slope=None):
        return quad(density, lo, upper, args=(slope,), epsabs=1.e-15)[0]

    normal = mass()
    return lambda upper=hi, slope=None: mass(upper, slope)/normal


class PublishedFigures(unittest.TestCase):
    def setUp(self):
        with (HERE/"calibration_figures.csv").open() as f:
            self.rows = list(csv.DictReader(f))
        self.assertEqual(tuple(r["field"] for r in self.rows), FIELDS)

    def test_detached_minus_glyphs_and_reversed_magnitude_axis(self):
        def label(x, y, value):
            minus = "q 0.012 0 0 0.012 0 0 cm /F1-Font-minus Do Q\n" if value < 0 else ""
            return f"1 0 -0 1 {x} {y} cm\nBT /F1 12 Tf\n0 0 Td\n[ ({abs(value)}) ] TJ\nET\n{minus}Q\n"

        plot = ""
        for u, k in ((20, 1.3), (40, 1.4), (60, 1.5)):
            plot += f"{u} 10 m\n{u} 15 l\n\nB\n{u} 50 m\n{u} 45 l\n\nB\n"+label(u-5, 0, k)
        for v, m in ((50, -.1), (30, 0.), (10, .1)):
            plot += f"20 {v} m\n25 {v} l\n\nB\n60 {v} m\n55 {v} l\n\nB\n"+label(0, v-3, m)
        x, y = signed_axes(plot)
        self.assertAlmostEqual(np.polyval(x, 30), 1.35)
        self.assertAlmostEqual(np.polyval(y, 40), -.05)
        with self.assertRaisesRegex(ValueError, "tick label alignment"):
            signed_axes(plot.replace("0 47 cm", "0 48 cm"))
        with self.assertRaisesRegex(ValueError, "missing tick labels"):
            signed_axes(plot.replace("(1.4)", "(?)"))

    def test_figure16_from_unshifted_colours_and_bar_lengths(self):
        n = len(HOSTS)
        k, m, s = np.array([[r[c] for c in ("k8", "M8", "s8")] for r in self.rows], float).T
        x, z, half = np.array([[r[c] for c in ("x16", "z16", "s16")] for r in self.rows[:n]], float).T
        perm = np.arange(n)[::-1]
        np.testing.assert_array_equal(match(s[:n], half[perm], 1.e-7), perm)
        archive, plotted = (np.array([r[c] == "F444W" for r in self.rows]) for c in ("LW", "plotted_LW"))
        self.assertEqual([h for h, changed in zip(FIELDS, archive != plotted, strict=True) if changed],
                         ["N4536", "N4639"])
        np.testing.assert_allclose(x-k[:n], .080*archive[:n], atol=1.e-8, rtol=0)
        self.assertGreater(max(abs(x-k[:n]-.080*plotted[:n])), .079)
        # Solve the two-variable line independently of the anchor.
        b, a = np.linalg.lstsq(np.c_[x, np.ones(n)], z+m[:n], rcond=None)[0]
        self.assertAlmostEqual(b, -.880, places=7)
        expected, zero = anchored_residual(m, k+.080*archive, s, n, -.880)
        self.assertAlmostEqual(a, zero, places=7)
        np.testing.assert_allclose(z, expected, atol=1.e-8, rtol=0)
        self.assertAlmostEqual(np.sqrt(np.mean((z+expected)**2)), .14647487, places=7)
        for shift, mean in ((.041953107, 1.521743), (.080, 1.549288)):
            self.assertAlmostEqual(np.average((k+shift*archive)[n:], weights=s[n:]**-2), mean, places=6)

    def test_missing_marker_or_anchor_is_refused(self):
        line = "1 0 0 1 11.5 -4 cm /M2 Do\n"
        np.testing.assert_array_equal(markers(line*2, 2, 2), [[11.5, -4], [23., -8]])
        with self.assertRaisesRegex(ValueError, "marker count"):
            markers(line, 2, 2)
        with self.assertRaisesRegex(ValueError, "anchor"):
            anchored_residual(np.ones(3), np.ones(3), np.ones(3), 3, -.880)

    def test_table5_calibration_and_figure16_sign_are_distinct(self):
        with (HERE/"table5_check.csv").open() as f:
            trial = list(csv.DictReader(f))
        with (HERE/"tips.csv").open() as f:
            published = list(csv.DictReader(f))
        self.assertEqual(tuple(r["host"] for r in trial), tuple(HOSTS))
        for r, p, g in zip(trial, published, self.rows[:len(HOSTS)], strict=True):
            self.assertEqual(r["host"], p["host"])
            for col in ("sep", "hom", "s_col_sep", "s_col_hom"):
                self.assertLess(abs(float(r[f"archive_{col}_mmag"])), .5)
            self.assertEqual(abs(float(r["plotted_hom_mmag"])) > 36, g["LW"] != g["plotted_LW"])
            self.assertGreater(float(r["plus_hom_mmag"]), 44)
            # Reconstruct the alternative modulus from the marker and external distance alone.
            trial_tip = float(r["trial_ext"])-float(g["z16"])
            self.assertAlmostEqual(trial_tip-float(p["T"]), float(r["fig16_hom_mmag"])/1000, places=7)
            self.assertGreater(abs(trial_tip-float(p["T"])), .005)

    def test_scatter_and_slope_errors_use_distinct_denominators(self):
        with (HERE/"calibration_lines.csv").open() as f:
            lines = {(r["method"], r["band"]): r for r in csv.DictReader(f)}
        for band, sample, population, rms, se in (("F356W", .083, .078, .084, .281),
                                                 ("F444W", .015, .014, .015, .148)):
            k, y, s = np.array([[r[c] for c in ("k8", "M8", "s8")]
                                for r in self.rows if r["plotted_LW"] == band], float).T
            row = lines["fit_plotted", band]
            coef, scaled = np.polyfit(k, y, 1, w=1/s, cov=True)
            fixed = np.polyfit(k, y, 1, w=1/s, cov="unscaled")[1]
            residual = y-np.polyval(coef, k)
            self.assertAlmostEqual(float(row["beta"]), coef[0], places=7)
            self.assertAlmostEqual(float(row["se_fixed"]), np.sqrt(fixed[0, 0]), places=7)
            self.assertAlmostEqual(float(row["se_scaled"]), np.sqrt(scaled[0, 0]), places=7)
            self.assertAlmostEqual(float(row["chi2_per_dof"]), np.sum((residual/s)**2)/(len(y)-2), places=7)
            for label, expected in (("sd_sample", sample), ("sd_population", population),
                                    ("rms", rms), ("se_scaled", se)):
                self.assertEqual(round(float(row[label]), 3), expected)
        self.assertAlmostEqual(float(lines["figure8", "combined"]["chi2"]), 8.989772, places=6)
        self.assertAlmostEqual(float(lines["figure9_at_mean_k", "combined"]["chi2"]), 7.766900, places=6)
        with self.assertRaisesRegex(ValueError, "degrees of freedom"):
            line_stats("test", "F356W", k[:2], y[:2], s[:2])

    def test_six_external_distances_and_print_precision(self):
        with (HERE/"tips.csv").open() as f:
            merged = {r["host"]: (r["T814"], r["s814"]) for r in csv.DictReader(f)}
        with (HERE/"calibration_points.csv").open() as f:
            ceph, s = np.array([[r["C_R22a"], r["sC_R22a"]] for r in csv.DictReader(f)
                                if r["field"] in HOSTS], float).T
        residuals, mean, median, sd, limits = compare_external(ceph, s, merged)
        np.testing.assert_allclose(residuals, [.113, .019, -.065, -.144, -.122, .089], atol=1.e-12, rtol=0)
        np.testing.assert_allclose([mean, median, sd, *limits], [.015936565, -.023, .099061709, -.0285, -.0175],
                                   atol=1.e-9, rtol=0)
        merged["N5643"] = ("⋯", "⋯")
        with self.assertRaisesRegex(ValueError, "six common"):
            compare_external(ceph, s, merged)


class ColourFit(unittest.TestCase):
    def setUp(self):
        self.x = np.array([1.2, 1.33, 1.43, 1.37, 1.44, 1.25, 1.39, 1.50])
        self.q = np.array([True, False, False, True, True, False, True, False])
        self.y = -4.-.80*(self.x+.05*self.q)+np.linspace(-.01, .01, len(self.x))
        self.s = np.array([.02, .014, .03, .04, .02, .025, .04, .015])

    def test_correlated_row_deletions(self):
        x = np.column_stack((np.ones(len(self.x)), self.x, self.q))
        idx = np.arange(len(x))
        v = np.diag(self.s**2)+np.outer(self.s, self.s)+np.eye(len(x))*.001
        op = gls(self.y, x, v, idx)[1]
        cols = np.array([1, 0, 2])
        blocks = [np.array([6, 0]), np.array([4]), np.array([3, 5])]
        test = without_rows(x, v, op, cols, blocks)
        for i, cut in enumerate(blocks):
            trial = gls(self.y, x, v, np.delete(idx, cut))[1][cols[i]]
            np.testing.assert_allclose(trial, test[i], rtol=0, atol=1.e-12)
        with self.assertRaisesRegex(ValueError, "repeated"):
            without_rows(x, v, op, cols, [blocks[0], blocks[1], blocks[0]])
        with self.assertRaisesRegex(ValueError, "loses identification"):
            without_rows(x, v, op, cols[:1], [idx[self.q]])

    def test_external_maser_enters_once_even_when_the_cepheids_already_use_it(self):
        rng = np.random.default_rng(42)
        rel, leave = rng.normal(size=(2, 5, 9))
        rel[:, 2] = 0.
        r = rng.normal(size=(5, 8))
        r -= r.mean(1, keepdims=True)
        eps = np.array([.5, 1., .2, .7, 1.])
        paths = calibration_paths(rel, leave, {"fit": (r, eps)}, 2)
        for name, anchor, i_band in (("fit", 0, 0), ("fit_anchor", 1, 0), ("fit_anchor_814", 1, 1)):
            # Route one impulse per R22 input through all eight external distances.
            for impulse in np.eye(9):
                mu = eps*(leave@impulse)+(1-eps)*i_band*impulse[2]
                expected = rel@impulse-r@np.r_[mu, np.full(3, anchor*impulse[2])]
                np.testing.assert_allclose(paths[name]@impulse, expected, rtol=0, atol=1.e-12)
        leave[:, 2] = 1.
        common = calibration_paths(rel, leave, {"fit": (r, eps)}, 2)
        np.testing.assert_allclose(common["fit_anchor_814"][:, 2], 0., atol=1.e-12, rtol=0)
        with self.assertRaisesRegex(ValueError, "operator axes"):
            calibration_paths(rel, leave, {"fit": (r, eps)}, 9)
        with self.assertRaisesRegex(ValueError, "weights"):
            calibration_paths(rel, leave, {"fit": (r, eps*2)}, 2)

    def test_signed_changes_come_from_the_single_geometry_row(self):
        with (HERE/"shared_calibration.csv").open() as f:
            rows = {(r["path"], r["host"]): r for r in csv.DictReader(f)}
        for group in ("plotted", "archive"):
            flipped = {h for h in HOSTS if float(rows[group, h]["cross_cal"]) > 0}
            self.assertEqual(flipped, {"N3972", "N4639", "N7250"})
            for h in (*HOSTS, "paired_mean"):
                partial = rows[group, h]
                g = float(partial["by_maser"])
                for suffix in ("_anchor", "_anchor_814"):
                    linked = rows[group+suffix, h]
                    g1 = float(linked["by_maser"])
                    self.assertEqual(partial["by_37_hosts"], linked["by_37_hosts"])
                    self.assertLess(float(linked["cross_cal"]), 0.)
                    self.assertLess(float(linked["cross_full"]), 0.)
                    self.assertAlmostEqual(float(linked["cross_cal"])-float(partial["cross_cal"]),
                                           (g1-g)*.032391**2*(-.199577268), places=10)
                    self.assertAlmostEqual(float(linked["s_R22"])**2-float(partial["s_R22"])**2,
                                           (g1*g1-g*g)*.032391**2, places=9)

    def test_graphical_join_needs_a_bijection(self):
        np.testing.assert_array_equal(match(np.array([1., 2.]), np.array([2.01, 1.]), .02), [1, 0])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            match(np.array([1., 1.]), np.array([1., 2.]), .02)
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            match(np.array([1., 1.01]), np.array([1., 1.01]), .02)

    def test_direct_gaussian_quadrature(self):
        result = posterior(self.x, self.y, self.s, self.q, -.35, .45)
        cdf = adaptive_cdf(self.x, self.y, self.s, self.q, -.35, .45)
        for p, b, delta in zip((.16, .5, .84), result.beta, result.delta, strict=True):
            self.assertAlmostEqual(cdf(slope=b), p, places=6)
            self.assertAlmostEqual(cdf(upper=delta), p, places=6)

    def test_refitting_after_signed_and_band_dependent_shifts(self):
        with (HERE/"calibration_points.csv").open() as f:
            points = list(csv.DictReader(f))
        with (HERE/"tip_fields.csv").open() as f:
            anchor_s = np.array([r["s_tip"] for r in csv.DictReader(f) if r["field"] not in HOSTS], float)
        with (HERE/"pairs.csv").open() as f:
            w = np.array([1/(float(r["a"])**2+float(r["b"])**2) for r in csv.DictReader(f)])
        with (HERE/"colour_posterior.csv").open() as f:
            records = {r["group"]: r for r in csv.DictReader(f) if float(r["lower"]) == -.5}
        k, y, s, eps = np.array([[r[c] for c in ("colour", "M115", "s_bar", "eps")] for r in points], float).T
        applied = np.array([r["LW"] == "F444W" for r in points])
        n = len(w)
        dc, dt = inferred_shifts(.032)
        np.testing.assert_allclose([dc, dt], [-.1538965945, .0161809891], rtol=0, atol=1.e-10)
        for group, col in (("plotted", "plotted_LW"), ("archive", "LW")):
            q = np.array([r[col] == "F444W" for r in points])

            def refit(c, t, i, prefix=None):
                shifted = y.copy()
                shifted[:n] += t-(eps[:n]*c+(1-eps[:n])*i)
                cdf = adaptive_cdf(k, shifted, s, q, -.5, .5)
                b = brentq(lambda z: cdf(slope=z)-.5, -4., 2.)
                d = brentq(lambda z: cdf(upper=z)-.5, -.5, .5)
                if prefix:
                    self.assertAlmostEqual(b, float(records[group][prefix+"_beta"]), places=6)
                    self.assertAlmostEqual(d, float(records[group][prefix+"_delta"]), places=6)
                x = k+d*applied
                return c-t+b*(np.average(x[:n], weights=w)-np.average(x[n:], weights=anchor_s**-2))

            ref = refit(0., 0., 0.)
            for key, c, t, i, prefix in (("fixed_x", dc, dt, dt, "shifted"), ("reverse", -dc, -dt, -dt, "reverse"),
                                         ("fixed_814", dc, dt, 0., None)):
                self.assertAlmostEqual(refit(c, t, i, prefix)-ref, float(records[group][key]), places=7)
            h = 1.e-5
            derivative = (refit(h, 0., 0.)-refit(-h, 0., 0.))/(2*h)
            self.assertAlmostEqual(derivative, float(records[group]["response"]), delta=2.e-6)

    def test_confounded_or_unbounded(self):
        with self.assertRaisesRegex(ValueError, "confounded"):
            posterior(self.q*1., self.y, self.s, self.q)
        for kwargs in ({"hi": np.inf}, {"bins": 100000}, {"lo": 1.}):
            with self.assertRaisesRegex(ValueError, "posterior domain"):
                posterior(self.x, self.y, self.s, self.q, **kwargs)
        with self.assertRaisesRegex(ValueError, "missing band"):
            sep_distance(self.y, self.x, self.q, self.s, 7)

    def test_signed_perturbations_and_anchor_cancellation(self):
        d = difference(5, self.s[-3:])
        x = np.column_stack((np.ones(len(self.x)), self.x, self.q))
        grouped = x.copy()
        grouped[[1, 3], 2] = grouped[[3, 1], 2]
        _, op, _, _ = linear(grouped, self.y, self.s)
        r = d@x@op

        def check(m, external):
            beta = np.linalg.lstsq(grouped/self.s[:, None], (m-external)/self.s, rcond=None)[0]
            return d@(x@beta-m)

        ref = check(self.y, np.zeros(len(x)))
        for v in np.eye(len(x)):
            np.testing.assert_allclose(check(self.y, v)-ref, -r@v, atol=1e-12)
            np.testing.assert_allclose(check(self.y+v, np.zeros(len(x)))-ref, (r-d)@v, atol=1e-12)
        np.testing.assert_allclose(r.sum(1), 0., atol=1e-12)
        self.assertAlmostEqual(float(np.linalg.norm(d@np.ones(len(x)))), 0.)
        with self.assertRaisesRegex(ValueError, "singular"):
            linear(x[:, [1, 1]], self.y, self.s)


if __name__ == "__main__":
    unittest.main()
