"""Numerical reconstruction with an independent host join and whitening route."""

import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from astropy.io import fits
import numpy as np
from scipy.linalg import cholesky, solve_triangular

from catalogue import HERE, SCREEN, STEPS, load, profile_table, profiles
from metric import Metric, brightening
from residuals import (
    DEFAULT_SOURCE,
    enclosed,
    record,
    residuals,
    stage,
    verify_workspace,
)


def whiten(y, cov):
    lower = cholesky(cov, lower=True)
    u, z = solve_triangular(lower, np.stack([np.ones(len(y)), y], axis=1), lower=True).T
    mean = u @ z / (u @ u)
    return (
        mean,
        1 / (u @ u),
        np.linalg.norm(z - mean * u) ** 2,
        np.linalg.norm(z + 19.408 * u) ** 2,
    )


def raw(directory):
    with (directory / "Pantheon+SH0ES.dat").open() as stream:
        rows = list(csv.DictReader(stream, delimiter=" ", skipinitialspace=True))
    indices = [i for i, r in enumerate(rows) if int(r["IS_CALIBRATOR"])]
    with (SCREEN / "hosts.csv").open() as stream:
        ref = list(csv.DictReader(stream))
    labels, y = [], []
    for i in indices:
        mu = D(rows[i]["CEPH_DIST"])
        matches = {r["host"] for r in ref if abs(D(r["mu_no_sn"]) - mu) <= D(".002")}
        (h,) = matches
        labels.append({"N0105": "N105A", "N0976": "N976A"}.get(h, h))
        y.append(float(D(rows[i]["m_b_corr"]) - mu))
    flat = np.loadtxt(directory / "Pantheon+SH0ES_STAT+SYS.cov", skiprows=1)
    return indices, labels, np.array(y), flat.reshape(len(rows), len(rows))


def masks(names):
    all_hosts = set(names)
    return {
        "unshifted": set(),
        "uniform": all_hosts,
        "sharp": all_hosts - {"N1365", "N3972", "N4424", "N4639", "N7329"},
        "weak": {"N0691", "N1015", "N1309", "N1448", "N2608", "N3147", "N7541"},
        "first": {
            "N0691",
            "N1015",
            "N2608",
            "N3583",
            "N5468",
            "N5643",
            "N7541",
            "N7678",
        },
        "wide": {
            "N0691",
            "N1015",
            "N2608",
            "N3583",
            "N5468",
            "N7541",
            "N7678",
            "N976A",
            "U9391",
        },
    }


class Algebra(unittest.TestCase):
    def test_exact_intercept_and_fixed_penalty(self):
        m = Metric([[4, 1], [1, 2]])
        r = m.response([1, 2], [1, 0])
        self.assertEqual((r.mean, r.variance, r.weight), (F(7, 4), F(7, 4), F(1, 4)))
        a = F(1, 2)
        q = r.scores((a, a))
        self.assertEqual(q.profile, (F(9, 16),) * 2)
        self.assertEqual(q.fixed[0], F(9, 16) + (F(13, 8) + F("19.408")) ** 2 / F(7, 4))
        self.assertEqual(m.response([1, 2], [1, 1]).change((0, F(".5"))), (0, 0))

    def test_reject_bad_covariances_and_inward_bounds(self):
        for bad in ([[1, 1], [1, 1]], [[1, 2], [2, 1]], [[1, 1], [0, 2]], []):
            with self.assertRaises(ValueError):
                Metric(bad)
        with self.assertRaises(ValueError):
            enclosed({"lo": "1", "hi": "1"}, (F(1), F(1) + F("1e-50")))
        with self.assertRaises(ValueError):
            brightening("0.151")

    def test_log_brackets(self):
        with localcontext() as ctx:
            ctx.prec = 100
            for x in (*STEPS.values(), "0.15"):
                value = F(D("11.25") * (1 + D(x)).ln() / D(10).ln())
                lo, hi = brightening(x)
                self.assertLessEqual(lo, value)
                self.assertGreaterEqual(hi, value)

    def test_wrong_target_or_audit_case(self):
        with tempfile.TemporaryDirectory() as tmp, patch("residuals.execute"):
            work = Path(tmp)
            out = work / "runs/example"
            out.mkdir(parents=True)
            item = {
                "envelope": {"target": "models.plumb"},
                "body": {"audit_summary": {"experiment": {"name": "nominal_primary"}}},
            }
            (out / "receipt.json").write_text(json.dumps(item))
            with self.assertRaisesRegex(ValueError, "target"):
                record("", work, True, "example", "examples.plumb", "weak_primary")
            with self.assertRaisesRegex(ValueError, "experiment"):
                record("", work, True, "example", "models.plumb", "matched_primary")


class Calibrators(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        inputs = Path(os.environ["PP_INPUTS"])
        source = Path(os.environ.get("PLUMB_SOURCE", DEFAULT_SOURCE))
        cls.data = load(inputs, source)
        cls.results = profiles(cls.data)
        cls.indices, cls.labels, cls.y, release = raw(inputs)
        block = release[np.ix_(cls.indices, cls.indices)]
        cls.cov = (block + block.T) * 0.5

    def test_rows_and_response_sets(self):
        self.assertEqual((len(self.indices), len(set(self.labels))), (77, 37))
        self.assertEqual(self.data.indices, self.indices)
        self.assertEqual(self.data.names, self.labels)
        self.assertEqual(self.data.active, masks(self.labels))
        self.assertEqual(
            [i for i, h in zip(self.indices, self.labels) if h == "N7250"], [17, 18]
        )
        self.assertEqual(
            [i for i, h in zip(self.indices, self.labels) if h == "N5643"], [6, 7, 8, 9]
        )
        np.testing.assert_array_equal(self.data.cov, self.cov)
        np.testing.assert_array_equal(np.array(self.data.y, float), self.y)

    def test_each_curve_and_joint_scores(self):
        table = io.StringIO()
        profile_table(self.data, self.results, table)
        self.assertEqual(table.getvalue(), (HERE / "profiles.csv").read_text())
        rows = list(csv.DictReader(io.StringIO(residuals(self.data, self.results))))
        self.assertEqual(len(rows), 77 * 6)
        for tag, active in masks(self.labels).items():
            with self.subTest(case=tag):
                mask = np.array([h in active for h in self.labels])
                a = (
                    2.5
                    * (1.3 + 2 * 3.85)
                    / 2
                    * np.log1p(float(STEPS[tag]))
                    / np.log(10.0)
                )
                z = self.y - a * mask
                mean, var, profile, fixed = whiten(z, self.cov)
                r = self.results[tag]
                q = r.scores(brightening(STEPS[tag]))
                self.assertAlmostEqual(float(r.variance), var, places=14)
                self.assertAlmostEqual(float(q.mean[0]), mean, places=12)
                self.assertAlmostEqual(float(q.profile[0]), profile, places=9)
                self.assertAlmostEqual(float(q.fixed[0]), fixed, places=9)
                output = [row for row in rows if row["case"] == tag]
                self.assertEqual([int(row["index"]) for row in output], self.indices)
                for key, target in [
                    ("profile_residual_mag", z - mean),
                    ("fixed_residual_mag", z + 19.408),
                ]:
                    np.testing.assert_allclose(
                        [float(r[key]) for r in output], target, atol=6e-13, rtol=0
                    )
        self.assertEqual(self.results["uniform"].null, self.results["unshifted"].null)
        self.assertEqual(self.results["uniform"].curvature, 0)
        self.assertEqual(self.results["uniform"].weight, 1)

    def test_replay_checks_fresh_values_and_lock(self):
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "study"
            stage(work, self.data)
            np.testing.assert_array_equal(
                fits.getdata(work / "data/positional.fits"), self.cov
            )
            lock = work / "plumb.lock"
            lock.write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError, "plumb.lock"):
                verify_workspace("", work, self.data, True)
            lock.write_bytes((HERE / "reviewed.lock").read_bytes())
            with (work / "data/values.csv").open("a") as f:
                f.write("\n")
            with self.assertRaisesRegex(ValueError, "values.csv"):
                verify_workspace("", work, self.data, True)


if __name__ == "__main__":
    unittest.main()
