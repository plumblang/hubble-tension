"""Independent checks of the full screened-star information bound."""

from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

from astropy.io import fits
import numpy as np
from scipy import linalg
from scipy.stats import norm

from anchors import ANCHORS, load, select
from balance import CONTROL
from information import ALPHA_NUM, GRID, STEP_NUM, design, power, stage


class CertificateRefusalTest(unittest.TestCase):
    def test_bad_information_or_dof_fails(self):
        unit = {
            "dof": 1023,
            "spd.m": "0.01",
            "chi2_min": {"lo": "693.7105717", "hi": "693.7105718"},
        }
        pair = {
            "dof": 1023,
            "spd.m": "0.01",
            "chi2_min": {"lo": "0.000633910", "hi": "0.000633912"},
        }
        records = {
            key: {}
            for key in (
                "support",
                "step_support",
                "direction",
                "no_targets",
                "empty_group",
            )
        }
        records["unit_projection"] = {"measures": unit}
        records["pair_projection"] = {"measures": pair}
        power(records)
        unit["chi2_min"]["hi"] = "693.711"
        with self.assertRaisesRegex(ValueError, "GLS information"):
            power(records)
        unit["chi2_min"]["hi"] = "693.7105718"
        pair["dof"] = 1022
        with self.assertRaisesRegex(ValueError, "uncertified GLS"):
            power(records)


@unittest.skipUnless(os.environ.get("R22_INPUTS"), "pinned R22 files required")
class FullDesignTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = Path(os.environ["R22_INPUTS"])
        cls.data = design(cls.root)

    def test_independent_whitened_qr(self):
        sample, host, _, _, _, step, _, _, target, pair = self.data
        all_cov = fits.getdata(
            self.root / "allc_shoes_ceph_topantheonwt6.0_112221.fits"
        )
        covariance = np.asarray(all_cov[np.ix_(sample.indices, sample.indices)], float)
        x = np.column_stack(
            (
                np.ones(len(host)),
                sample.features[:, 0],
                sample.features[:, 1],
                sample.metal,
            )
        )
        whitened = linalg.solve_triangular(
            np.linalg.cholesky(covariance),
            np.column_stack((x, target, step, pair)),
            lower=True,
        )
        q, _ = np.linalg.qr(whitened[:, :4])
        residual = whitened[:, 4:] - q @ (q.T @ whitened[:, 4:])
        information = residual[:, 0] @ residual[:, 0]
        pair_norm = residual[:, 2] @ residual[:, 2]
        self.assertAlmostEqual(information, 693.7105717927, places=8)
        self.assertAlmostEqual(pair_norm, 0.00063391101077, places=11)
        self.assertGreater(residual[:, 0] @ residual[:, 1], 0)
        self.assertLess(
            pair_norm,
            (
                (F("0.0146") * F("4.11") / F("4.61591115") - F("0.012")) ** 2
                * F(str(information))
            ),
        )
        self.assertLess(norm.cdf(np.sqrt(pair_norm) - norm.ppf(0.995)), 0.005377)

    def test_pair_is_an_admissible_signed_nuisance_choice(self):
        _, host, _, _, _, step, _, _, target, pair = self.data
        b = 0.003
        h = STEP_NUM / GRID
        h0 = np.where(target == 1, b, -b) + h * step
        h1 = np.where(target == 1, -b, b) - h * step
        self.assertTrue(np.all(h0[host <= 9] - h * step[host <= 9] == b))
        self.assertTrue(np.all(h1[host <= 9] + h * step[host <= 9] == -b))
        self.assertGreater(h, 0)
        self.assertLess(h, 0.00715)
        a = 0.0146 * 4.11 / 4.61591115
        difference = a * target.astype(float) + h1 - h0
        np.testing.assert_allclose(difference - 2 * b, pair, atol=8e-10, rtol=0)
        self.assertGreater(ALPHA_NUM / GRID, a - 4 * b)
        self.assertLess(
            ALPHA_NUM / GRID - (0.0146 * 4.11 / 4.61591116 - 4 * b), 7.05e-10
        )

    def test_strict_stage_refuses_changed_rows_or_vector(self):
        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp)
            stage(work, self.data, False)
            stage(work, self.data, True)
            path = work / "data/catalogue.csv"
            original = path.read_bytes()
            path.write_bytes(original.replace(b"r22_", b"r21_", 1))
            with self.assertRaisesRegex(ValueError, "unreviewed information data"):
                stage(work, self.data, True)
            path.write_bytes(original)
            vector = work / "data/pair.fits"
            vector.write_bytes(vector.read_bytes()[:-1] + b"X")
            with self.assertRaisesRegex(ValueError, "unreviewed information data"):
                stage(work, self.data, True)

    def test_exact_published_sample_selection(self):
        sample = select(load(self.root), CONTROL + ANCHORS)
        self.assertEqual(len(sample.indices), 1027)
        self.assertEqual(sum(sample.sign > 0), 476)
        self.assertEqual(sum(sample.sign < 0), 551)
        self.assertTrue(all(sample.note[sample.host == "LMC"] == "HST"))


if __name__ == "__main__":
    unittest.main()
