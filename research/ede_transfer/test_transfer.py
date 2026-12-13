"""Small independent checks. No external archives, compiler or solver needed."""

import csv
import unittest
from fractions import Fraction as Q
from itertools import product
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy.special import spherical_jn

import cmb
import coupling as c
import margins
import recovery as r
import replay
import solvers as s


def toy(i=1):
    def smooth(k):
        return 3e4 / (1 + (k/.075)**2)

    lin = SimpleNamespace(h=.68, rd=147., dm=np.arange(1, 15)*450., dh=np.repeat(3100., 14),
                          growth=np.repeat(.82, 6))
    return SimpleNamespace(index=i, lin=lin, nw=smooth,
                           w=lambda k: smooth(k)*.07*np.sin(100*k)*np.exp(-12*k*k))


class Physics(unittest.TestCase):
    def test_candidate(self):
        params = dict(h=.7087, omega_b=.022606, omega_cdm=.12736, fEDE=.09, log10z_c=3.54)
        z, radius = s.fluid(params)
        self.assertAlmostEqual(z, 1061.014140851, places=8)
        self.assertAlmostEqual(radius, 140.73532346, delta=1e-6)
        self.assertGreater(s.fluid(dict(params, fEDE=0.), z)[1], radius)

    def test_peak_from_densities(self):
        def sample(zc, fraction):
            def values(a, vars):
                self.assertEqual(vars, ["tot", "de"])
                z = 1/a-1
                tot = 1+z
                return dict(tot=tot, de=tot*fraction*np.exp(-((z-zc)/100)**2))
            return SimpleNamespace(get_background_densities=values)

        z, f = s.camb_peak(sample(10**3.54, .09))
        self.assertAlmostEqual(z, round(10**3.54, 1))
        self.assertAlmostEqual(f, .09, places=7)
        for history in (sample(3300, .09), sample(10**3.54, .1), sample(5000, .09)):
            with self.assertRaisesRegex(ValueError, "missed scalar peak"):
                s.camb_peak(history)

    def test_growth(self):
        k = np.geomspace(.001, 1., 9)
        spectra = k[None, :] * (1 + np.array(s.Z_PK)[:, None])**-1.6
        np.testing.assert_allclose(s.growth_rate(k, spectra), .8, atol=2e-7)

    def test_separation(self):
        rng = np.random.default_rng(42)
        m = [rng.normal(size=(n, 3)) for n in (135, 613)]
        ref = [m[0]*[2., 3., 4.], 2*m[1]]
        a, pa, p, pp = cmb.separation(m, ref)
        self.assertTrue(a > 0 and p > 0 and max(pa, pp) < 1e-20)
        for group in ref:
            group[1, 0] += 2
        a, pa, p, pp = cmb.separation(m, ref)
        self.assertTrue(0 < pa < a and 0 < pp < p)

    def test_polarization_convention(self):
        y = np.array([3., 1., -2.])
        diag = np.array([2., .3, 5.])
        unit = np.array([3.2, 1.5, 2.5])
        projected = y, np.diag(diag), unit[:, None]

        def score(likes, cl, gain, pol):
            tt, te, ee = unit/gain**2
            act = [tt, te/pol, ee/pol**(1 if likes == "wrong" else 2)]
            plik = [tt, te, ee]
            return dict(act=sum((act-y)**2/diag), plik=sum((plik-y)**2/diag))

        with (patch.object(cmb, "act", return_value=projected),
              patch.object(cmb, "plik", return_value=projected),
              patch.dict("sys.modules", {"spectral_point": SimpleNamespace(cmb_scores=score)})):
            cmb.check_scores(None, "correct", None)
            with self.assertRaisesRegex(ValueError, "CMB release disagreement"):
                cmb.check_scores(None, "wrong", None)

    def test_shell_primitives(self):
        k = np.array([.0005, .001, .005, .01, .1, .2, 1.2, 2.4])
        nodes, w = np.polynomial.legendre.leggauss(40)
        radius = r.S[:, None]+2*nodes
        for ell in (0, 2):
            kernel = spherical_jn(ell, radius[:, :, None]*k)
            avg = ((w*radius**2)[:, :, None]*kernel).sum(axis=1) * 6/r.SHELL[:, None]
            np.testing.assert_allclose(r.bessel(ell, k), (-1)**(ell//2)*avg, atol=5e-11, rtol=0)


class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = r.Grid()
        cls.exp = r.Experiment(cls.g, toy())

    def test_white_noise(self):
        volume, density = 1.2e8, 3e-4
        cov = self.g.covariance(np.zeros_like(self.g.k*self.g.mu), 2, volume, density)
        variance = 2/(volume*density**2 * (4*np.pi/3)*r.SHELL)
        np.testing.assert_allclose(cov, np.diag(np.r_[variance, 5*variance]), rtol=2e-15)

    def test_profile(self):
        e = self.exp
        data = np.sin(np.arange(2*len(r.S)))
        t = e.template.lin
        design = self.g.nuisance(2, 2*np.pi/(t.rd*t.h))
        # Directly solve for nuisance amplitudes independently of the QR projection.
        residual = np.linalg.solve(np.linalg.cholesky(e.cov), np.column_stack((design, data)))
        residual = np.vstack((residual, np.eye(7)[4:6]/1e4))
        X, y = residual[:, :-1], residual[:, -1]
        loss = np.linalg.norm(y - X @ np.linalg.lstsq(X, y, rcond=None)[0])
        self.assertAlmostEqual(np.linalg.norm(e.profile @ data)/loss, 1., places=11)

    def test_recover_and_conflict(self):
        for i in (0, 1):
            t = toy(i)
            e = r.Experiment(self.g, t)
            true, mean = e.inject(t)
            np.testing.assert_allclose(e.fit(true, mean).shift, 0., atol=1e-8)
            truth = np.array([.977, 1.027 if i else 1.])
            data = e.template_vector(*truth, e.bias, 1., 2., 3., e.parallel)
            fit = e.fit(truth, data, start=(1.02, .98))
            np.testing.assert_allclose(fit.shift, 0., atol=1e-8)
            self.assertTrue(r.Fit(truth/[1.01, 1], fit.fitted, fit.cost).flagged(i == 0))
            with self.assertRaisesRegex(r.FitRefused, "work limit"):
                e.fit(truth, data, limit=1)
            with self.assertRaisesRegex(ValueError, "bad mock"):
                e.fit(truth, data[:-1])

    def test_wrong_acoustic_pattern(self):
        for i in (0, 1):
            # Keep the declared distances and ruler fixed. Change the oscillations themselves.
            source = toy(i)
            source.w = lambda k: source.nw(k)*.07*np.sin(101*k)*np.exp(-12*k*k)
            e = r.Experiment(self.g, toy(i))
            fit = e.fit(*e.inject(source))
            np.testing.assert_array_equal(fit.truth, [1., 1.])
            self.assertAlmostEqual(fit.fitted[0], 100/101, delta=1e-4)
            self.assertTrue(fit.flagged(i == 0))

    def test_native_mapping_and_volume(self):
        e, m = self.exp, toy()
        m.lin.h *= 1.02
        m.lin.dm *= .97
        m.lin.dh *= 1.01
        m.lin.rd *= .98
        target, actual = e.inject(m)
        np.testing.assert_allclose(r.axes(*target), np.array([.97, 1.01])/.98)
        x, y = self.g.k*np.sqrt(1-self.g.mu**2)/(.97*1.02), self.g.k*self.g.mu/(1.01*1.02)
        k = np.hypot(x, y)
        pk = (e.bias + e.growth*(y/k)**2)**2 * (
            m.nw(k)/(1+2*y**2)**2 + m.w(k)*np.exp(-.5*((3*x)**2 + (e.parallel*y)**2)))
        expected = self.g.transform(pk, 2)/(.97**2*1.01*1.02**3)
        np.testing.assert_allclose(actual, expected, atol=1e-14)
        with self.assertRaisesRegex(ValueError, "mismatched tracer"):
            e.inject(toy(0))

    def test_order_and_missing_forest(self):
        fits = {t[0]: r.Fit(np.ones(2), r.dilations(.991, 1.003), 0.) for t in r.TRACERS}
        with self.assertRaisesRegex(ValueError, "Ly-alpha"):
            replay.calibrated(fits)
        x = replay.calibrated(fits, (1.e-3, 2.e-3))
        np.testing.assert_allclose(x, [(.991**2*1.003)**(1/3)-1, *([-.009, .003]*5), .001, .002])
        fits.pop("LRG2")
        with self.assertRaisesRegex(ValueError, "missing or reordered"):
            replay.calibrated(fits, (0., 0.))


class Coupling(unittest.TestCase):
    def test_long_mode_cancellation(self):
        k, mu, nu, phi = .15, .55, .8, .3
        for p in (1e-7, 1e-8):
            q = np.sqrt(k**2+p**2-2*k*p*nu)
            args = (k, mu, p, q, nu, phi, np.ones(2), 2., .8, 2., .8)
            # Shifted uniform and galaxy densities cancel the matched 1/p term.
            self.assertLess(abs(c.kernel(*args, 15.)), 10.)
            self.assertGreater(abs(c.kernel(*args, 1e11)), 1e5)

    def test_isolate_quadratic_bias(self):
        # The even part of the +1 and -1 runs minus b2=0 is a scalar convolution.
        # Integrate directly over both sides of the triangle without the half-space trick.
        k = .135
        source = SimpleNamespace(nw=lambda x: 0*x, w=lambda x: np.exp(-50*x*x))
        args = (np.array([.99, 1.03]), 1.5, .8, 1.6, .9, 15.)
        terms = c.Quadrature(True).integral(k, .32, source, args)
        observed = .5*(terms[3]+terms[4])-terms[0]
        u, w = np.polynomial.legendre.leggauss(90)
        u, w = (u+1)/2, w/2

        def radial(x):
            return x*source.w(x)*np.exp(-(x/.35)**4)

        integral = 0.
        for lo, hi in ((.0001, k-.0001), (k-.0001, k+.0001), (k+.0001, .9)):
            p = (lo + u*(hi-lo))[:, None]
            q0 = np.maximum(abs(p-k), .0001)
            q = q0 + u*(p+k-q0)
            integral += (hi-lo) * (w @ (radial(p)*(p+k-q0)*radial(q)) @ w)
        expected = integral / (8*np.pi**2*k)
        self.assertAlmostEqual(observed/expected, 1., places=9)


class ConditionalBounds(unittest.TestCase):
    def test_dense_corners(self):
        n = len(margins.AXES)+2
        cov = [[Q(3+i if i == j else 0) for i in range(n)] for j in range(n)]
        for i in range(1, n, 2):
            cov[i][i+1] = cov[i+1][i] = -Q(i, 2)
        s.locked.check_covariance(cov)
        rows = [(0, None, Q(12*i+46, 10)) for i in range(n)]
        d = [margins.Interval(Q(5+i), Q(5+i)) for i in range(n)]
        box = [(-Q(i+1, 100), Q(2, 100)) for i in range(n)]
        value, shifts = margins.worst(rows, cov, d, Q(1), box)
        # Compare with all 8,192 signs using the entire inverse covariance.
        grid = np.array(list(product(*box)), dtype=float)
        residual = (1+grid)*np.arange(5, 5+n) - np.array([float(x[2]) for x in rows])
        scores = ((residual @ np.linalg.inv(np.array(cov, dtype=float)))*residual).sum(axis=1)
        self.assertEqual(value.lo, value.hi)
        self.assertAlmostEqual(float(value.lo), scores.max(), places=12)
        np.testing.assert_array_equal(np.array(shifts, dtype=float), grid[scores.argmax()])
        with self.assertRaisesRegex(ValueError, "Ly-alpha"):
            margins.worst(rows, cov, d, Q(1), box[:-2])
        cov[0][1] = cov[1][0] = Q(1, 10**30)
        with self.assertRaisesRegex(ValueError, "cross-block"):
            s.locked.check_covariance(cov)

    def test_completeness(self):
        with (s.HERE / "shifts.csv").open() as f:
            reader = csv.reader(f)
            self.assertEqual(tuple(next(reader)), margins.HEADER)
            rows = [row for row in reader if row[1] == "ede"]
        bounds = margins.hull(rows)
        self.assertTrue(all(lo <= 0 <= hi for lo, hi in bounds))
        for row in rows:
            self.assertTrue(all(lo <= Q(x)/100 <= hi
                                for x, (lo, hi) in zip(row[4:-1], bounds, strict=True)))
        for broken in (rows[:-1], rows+[rows[-1]], [rows[0][:-1], *rows[1:]]):
            with self.assertRaisesRegex(ValueError, "duplicate|missing"):
                margins.hull(broken)

    def test_extension(self):
        with (s.HERE / "shifts.csv").open() as f:
            box = margins.hull(list(csv.reader(f))[1:])
        with (s.HERE / "coupling.csv").open() as f:
            rows = list(csv.reader(f))
        new = margins.extend(box, iter(rows))
        self.assertTrue(all(c <= a <= b <= d for (a, b), (c, d) in zip(box, new, strict=True)))
        self.assertEqual([i for i in range(len(new)) if box[i] != new[i]], [0, 2, 4, 6, 8, 10])
        for bad in (rows[:-1], rows+[rows[-1]]):
            with self.assertRaisesRegex(ValueError, "duplicate|missing"):
                margins.extend(box, iter(bad))

    def test_brackets(self):
        for name in ("margins", "extended"):
            with (s.HERE / (name+".csv")).open() as f:
                self.check_bracket(list(csv.DictReader(f)))

    def check_bracket(self, results):
        self.assertEqual(len(results), 12)
        for mode in ("lya", "all"):
            rows = [row for row in results if row["extra"] == mode]
            a, b, c, d, e, f = [Q(row["radius_pct"]) for row in rows]
            self.assertTrue(a == b == 0 < c == d < e == f and e-d == Q(1, 10**7))
            self.assertTrue(max(Q(x["max_hi"]) for x in rows[:4]) < 25
                            < max(Q(x["max_lo"]) for x in rows[4:]))


if __name__ == "__main__":
    unittest.main()
