"""Cross-check the certificate without using any measured indicator differences."""

import csv
from dataclasses import replace
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import numpy as np
from scipy.special import ndtr, roots_hermitenorm, roots_legendre

import nonlinear as study
import nonlinear_bounds as bounds
import nonlinear_ceiling as ceiling
import nonlinear_rule as rule


def interpolated(r):
    # Interpolate locally, extrapolating both end segments.
    values = np.asarray(rule.HEIGHTS) / 1e9
    u = (r + 5) * 4
    i = np.clip(np.floor(u).astype(int), 0, 39)
    return values[i] + (u - i) * (values[i + 1] - values[i])


def score_axes(design):
    sd = np.sqrt(design.v) / 1000
    axes = np.array(rule.ROWS) * sd
    axes[0] /= np.linalg.norm(axes[0])
    axes[1:] -= np.outer(axes[1:] @ axes[0], axes[0])
    axes[1:] /= np.linalg.norm(axes[1:], axis=1)[:, None]
    return axes / sd, axes @ axes.T


def probabilities(means, corr, n):
    """Integrate over R, using correlation derivatives for the two- and three-score CDFs."""
    nodes, weights = roots_legendre(n)
    partition = np.r_[-18.0, np.linspace(-5, 5, 41), 18.0]
    half = np.diff(partition)[:, None] / 2
    r = (partition[:-1, None] + half * (1 + nodes)).ravel()
    dr = (half * weights).ravel()
    cut = interpolated(r)
    # From independent scores to the true correlation along a straight segment.
    tau = (1 + nodes) / 2
    answer = []
    for mr, my, mb, mc in means:
        dx = np.exp(-((r - mr) ** 2) / 2) * dr / np.sqrt(2 * np.pi)
        a, b, c = np.broadcast_arrays(cut - my, 3.679 - mb, 3.708 - mc)
        limits = [a[:, None], b[:, None], c[:, None]]
        joint = ndtr(a) * ndtr(b) * ndtr(c)
        rejection = [1 - dx @ ndtr(a)]
        for i, j, k in [(0, 1, 2), (0, 2, 1), (1, 2, 0)]:
            x, y, z = limits[i], limits[j], limits[k]
            rho = corr[i, j]
            h, u, v = tau * rho, tau * corr[i, k], tau * corr[j, k]
            det = 1 - h * h
            pdf = np.exp(-(x * x + y * y - 2 * h * x * y) / (2 * det)) / (
                2 * np.pi * np.sqrt(det)
            )
            if i == 0:
                pair = ndtr(a) * ndtr(limits[j][:, 0]) + rho * (pdf @ weights) / 2
                rejection.append(1 - dx @ pair)
            left, right = (u - h * v) / det, (v - h * u) / det
            conditional = ndtr(
                (z - left * x - right * y) / np.sqrt(1 - u * left - v * right)
            )
            joint += rho * ((pdf * conditional) @ weights) / 2
        answer.append([*rejection, 1 - dx @ joint])
    return np.asarray(answer)


def mixture_integral(points, h, axes):
    """Direct conditional integration without the scalar excess interpolator."""
    (px, wx), (py, wy), (pz, wz) = [
        (np.exp(z[:, None] * a - a * a / 2), w)
        for a, (z, w) in zip(points.T, axes, strict=True)
    ]
    p = np.array(list(ceiling.MIX.values())) / 1e5
    value = 0
    for x, weight in zip(px, wx, strict=True):
        g = (x * p * py) @ pz.T
        t = h / 2 + np.log(16.06 / g) / h
        value += weight * (wy @ (g * ndtr(h - t) - 16.06 * ndtr(-t)) @ wz)
    return value


def interpolation_masses(limit, n):
    # Integrate each linear basis function by quadrature, without CDF subtraction.
    z = np.linspace(-limit, limit, 2 * limit * n + 1)
    x, w = roots_legendre(12)
    t = (1 + x) / 2
    pdf = np.exp(-((z[:-1, None] + t / n) ** 2) / 2) / np.sqrt(2 * np.pi)
    left = pdf @ (w * (1 - t) / (2 * n))
    right = pdf @ (w * t / (2 * n))
    return z, np.r_[left, 0] + np.r_[0, right]


def decimal_gaussian(x):
    """Independent positive series for Phi-1/2, sharing no Taylor coefficients."""
    pi = D(
        "3.141592653589793238462643383279502884197169399375105820974944592307816406286"
    )
    density = (-x * x / 2).exp() / (2 * pi).sqrt()
    area = term = x
    for i in range(1, 370):
        term *= x * x / (2 * i + 1)
        area += term
        if area + term == area:
            break
    return density, D(".5") + density * area


class Arithmetic(unittest.TestCase):
    def test_gaussian_enclosures(self):
        with localcontext() as ctx:
            ctx.prec = 100
            for z in (
                "0",
                "0.00000000001",
                "0.8",
                "2.71828",
                "3.679",
                "3.708",
                "7.999999",
                "8",
                "9",
            ):
                x = D(z)
                for sign in (-1, 1):
                    density, probability = decimal_gaussian(sign * x)
                    lo, hi = bounds.cdf(sign * F(x))
                    self.assertLessEqual(lo, F(probability))
                    self.assertGreaterEqual(hi, F(probability))
                lo, hi = bounds.density(F(x))
                self.assertLessEqual(lo, F(density))
                self.assertGreaterEqual(hi, F(density))
            for z in ("-50", "-32", "-0.123", "0", "0.03", "19", "50"):
                x = F(D(z).exp())
                lo, hi = bounds.exp(F(z))
                self.assertLessEqual(lo, x)
                self.assertGreaterEqual(hi, x)
            for x in (F(0), F(1, 23), F(37), F(11) ** 50):
                a, b = bounds.root(x)
                self.assertTrue(a * a <= x < b * b)
                self.assertTrue(F(study.outward(x, False)) <= x <= F(study.outward(x)))
        with self.assertRaises(ValueError):
            bounds.root(-1)
        with self.assertRaises(ValueError):
            bounds.exp(51)

    def test_strict_inequalities(self):
        for x, y, z in product(range(-4, 5), repeat=3):
            self.assertEqual(rule.above_line(x * abs(x), y * abs(y), z), x + y > z)
        for x, y in rule.KNOTS:
            self.assertEqual(min(a * x + b for a, b in rule.LINES), y)
        for x in (F(-20), F(-11, 2), F(23, 4), F(40)):
            self.assertAlmostEqual(
                float(min(a * x + b for a, b in rule.LINES)), interpolated(float(x))
            )
        with self.assertRaises(ValueError):
            rule.boundary([(0, 0), (1, 1), (2, 2)])
        with self.assertRaises(ValueError):
            rule.boundary([(0, 0), (1, 1), (2, 1), (3, 0)])

    def test_secant_masses_and_excess(self):
        for limit, n in ceiling.BOX:
            weights = ceiling.secants(limit, n)
            _, reference = interpolation_masses(limit, n)
            np.testing.assert_allclose(
                [w / ceiling.SCALE for _, w in weights], reference, rtol=0, atol=5e-17
            )
            mass = F(sum(w for _, w in weights), ceiling.SCALE)
            self.assertGreaterEqual(mass, 2 * bounds.cdf(limit)[1] - 1)
            self.assertLess(mass, 1 + F("1e-15"))
            self.assertEqual(sum(x * w for x, w in weights), 0)
        h = F("1.361223")
        grid, values = ceiling.excess_table(h)
        self.assertEqual(ceiling.excess_upper(0, grid, values), 0)
        self.assertEqual(ceiling.excess_upper(grid[-1] + 1, grid, values), grid[-1] + 1)
        with localcontext() as ctx:
            ctx.prec = 80
            height, lam = D("1.361223"), D("16.06")
            for a, b in zip(grid, grid[1:]):
                g = (a + b) // 2
                x = D(g) / ceiling.SCALE
                t = height / 2 + (lam / x).ln() / height
                value = (
                    x * decimal_gaussian(height - t)[1] - lam * decimal_gaussian(-t)[1]
                )
                bound = D(ceiling.excess_upper(g, grid, values)) / ceiling.SCALE
                self.assertGreaterEqual(bound, value)


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.design = rule.read_design()
        cls.patterns, cls.labels, cls.masks = study.read_masks()
        cls.weights, cls.corr = score_axes(cls.design)
        cls.null, cls.powers = rule.lower(cls.design, cls.patterns)
        cls.upper = ceiling.upper(cls.design, cls.patterns)

    def test_design_only_and_support(self):
        # The design has no dependence on the outcome columns of either source.
        def reduced(path, pin):
            cols = (
                ("host", "a", "b")
                if path.name == "pairs.csv"
                else ("field", "LW", "colour")
            )
            rows = csv.DictReader(study.source(path, pin))
            return [",".join(cols)] + [",".join(row[c] for c in cols) for row in rows]

        with patch.object(rule.colour, "source", side_effect=reduced):
            self.assertEqual(rule.read_design(), self.design)
        self.assertEqual(len(self.patterns), 45)
        for row in csv.DictReader(self.masks.splitlines()):
            mask = row["id"][1:11]
            lo, hi = self.patterns[mask]
            for w in [float(row["w_lo"]), float(row["w_hi"])]:
                x = 1.032 ** (1 / w) - 1
                self.assertTrue(0 < float(row["x_lo"]) < x < float(row["x_hi"]) < 0.15)
                amplitude = 11.25 * np.log10(1 + x) - 2.5 * np.log10(
                    (1 - 0.04663 * (1 + x) ** 8.389) / 0.95337
                )
                self.assertTrue(float(lo) < amplitude < float(hi))
        changed = dict(self.patterns)
        changed["0000000001"] = (F(".2"), F(".3"))
        with self.assertRaises(ValueError):
            ceiling.geometry(self.design, changed)

    def test_exact_cancellation_and_decisions(self):
        d = self.design
        np.testing.assert_allclose(self.corr[0], [1, 0, 0, 0], atol=1e-14)
        self.assertGreater(abs(self.corr[2, 3]), 0.001)
        for c in d.scores():
            self.assertEqual(sum(c), 0)
            self.assertEqual(sum(x * k for x, k in zip(c, d.k, strict=True)), 0)
            self.assertEqual(sum(x * q for x, q in zip(c, d.q, strict=True)), 0)
        self.assertFalse(d.reject([0] * 10))
        self.assertTrue(d.reject([-1] * 9 + [-2]))
        rng = np.random.default_rng(7463)
        seen = set()
        for bits, (lo, _) in self.patterns.items():
            for scale in (0, 1, 2, 4):
                z = [
                    F(int(n), 1000) - scale * lo * int(b)
                    for b, n in zip(bits, rng.integers(-300, 301, 10), strict=True)
                ]
                r, y, b, c = -self.weights @ np.array(z, float)
                cuts = (bool(y > interpolated(r)), bool(b > 3.679), bool(c > 3.708))
                seen.add(cuts)
                self.assertEqual(d.reject(z), any(cuts))
                shifted = [
                    x + F(19) - F(863, 10**6) * k + F(22, 7) * q
                    for x, k, q in zip(z, d.k, d.q, strict=True)
                ]
                self.assertEqual(d.reject(shifted), any(cuts))
        for i in range(3):
            self.assertIn(tuple(j == i for j in range(3)), seen)
        with self.assertRaises(ValueError):
            d.reject([0] * 9)
        with self.assertRaises(ValueError):
            replace(d, k=(d.k[0] + 1, *d.k[1:])).scores()
        with self.assertRaises(ValueError):
            replace(d, q=(0, *d.q[1:])).scores()
        with self.assertRaises(ValueError):
            replace(d, v=(0, *d.v[1:])).scores()
        with self.assertRaises(ValueError):
            d.scores((rule.ROWS[0], *rule.ROWS[:3]))

    def test_probability_bounds_and_rays(self):
        means = (
            np.array(
                [
                    [float(lo) * int(b) for b in mask]
                    for mask, (lo, _) in self.patterns.items()
                ]
            )
            @ self.weights.T
        )
        all_means = np.vstack((np.zeros((1, 4)), means))
        p = probabilities(all_means, self.corr[1:, 1:], 32)
        np.testing.assert_allclose(
            p, probabilities(all_means, self.corr[1:, 1:], 24), atol=1e-9, rtol=0
        )
        size = p[0, 0] + ndtr(-3.679) + ndtr(-3.708)
        self.assertTrue(p[0, 3] < size < float(sum(self.null)) < 0.004991730)
        self.assertAlmostEqual(size, 0.00499080567, places=10)
        self.assertAlmostEqual(p[0, 3], 0.0049649340, places=9)
        self.assertAlmostEqual(p[1:, 3].min(), 0.1525000412, places=9)
        for mask, row in zip(self.patterns, p[1:], strict=True):
            j, nominal, error = self.powers[mask]
            self.assertTrue(
                0.152467 < float(nominal - error) < row[j + 1] <= row[3] + 1e-12
            )
            self.assertLess(abs(float(nominal) - row[j + 1]), float(error))
        self.assertAlmostEqual(p[1:, 1:3].max(axis=1).min(), 0.1524821452, places=9)
        last = p[1:, 3]
        for scale in (1.1, 1.5, 2):
            new = probabilities(scale * means, self.corr[1:, 1:], 32)[:, 3]
            self.assertTrue(np.all(new >= last - 1e-10))
            last = new

    def test_mixture_geometry_and_integral(self):
        d = self.design
        sigma = np.sqrt(d.v) / 1000
        nuisance = (
            np.column_stack((np.ones(10), d.q, np.array(d.k) / 1000)) / sigma[:, None]
        )
        raw = (
            np.array(
                [
                    [float(sum(self.patterns[m]) / 2) * int(i) for i in m]
                    for m in ceiling.MIX
                ]
            )
            / sigma
        )
        mu = raw - (nuisance @ np.linalg.lstsq(nuisance, raw.T, rcond=None)[0]).T
        q, t = np.linalg.qr(((mu[1:] - mu[0]) * np.array([1, -1, 1])[:, None]).T)
        axes = q * np.sign(np.diag(t))
        xyz = mu @ axes
        remainder = mu - xyz @ axes.T
        np.testing.assert_allclose(remainder - remainder[0], 0, atol=1e-13)
        h = np.linalg.norm(remainder[0])
        coords, height, term, tail = self.upper
        np.testing.assert_allclose(xyz, np.array(coords, float), atol=1e-7, rtol=0)
        self.assertLess(abs(float(height) - h), 1e-7)

        def direct(n):
            z, w = roots_hermitenorm(n)
            return 0.0803 + mixture_integral(xyz, h, [(z, w / np.sqrt(2 * np.pi))] * 3)

        estimate = direct(64)
        self.assertAlmostEqual(estimate, direct(48), places=11)
        self.assertAlmostEqual(estimate, 0.154664555, places=8)
        grid = [interpolation_masses(*a) for a in ceiling.BOX]
        secant = mixture_integral(np.asarray(coords, float), float(height), grid)
        self.assertAlmostEqual(secant, 0.07452548710, places=10)
        self.assertTrue(
            0.152467
            < estimate
            < 0.0803 + secant
            < 0.0803 + float(term)
            < 0.0803 + float(term + tail + ceiling.TV)
            < 0.154829
        )

    def test_locked_tables_and_replay_guards(self):
        data = study.tables(
            self.design, self.labels, self.masks, self.null, self.powers, *self.upper
        )
        lock = json.loads((study.HERE / "nonlinear.lock").read_text())
        prior = json.loads((study.HERE / "colour.lock").read_text())
        for name in ("data/masks.csv", "data/masks.json"):
            self.assertEqual(lock["artifacts"][name], prior["artifacts"][name])
        with TemporaryDirectory() as path:
            work = Path(path)
            study.stage(work, data, False)
            study.stage(work, data, True)
            for entry in [*lock["artifacts"].values(), *lock["modules"].values()]:
                raw = (work / entry["path"]).read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"])
                self.assertEqual(len(raw), entry["byte_length"])
            with self.assertRaises(ValueError):
                study.stage(work, data, False)
            for name in (
                "nonlinear.plumb",
                "data/powers.csv",
                "data/budget.csv",
                "data/masks.csv",
            ):
                artifact = work / name
                original = artifact.read_bytes()
                artifact.write_bytes(original + b"\n")
                with self.assertRaises(ValueError):
                    study.stage(work, data, True)
                artifact.write_bytes(original)


if __name__ == "__main__":
    unittest.main()
