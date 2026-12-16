"""Check the independently parsed data, operators and failure modes."""

import csv
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import direct
from release import HERE, GAIN, permutation, pinned, read


def records(relative):
    with (HERE / relative).open(newline="") as stream:
        return list(csv.DictReader(stream))


class Refusal(unittest.TestCase):
    def test_changed_source(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "table2.tex"
            path.write_text("unkeyed measurements")
            with self.assertRaisesRegex(ValueError, "source mismatch"):
                pinned(Path(root), path.name)


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "needs historical inputs"
)
class Response(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = read(Path(os.environ["R22_INPUTS"]), Path(os.environ["PP_INPUTS"]))
        cls.f = direct.fit(cls.d)
        cls.c = direct.calibrate(cls.d)
        cls.z = direct.analyze(cls.d, cls.f, cls.c)

    def test_null_fit_and_all_703_covariances(self):
        d, f = self.d, self.f
        host_rows = records("../crosswalk_hosts.csv")
        self.assertEqual([r["host"] for r in host_rows], list(d.hosts))
        mu = f.gls @ d.value
        self.assertEqual(
            [r["r22_non_sn_mu_mag"] for r in host_rows], [f"{m:.9f}" for m in mu]
        )
        cov = f.gls @ f.noise @ f.gls.T
        expected = {
            (d.hosts[i], d.hosts[j]): f"{cov[i, j]:.10f}"
            for i, j in zip(*np.triu_indices(37), strict=True)
        }
        observed = records("../crosswalk_cov.csv")
        self.assertEqual(len(observed), 703)
        self.assertEqual(
            expected,
            {(r["host_a"], r["host_b"]): r["r22_distance_cov_mag2"] for r in observed},
        )
        self.assertEqual(
            [d.hosts[i] for i in np.flatnonzero(abs(mu - d.table6[:, 0]) > 0.0005)],
            ["N5643"],
        )
        self.assertLess(np.max(abs(np.sqrt(cov.diagonal()) - d.table6[:, 1])), 0.0005)
        self.assertTrue(np.all(d.distances + d.half_step < mu))
        self.assertAlmostEqual(
            max(d.distances - mu - d.half_step) - min(d.distances - mu + d.half_step),
            0.000509749322,
            places=11,
        )

    def test_attachment_and_weights(self):
        d, c = self.d, self.c
        weights = np.linalg.solve(
            d.matrices["STAT+SYS"][np.ix_(d.indices, d.indices)], np.ones(77)
        )
        self.assertEqual(sum(weights < 0), 5)
        self.assertGreater(min(c.weights), 0)
        rows = records("../crosswalk_curves.csv")
        self.assertEqual([int(r["table_index"]) for r in rows], d.indices.tolist())
        self.assertEqual([r["r22_event"] for r in rows], list(d.events))
        self.assertEqual(
            [r["host"] for r in rows],
            [d.hosts[i] for i in np.argmax(d.incidence, axis=1)],
        )
        self.assertEqual(
            [float(r["ceph_dist_mag"]) for r in rows],
            (d.incidence @ d.distances).tolist(),
        )
        result = records("../transfer/responses.csv")
        self.assertEqual([r["host"] for r in result], list(d.hosts))
        for key, value in (
            ("weight", c.weights),
            ("fixed_gls_mag", self.f.gls @ d.pattern * GAIN),
            ("lower_mag", self.z["shifts"][0]),
            ("upper_mag", self.z["shifts"][1]),
        ):
            self.assertEqual([r[key] for r in result], [f"{m:.10f}" for m in value])

    def test_same_covariance_pairs(self):
        w = self.c.weights
        for key, expected in (
            ("endpoints", [0.044863316956, 0.051137031901]),
            ("shifts", [0.045020159829, 0.050980189027]),
            ("restricted", [0.046581259824, 0.049419089032]),
            ("positive", [0.046806756297, 0.049193592560]),
        ):
            np.testing.assert_allclose(self.z[key] @ w, expected, rtol=0, atol=1e-12)
        self.assertGreater(self.z["positive"].min(), 0.0)
        self.assertAlmostEqual(w @ self.z["positive_floor"], 0.046743944816, places=11)
        self.assertAlmostEqual(self.z["critical_sd"], 0.028375369236, places=11)
        self.assertLess(self.z["minimum_sd"], self.z["critical_sd"])
        self.assertGreater(self.z["pair_sd"], self.z["critical_sd"])
        np.testing.assert_allclose(
            self.c.score(self.z["shifts"] @ w),
            [9.0196465432, 7.8697218861],
            rtol=0,
            atol=1e-9,
        )
        for key in ("positive", "restricted"):
            self.assertTrue((self.c.score(self.z[key] @ w) < 9).all())

    def test_forward_assignment_keeps_both_maps_intact(self):
        alt = direct.calibrate(self.d, permutation())
        shifts = direct.pair(self.d, self.f, alt, 0.95 * self.z["axis"])
        np.testing.assert_array_equal(shifts, self.z["shifts"])
        np.testing.assert_allclose(
            shifts @ alt.weights,
            [0.043143732567, 0.049324303626],
            rtol=0,
            atol=1e-12,
        )
        self.assertTrue((alt.score(shifts @ alt.weights) < 9).all())
        self.assertAlmostEqual(alt.mean - self.c.mean, -0.0047820205, places=10)

    def test_reject_mismatched_map_before_scoring(self):
        d, f, c = self.d, self.f, self.c
        delta = np.outer(self.z["axis"], f.residual)
        left, right = f.matched - 0.95 * delta, f.matched + 0.95 * delta
        for mismatch, name in (
            (right + np.eye(*right.shape) * 0.00001, "design"),
            (right + f.gls - f.matched, "centre"),
            (right - 0.001 * delta, "shared covariance"),
        ):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, name):
                direct.certify_pair(d, f, c, left, mismatch)
        with self.assertRaisesRegex(ValueError, "noise budget"):
            direct.pair(d, f, c, 1.001 * self.z["axis"])
        with self.assertRaisesRegex(ValueError, "below minimum"):
            direct.cap_axis(f, np.diag(f.covariance) - 1e-6)


if __name__ == "__main__":
    unittest.main()
