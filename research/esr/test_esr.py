import csv
import os
from pathlib import Path
import unittest
import numpy as np
from reproduce import HERE, LOG, rate


OUT = Path(os.environ.get("ESR_OUT", HERE))


def read(name):
    with (OUT / name).open() as f:
        return list(csv.DictReader(f))


class Reference(unittest.TestCase):
    def test_scores(self):
        with (OUT / "parity.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 14)
        for r in rows:
            for col in ("nll", "tree", "params", "total"):
                self.assertLess(abs(float(r["delta_" + col])), 0.005, (r, col))

    def test_branches(self):
        x = np.linspace(1, 3.26137, 501)
        with (OUT / "fits.csv").open() as f:
            fits = list(csv.DictReader(f))
        self.assertEqual(
            {(r["data"], r["model"]) for r in fits},
            {(s, m) for s in ("CC", "SN") for m in LOG},
        )
        for r in fits:
            name = r["model"]
            p = [float(r[k]) for k in ("a", "b", "d") if r[k]]
            a, b, d = (p + [1, 1])[:3]
            y = {
                "coast": lambda: a * x**2,
                "lcdm": lambda: a + b * x**3,
                "exponential": lambda: a / b**x,
                "stretch": lambda: a ** (x**b),
                "indexpower": lambda: a * x ** (x**b),
                "selfpower": lambda: a * x**x,
                "powerlaw": lambda: a * x**b,
                "doubleexp": lambda: a ** (b**x),
                "cubic": lambda: x**2 * (a + x),
                "fluid": lambda: a + b * x**d,
            }[name]()
            self.assertTrue(np.all(np.isfinite(y) & (y > 0)))
            np.testing.assert_allclose(rate(name, x, p) ** 2, y, rtol=1e-13)
            self.assertAlmostEqual(np.sqrt(y[0]), float(r["H0"]), places=6)


class Development(unittest.TestCase):
    def test_age_profiles(self):
        from stress import elapsed, FLOOR, panel

        rows = read("screens.csv")
        self.assertEqual(len(rows), 20)
        for r, q in zip(rows, read("refits.csv"), strict=True):
            name = r["model"]
            self.assertEqual((name, r["nuisance"]), (q["model"], q["nuisance"]))
            p = [float(q[k]) for k in ("a", "b", "d") if q[k]]
            self.assertGreaterEqual(elapsed(name, p), FLOOR - 1e-6)
            self.assertAlmostEqual(
                float(q["chi2"]) - float(q["delta_chi2"]), 2 * float(r["nll"]), places=4
            )
            self.assertEqual(float(q["delta_chi2"]) > 0, r["age_status"] == "conflict")
            panel(name, p)

    def test_calibration_flip_and_axes(self):
        c = {(r["axes"], r["model"]): r for r in read("calibration.csv")}
        for axis, flip in [("positional", True), ("alternative", False)]:
            base, e = c[axis, "lcdm"], c[axis, "exponential"]
            self.assertLess(float(e["nll"]), float(base["nll"]))
            self.assertEqual(float(e["nll_loss2"]) > float(base["nll_loss2"]), flip)
            self.assertLess(
                abs(float(base["pairs_mag"])), float(base["pairs_sigma_mag"])
            )

    def test_global_zero(self):
        from stress import FLOOR

        sn, cc, floor = read("intercept.csv")
        self.assertAlmostEqual(float(floor["Gyr"]), FLOOR, places=6)
        self.assertLess(float(floor["H0"]), float(cc["H0"]))
        self.assertGreater(float(floor["CC_chi2"]) - float(cc["CC_chi2"]), 23.0)
        self.assertAlmostEqual(
            float(floor["free_SN_chi2"]), float(sn["fixed_SN_chi2"]), places=5
        )
        cost = float(floor["fixed_SN_chi2"]) - float(sn["fixed_SN_chi2"])
        profile = next(
            r
            for r in read("refits.csv")
            if r["model"] == "selfpower" and r["nuisance"] == "fixed"
        )
        self.assertAlmostEqual(cost, float(profile["delta_chi2"]), places=3)

    def test_receipts_and_negative_controls(self):
        import json

        rows = read("audits.csv")
        self.assertEqual(len(rows), 22)
        for r in rows:
            with (OUT / "pilot" / "receipts" / r["case"] / "receipt.json").open() as f:
                obj = json.load(f)
            self.assertEqual(obj["envelope"]["body_sha256"], r["body_sha256"])
            self.assertEqual(obj["body"]["audit_summary"]["status"], r["status"])
        verdicts = {r["case"]: r["status"] for r in rows}
        self.assertEqual(verdicts["no_extension"], "incomplete")
        self.assertEqual(verdicts["too_fast"], "contradicted")
        self.assertEqual(verdicts["sn_stretch"], "consistent")
        self.assertEqual(verdicts["sn_lcdm"], "contradicted")


class Forecast(unittest.TestCase):
    def test_clock_window(self):
        forecasts = {(r["nuisance"], r["model"]): r for r in read("forecast.csv")}
        self.assertEqual(len(forecasts), 12)
        for r in forecasts.values():
            for k in ["dt", "H2"]:
                self.assertLess(float(r[k + "_lo"]), float(r[k]))
                self.assertLess(float(r[k]), float(r[k + "_hi"]))
        for key in ("fixed", "loss2"):
            ref = forecasts[key, "lcdm"]
            stretch = forecasts[key, "stretch"]
            self.assertGreater(float(stretch["dt_lo"]) - float(ref["dt_hi"]), 0.09)
            self.assertGreater(float(ref["H2_lo"]) - float(stretch["H2_hi"]), 26.0)
            self.assertGreater(
                float(forecasts[key, "fluid"]["dt_hi"]), float(stretch["dt"])
            )
