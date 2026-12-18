import csv
import os
from pathlib import Path
import unittest

import numpy as np

from differential import frozen, lookback
from profiles import residual
from referee import render
from spectra import bands, Galaxy, window
from starlight import fit_weighted, AGES


HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("CLOCK_OUT", HERE))


def read(file):
    with (OUT / f"{file}.csv").open() as f:
        return list(csv.DictReader(f))


class Chronometry(unittest.TestCase):
    def test_flux_and_partial_coverage(self):
        w = np.arange(3680, 4750, 1.9)
        f = (4000 / w) ** 2 * np.where(w >= 3990, 1.5, 1.0)
        g = Galaxy(
            "test",
            1.75,
            10.5,
            0.1,
            1,
            1,
            "test",
            1.5,
            w,
            f,
            f / 50,
            np.full(len(w), 900),
            np.ones(len(w), bool),
        )
        counts, (d, sd, other) = bands(g)
        self.assertAlmostEqual(d, 1.5)
        self.assertAlmostEqual(other, d)
        self.assertAlmostEqual(sd, 1.5 / 50 * np.sqrt(1 / counts[0] + 1 / counts[2]))
        g.valid[np.argmin(abs(w - 4030))] = False
        self.assertIsNone(bands(g)[1])
        self.assertEqual(
            [window(z) for z in [1.7, 1.9, 2.1, 2.3]], ["low", "out", "high", "out"]
        )

    def test_polynomial_fit(self):
        x = np.linspace(-1, 1, 147)
        f = 1.0 + 0.1 * np.cos(x * 5)
        e = np.exp(x * 0.5)
        templates = np.stack([f, 1.0 + 0.1 * np.sin(x * 4)], axis=1)
        chi = fit_weighted(x, f, e, templates, 3)
        for col, actual in zip(templates.T, chi, strict=True):
            design = np.vander(x, 4) * col[:, None] / e[:, None]
            y = f / e
            pred = design @ np.linalg.lstsq(design, y, rcond=None)[0]
            self.assertAlmostEqual(actual, np.sum((pred - y) ** 2), places=9)
        self.assertLess(chi[0], 1e-8)
        self.assertTrue(np.isinf(fit_weighted(x, -f, e, templates, 3)).all())

    def test_profile(self):
        lo = np.stack([(AGES - 1.2) ** 2, (AGES - 3) ** 2 + 0.5], axis=1)
        hi = np.stack([(AGES - 2) ** 2 + 0.5, (AGES - 0.6) ** 2], axis=1)
        gap = AGES[54] - AGES[39]
        for shared in [False, True]:
            d = residual(lo, hi, gap, shared)[0]
            self.assertAlmostEqual(d, residual(hi, lo, -gap, shared)[0])
            if shared:
                self.assertGreater(d, 0.49)
            else:
                self.assertLess(d, 0.012)

    def test_windows(self):
        self.assertEqual(len(read("windows")), 136)
        b = read("breaks")
        self.assertEqual(
            [x["object"] for x in b if x["status"] == "coverage"],
            ["DJA-755", "DJA-1067"],
        )
        self.assertEqual(len(b), 20)
        for r in b:
            if r["status"] == "used":
                self.assertLess(
                    abs(float(r["mean_Fnu"]) - float(r["catalogue"])), 0.0032
                )
        m = read("matches")
        self.assertEqual(
            [sum(r["group"] == g for r in m) for g in ["mass", "mass_av"]], [40, 6]
        )
        self.assertEqual(len({(r["group"], r["low"], r["high"]) for r in m}), 46)
        self.assertEqual(len(read("ages")), 18 * 3 * 6)

    def test_chronometer(self):
        t = read("older")
        self.assertAlmostEqual(float(t[0]["z_factor"]), 1.947, places=4)
        for r in t:
            for k in ["lcdm_Gyr", "stretch_Gyr"]:
                self.assertLess(float(r["dt_low"]), float(r[k]))
                self.assertGreater(float(r["dt_high"]), float(r[k]))
        for m, p in frozen().items():
            dt = lookback(2.2, m, p) - lookback(1.8, m, p)
            with (HERE.parent / "forecast.csv").open() as file:
                (v,) = [
                    row
                    for row in csv.DictReader(file)
                    if row["nuisance"] == "loss2" and row["model"] == m
                ]
            self.assertAlmostEqual(dt, float(v["dt"]), places=8)

    def test_recovery_and_pairs(self):
        for r in read("injections"):
            if r["input"] == "common":
                self.assertEqual(int(r["draws"]), 512)
                self.assertAlmostEqual(
                    float(r["injected_Gyr"]), AGES[58] - AGES[45], places=7
                )
        for row in read("profiles"):
            keys = ("group", "library", "shape", "shared_metal")
            actual = sum(
                float(r["sync_cost"])
                for r in read("pair_costs")
                if all(r[k] == row[k] for k in keys)
            )
            self.assertAlmostEqual(actual, float(row["sync_cost"]), places=6)
            self.assertLessEqual(float(row["delayed_cost"]), actual + 1e-6)

    def test_assumptions(self):
        points, scope, cases = render(OUT)
        self.assertEqual(points, (HERE / "native" / "points.plumb").read_text())
        self.assertEqual(scope, (HERE / "native" / "sample.plumb").read_text())
        self.assertEqual(len(cases), 18)
        with (HERE / "audits.csv").open() as f:
            observed = {r["case"]: r["status"] for r in csv.DictReader(f)}
        for key, (_, _, chi) in cases.items():
            self.assertEqual(
                observed[key],
                "incomplete"
                if chi is None
                else "consistent"
                if chi < 9
                else "contradicted",
            )


if __name__ == "__main__":
    unittest.main()
