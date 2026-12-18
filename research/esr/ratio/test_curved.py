"""Test the FLRW implications independently of the Planck ruler and luminosity scale."""

import unittest
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.stats import norm

from acceleration import MAG, TAIL, primitive
from curved import SCALE, TRIALS, bound, contrasts, distance, observations
from test_study import CACHE, OUT, STD, item, table


class NoFlatness(unittest.TestCase):
    def test_nonaccelerating_curves(self):
        # dI/dtau = 0.08 + 0.92 exp(-beta tau) is nonincreasing.
        # Include the sharp equality case and curves approaching the first antipode.
        T = np.log1p(0.934)
        t = np.array([0.102, 0.23, 0.36, 0.42, 0.53, T])
        for K, a in TRIALS:
            tau = primitive(t, -a)
            earliest, threshold = bound(0.934, a, K)
            self.assertLess(earliest, tau[2])
            for beta in [0, 0.1, 1, 8, 100]:
                I = 0.08 * tau + 0.92 * primitive(tau, beta)
                G = 0.08 + 0.92 * np.exp(-beta * tau)
                f = I[2] / tau[2]
                for k in [
                    -9.8 / I[-1] ** 2,
                    -0.02,
                    0.0,
                    0.2 * K / f**2,
                    K / f**2,
                    2 * K / f**2,
                ]:
                    r = np.sqrt(abs(k))
                    M = I if k == 0 else (np.sin if k < 0 else np.sinh)(r * I) / r
                    if k * f**2 <= K * (1 + 1e-12):
                        y = np.log(M / distance(t, a, K))
                        self.assertTrue(np.all(y[:2] >= y[2] - 1e-12))
                        self.assertTrue(np.all(y[3:] <= y[2] + 1e-12))
                    else:
                        ap = M[-1] * np.exp((1 - a) * T) / G[-1]
                        self.assertGreaterEqual(ap, threshold - 1e-12)
                    if beta == 0 and abs(k - K) < 1e-12:
                        self.assertAlmostEqual(M[-1] * np.exp((1 - a) * T), threshold)

    def test_contrasts(self):
        grouped = defaultdict(list)
        for r in table("curved_members"):
            grouped[r["tag"]].append(r)
        for r in table("curved_candles"):
            rows = grouped[r["tag"]]
            self.assertEqual(len(rows), int(r["n"]))
            t, hel, mu = [
                np.array([float(x[k]) for x in rows]) for k in ("z", "hel", "mu")
            ]
            t = np.log1p(t)
            w = np.array([int(x["ticks"]) for x in rows])
            tags = np.array([x["group"] for x in rows])
            for k in set(tags):
                self.assertEqual(w[tags == k].sum(), 0)
            self.assertTrue(np.all((t - float(r["pivot"])) * w > 0))
            y = mu - MAG * np.log((1 + hel) * distance(t, float(r["a"]), float(r["K"])))
            self.assertAlmostEqual(w @ y / SCALE, float(r["contrast"]), places=9)
        count = (
            160
            + len(table("curved_candles"))
            + 2 * len(table("curved_ap"))
            + len(table("curved_radial"))
        )
        self.assertEqual(count, 192)
        self.assertLess(count * norm.sf(4.2), TAIL)
        self.assertEqual(len(table("curved_checks")), 152)

    def test_sensitivity(self):
        def sig(key, **kw):
            return float(item("curved_candles", tag=key, K="0.6", **kw)["Z"])

        self.assertGreater(sig("guard", a="0"), 4.2)
        self.assertLess(sig("guard", a="0.01"), 4.2)
        self.assertLess(sig("earlier_gls", a="0"), 4.2)
        self.assertGreater(sig("dove_gls", a="0.01"), 4.2)
        dr2 = item("curved_ap", tag="dr2", K="0.6", a="0")
        self.assertAlmostEqual(float(dr2["F"]), 1.223005193)
        self.assertGreater(float(dr2["Z_worst"]), 4.2)
        other = item("curved_ap", tag="eq", K="0.6", a="0")
        self.assertLess(float(other["Z_worst"]), 4.2)
        self.assertGreater(float(other["Z"]), 4.2)
        self.assertGreater(float(item("curved_radial", tag="dr2")["q_lower"]), 0.13)

    @unittest.skipUnless(CACHE, "needs released covariance")
    def test_projected_noise(self):
        args = SimpleNamespace(cache=Path(CACHE), std=STD, out=OUT, offline=True)
        for key, d, groups, X, ticks, pivot in contrasts(args):
            w = ticks / SCALE
            r = item("curved_candles", tag=key, K="0.6", a="0")
            self.assertAlmostEqual(
                np.linalg.norm(w @ np.linalg.cholesky(d.cov)),
                float(r["sigma"]),
                places=9,
            )
            if X:
                self.assertLess(max(abs(w @ x) for x in X), 1.0e-11)
        for tag, z, g, _ in observations(args):
            for K, a in TRIALS:
                line = item("curved_ap", tag=tag, K=str(K), a=f"{a:g}")
                m = bound(z, a, K)[1]
                var = m**2 * g.cov[0, 0] + g.cov[1, 1] - 2 * m * g.cov[0, 1]
                self.assertAlmostEqual(float(line["sigma"]), np.sqrt(var), places=9)
                self.assertLess(float(line["Z_worst"]), float(line["Z"]))
