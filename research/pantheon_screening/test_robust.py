"""Independent linear programs, Gaussian laws and controls for the nine designs."""

import csv
from fractions import Fraction as F
import io
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.optimize import linprog
from scipy.special import ndtr, ndtri

import robust as r


def bits(mask):
    return np.array([int(i) for i in mask])


class Designs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (r.HERE / "design_inputs.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        cls.a, cls.b, k = (
            np.array([float(i[f]) for i in rows]) for f in ("a", "b", "colour")
        )
        cls.s = cls.a + cls.b
        q = np.array([i["LW"] == "F444W" for i in rows], dtype=float)
        x = np.column_stack([np.ones(10), q, k, k * q])
        cls.design = {label: x[:, :n] for n, label in enumerate(r.SLOPES, 2)}
        cls.signals = r.signals()
        cls.proofs = {
            (s, m): r.verify(s, m, cls.signals) for s in r.SLOPES for m in r.NOISE
        }

    def test_distance_and_lower_bound(self):
        for (s, m), p in self.proofs.items():
            x = self.design[s]
            sd = np.hypot(self.a, self.b) if m == "diagonal" else self.s
            self.assertEqual(len(p.rules), 45)
            for mask, rule in p.rules.items():
                u = bits(mask)
                raw = np.array(rule.h, float)
                c = raw * 1000 / np.sqrt(float(rule.variance))
                np.testing.assert_allclose(x.T @ c, 0, atol=2e-13)
                if m == "arbitrary":
                    # Minimize max_i |u_i-X_i beta|/sigma_i directly.
                    a = np.column_stack([np.vstack([x, -x]), -np.tile(sd, 2)])
                    lp = linprog(
                        [0] * x.shape[1] + [1], a, np.r_[u, -u], bounds=(None, None)
                    )
                    self.assertTrue(lp.success)
                    distance = lp.fun
                    self.assertAlmostEqual(abs(c) @ sd, 1)
                else:
                    weights = np.linalg.lstsq(x / sd[:, None], u / sd, rcond=None)[0]
                    distance = np.linalg.norm((u - x @ weights) / sd)
                    self.assertAlmostEqual(np.linalg.norm(c * sd), 1)
                self.assertAlmostEqual(c @ u, distance, places=9)
                lo = float(self.signals[mask][0])
                t = np.sqrt(p.count) * lo * distance - float(p.cuts[rule.h])
                self.assertGreater(ndtr(t), 0.900078)
                self.assertAlmostEqual(
                    float(rule.distance2), (distance * lo) ** 2, places=9
                )
            worst = min(p.rules, key=lambda k: p.rules[k].distance2)
            self.assertEqual(worst, p.hardest)
            self.assertGreaterEqual(p.count, 2)
            self.assertLess(float(p.size), 0.005)
            self.assertLess(float(p.ceiling), 0.9)

    def test_fixed_slope_recentres_the_null(self):
        beta = F("-0.863")
        x = self.design["common"]
        z = [F("0.12") - beta * F(str(k)) - int(q) * F("0.04") for _, q, k in x]
        corrected = r.fixed_slope_input(z, beta)
        for model in r.NOISE:
            proof = self.proofs["fixed", model]
            for h in proof.cuts:
                self.assertEqual(r.dot(h, corrected), 0)
        with self.assertRaises(ValueError):
            r.fixed_slope_input(z[:-1], beta)

        p = self.proofs["fixed", "diagonal"]
        h = p.rules["0000000001"].h
        wrong = r.fixed_slope_input(z, -beta)
        sd = np.linalg.norm(np.array(h, float) * np.hypot(self.a, self.b))
        mean = -np.sqrt(p.count) * float(r.dot(h, wrong)) / sd
        self.assertAlmostEqual(ndtr(mean - float(p.cuts[h])), 0.6337, places=4)

    def test_error_covariances_in_twenty_dimensions(self):
        # Construct the individual errors before differencing, including
        # a positive definite part that prevents singular witnesses.
        diff = np.hstack([np.eye(10), -np.eye(10)])
        sd = np.r_[self.a, self.b]
        for (s, m), p in self.proofs.items():
            x = self.design[s].copy()
            x[:, 2:] *= 1000
            y = bits(p.hardest) - x @ np.array(p.coefficients, float)
            reg = np.diag(sd**2)
            if m == "diagonal":
                cov = reg
            else:
                if m == "arbitrary":
                    v = y / np.max(abs(y) / self.s)
                    common = np.outer(v, v) + np.diag(self.s**2 - v**2)
                else:
                    common = np.diag(self.s**2)
                load = np.vstack([np.diag(self.a / self.s), -np.diag(self.b / self.s)])
                cov = 0.999 * load @ common @ load.T + 0.001 * reg
            np.testing.assert_allclose(np.diag(cov), sd**2, atol=2e-17, rtol=0)
            self.assertGreater(np.linalg.eigvalsh(cov).min(), 0)
            v = diff @ cov @ diff.T
            d2 = float(self.signals[p.hardest][1]) ** 2 * y @ np.linalg.solve(v, y)
            self.assertLessEqual(d2, float(p.distance2 / p.share) + 1e-10)
            ceiling = ndtr(np.sqrt((p.count - 1) * d2) - ndtri(0.995))
            self.assertLess(ceiling, float(p.ceiling))

    def test_common_covariance_controls(self):
        p = self.proofs["common", "arbitrary"]
        order = sorted(p.cuts, key=p.cuts.get)
        cuts = np.array([float(p.cuts[c]) for c in order])
        self.assertEqual(len(order), 16)
        self.assertGreater(ndtr(-cuts).sum(), 0.00508)
        # For each of 10001 covariances optimize the pair separately
        # for every score. This upper-bounds even an adversarial choice.
        w = np.array(order, float) * self.s
        w /= abs(w).sum(axis=1, keepdims=True)
        a, b = w[:, 1], w[:, 3]
        grid = np.linspace(-1, 1, 10001)[:, None]
        sd = (
            1
            - abs(a)
            - abs(b)
            + np.sqrt(np.maximum(0, a * a + b * b + 2 * a * b * grid))
        )
        self.assertGreater(sd.min(), 0)
        self.assertLess(ndtr(-cuts / sd).sum(axis=1).max(), float(p.size))

    def test_two_slopes_still_allow_a_test(self):
        p = self.proofs["separate", "arbitrary"]
        self.assertEqual(len(p.cuts), 11)
        h = p.rules["0000000001"].h
        self.assertLess(h[0] + h[9], 0)
        self.assertGreater(h[9], 0)
        self.assertNotEqual(h, p.rules["1000000001"].h)
        self.assertEqual(p.count, 254)

    def test_locked_tables(self):
        data = r.tables()
        self.assertEqual(data["summary"], (r.HERE / "robust.csv").read_text())
        rows = list(csv.DictReader(io.StringIO(data["directions"])))
        self.assertEqual(len({t["id"] for t in rows}), 405)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "design"
            r.stage(root, data)
            r.stage(root, data, True)
            f = root / "data/limits.csv"
            f.write_text(f.read_text().replace(",254,", ",253,"))
            with self.assertRaisesRegex(ValueError, "changed design"):
                r.stage(root, data, True)

    def test_negative_controls(self):
        with self.assertRaisesRegex(ValueError, "singular"):
            r.solve([[1, 2], [2, 4]], [1, 1])
        with self.assertRaisesRegex(ValueError, "invalid"):
            r.direction(41, [[1, 1]], [1, 0], F(1), [1, 0], 1)
        with self.assertRaisesRegex(ValueError, "cutoff"):
            r.direction(1, [[1, 1]], [1, 0], F(".0001"), [1, -1], 1)
        with self.assertRaisesRegex(ValueError, "calibration"):
            r.basis("wrong", [], [])
        with self.assertRaisesRegex(ValueError, "signal"):
            r.direction(41, [[1, 1]], [1, 0], F(1), [-1, 1], 1)


if __name__ == "__main__":
    unittest.main()
