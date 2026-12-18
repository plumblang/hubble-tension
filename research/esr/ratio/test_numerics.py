"""Independent synthetic checks of the observable bridges and likelihoods."""

import unittest
from types import SimpleNamespace

import numpy as np
from scipy.integrate import quad
from scipy.linalg import cholesky

from anisotropy import sharp
from direct import P95, Pair, fieller, limits
from envelopes import areas, solve
from geometry import Geometry
from joint import remove
from joint_shape import History
from lightcone import distance
from marginals import Rate, optimize
from releases import AP, DH, DM, DV, TARGET, Block
from witnesses import Change


class Ratios(unittest.TestCase):
    def test_gaussian_inversion(self):
        y = np.array([13.0, 19.0])
        C = np.array([[0.19, -0.05], [-0.05, 0.11]])
        p = Pair("toy", TARGET, y, C, "known")
        l, h = p.bounds(P95)
        for r in (l, h):
            v = np.array([r, 1])
            inv = np.linalg.inv(C)
            x = (v @ inv @ y) / (v @ inv @ v)
            self.assertAlmostEqual((x * v - y) @ inv @ (x * v - y), P95)
            self.assertAlmostEqual(p.cost(r), P95)
        np.testing.assert_allclose(p.bounds(P95), fieller(13 * y, 169 * C, P95))
        a, b = p.bounds(P95, rho=-1)
        self.assertTrue(a < l < p.value < h < b)
        with self.assertRaises(ValueError):
            fieller([3.0, 1.0], np.eye(2), P95)
        with self.assertRaises(ValueError):
            p.bounds(P95, rho=-1.1)

    def test_true_slope_inside_transport(self):
        for native in ((0.706, 1.49), (0.698, 1.48), (0.72, 1.526)):
            lo, hi = limits(native)
            for i in np.linspace(0.0, 2.0, 15):
                r = ((1 + native[0]) / (1 + native[1])) ** i
                true = (1.7 / 2.5) ** i
                self.assertTrue(lo * r - 1e-14 <= true <= hi * r + 1e-14)
        with self.assertRaises(ValueError):
            limits((0.3, 0.4))

    def test_rate_counts_and_order(self):
        data = [Rate("low", "bao", 0.7, 19.0, 0.2), Rate("high", "bao", 1.5, 13.0, 0.4)]
        bounds = optimize(data, 1.0, (0.0, 2.0))
        np.testing.assert_allclose([r[0] for r in bounds], [12.6 / 19.2, 13.4 / 18.8])
        data = [Rate("h1", "", 0.7, 120.0, 1.0), Rate("h2", "", 1.5, 80.0, 2.0)]
        self.assertFalse(optimize(data, 2.0, (0.0, 2.0)))

    def test_correlated_omission_is_blocked(self):
        b = Block(
            np.array(TARGET),
            np.ones(2),
            np.array([[1.0, 0.1], [0.1, 1.0]]),
            np.array([DH, DH]),
        )
        with self.assertRaises(ValueError):
            remove(b, [0.7])

    def test_distance_covariance_and_intercepts(self):
        rng = np.random.default_rng(5)
        z = np.array([0.58, 0.61, 0.68, 0.72, 0.83, 1.18, 1.27, 1.45, 1.56, 1.7])
        ids = np.arange(len(z)) % 2
        u = rng.normal(size=(10, 10))
        C = 0.01 * np.eye(10) + u @ u.T / 200
        f = np.log(10) / 5
        sn = SimpleNamespace(
            z=z,
            hel=z,
            cal=z < 0,
            survey=ids,
            y=0.12 * ids + 42.0 + np.log((1 + z) * z) / f,
        )
        estimates = []
        for W in (np.linalg.inv(cholesky(C, lower=True)), cholesky(np.linalg.inv(C))):
            sn.W = W
            e = distance(sn, TARGET, 0.2, True)
            self.assertAlmostEqual(e.y, np.log(1.5 / 0.7), places=10)
            self.assertAlmostEqual(e.survey_l1, 0.0)
            self.assertAlmostEqual(
                e.sigma**2, f**2 * (e.weight @ C[np.ix_(e.idx, e.idx)] @ e.weight)
            )
            self.assertLess(len(e.idx), len(z))
            self.assertTrue(e.bias_min <= 0 <= e.bias_max)
            estimates.append(e)
        np.testing.assert_allclose(estimates[0].weight, estimates[1].weight, atol=1e-11)


class Shape(unittest.TestCase):
    def test_cell_limits(self):
        rng = np.random.default_rng(100)
        for _ in range(10):
            x, y = np.sort(rng.uniform(1, 3.5, 2))
            a = rng.uniform(0.5, 1.0)
            b = a * (x / y) ** rng.uniform(0, 2)
            l, h = areas(np.array([x - 1, y - 1]), np.array([a, b]))
            self.assertAlmostEqual(
                l[0],
                quad(
                    lambda u, a=a, b=b, x=x: max(b, a * (x / u) ** 2),
                    x,
                    y,
                    points=[x * np.sqrt(a / b)],
                )[0],
            )
            self.assertAlmostEqual(
                h[0],
                quad(
                    lambda u, a=a, b=b, y=y: min(a, b * (y / u) ** 2),
                    x,
                    y,
                    points=[y * np.sqrt(b / a)],
                )[0],
            )

    def test_exact_radial_cone(self):
        g = Block(
            np.array(TARGET),
            np.array([19.0, 13.0]),
            np.diag([0.09, 0.16]),
            np.repeat(DH, 2),
        )
        low, high = fieller(g.y[::-1], g.cov[::-1, ::-1], P95)
        end = [solve(g, budget=P95, sign=s).ratio for s in (1, -1)]
        np.testing.assert_allclose(end, [low, high], atol=1e-6)
        self.assertAlmostEqual(solve(g, fixed=13 / 19).chi, 0.0, places=6)

    def test_shape_arcs(self):
        z = np.array([0.4, 0.706, 1.0, 1.49, 2.3])
        for power in (0.0, 0.7, 1.0, 1.9, 2.0):
            f = (1 + z) ** power * np.array(
                [quad(lambda u, p=power: (1 + u) ** (-p), 0.0, a)[0] for a in z]
            )
            (l, h), paths = sharp(z, np.column_stack([f, f]))
            true = (1.7 / 2.5) ** power
            self.assertTrue(l - 1e-7 <= true <= h + 1e-7)
            self.assertEqual(len(paths), 8)
        with self.assertRaises(ValueError):
            sharp(z, np.ones((5, 2)) * 0.1)

    def test_history_derivative(self):
        cc = Block(
            np.array([0.5, 0.8]),
            np.array([93.0, 111.0]),
            np.array([[25.0, 12.0], [12.0, 45.0]]),
            np.repeat("cc", 2),
        )
        b = Block(
            np.array([0.3, 0.6, 0.6]),
            np.array([8.0, 16.0, 20.0]),
            np.eye(3),
            np.array([DV, DM, DH]),
        )
        p = History(cc, b)
        t = p.initial(0.8)
        v = np.random.default_rng(17).normal(size=len(t))
        d = 1e-6
        num = (p.state(t + d * v)[0] - p.state(t - d * v)[0]) / (2 * d)
        self.assertAlmostEqual(num, p.state(t)[1] @ v, places=5)

    def test_anisotropy_not_scaled(self):
        g = Block(
            np.array([0.4, 0.8]), np.array([11.0, 1.0]), np.eye(2), np.array([DM, AP])
        )
        a = Geometry(g)
        v, d = a.prediction(
            np.array([0.8, 0.5]),
            np.array([0.35, 0.52]),
            np.ones((2, 1)),
            np.ones((2, 1)),
        )
        pred, _, amp = a.profile(v, d, a.yw)
        np.testing.assert_allclose(pred, [11.0, 1.04])
        self.assertAlmostEqual(amp[0], 11 / 0.35)

    def test_counterexamples(self):
        omega = 0.30293
        init = np.sqrt((1 + omega * (1.7**3 - 1)) / (1 + omega * (2.5**3 - 1)))
        pair = Change(omega, init, 0.65212, 0)
        a, b = pair.at(TARGET)[0]
        self.assertAlmostEqual(b / a, 0.65212)
        s = pair.at(np.linspace(0, 2.5, 10001))[1]
        self.assertTrue(min(s) > 0 and max(s) < 2)

        def poly(t):
            return (1 - t * t) ** 3 * (1 - 27 * t * t + 66 * t**4)

        for ends in [(-1.0, 0.0), (0.0, 1.0)]:
            self.assertAlmostEqual(quad(poly, *ends)[0], 0.0)
            self.assertAlmostEqual(quad(lambda t: t * poly(t), *ends)[0], 0.0)
