"""Independent numerical and refusal checks for the full stellar experiment."""

from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

from astropy.io import fits
import numpy as np
from scipy import linalg
from scipy.stats import norm

import abundance_errors as a
import full_information as f


class CertificateTests(unittest.TestCase):
    def test_receipt_limits_and_refusal(self):
        def fit(n, lo, hi):
            return {
                "measures": {
                    "dof": str(n - 4),
                    "spd.m": "0.000001",
                    "chi2_min": {"lo": lo, "hi": hi},
                }
            }

        results = {
            key: {} for key in ("support", "amplitude", "no_active", "empty_group")
        }
        results["small_projection"] = fit(1027, "693.7105717", "693.7105718")
        results["full_projection"] = fit(2662, "2311.3271801", "2311.3271803")
        old = {
            key: (corr, low, high, slope) for key, corr, low, high, slope in a.CHECKS
        }
        info, ceilings = f.power(results, old)
        self.assertGreater(info[2662], 3 * info[1027])
        self.assertEqual(ceilings[2662, "q00", F("0.003")], F("0.005740"))
        results["full_projection"]["measures"]["chi2_min"]["hi"] = "2311.328"
        with self.assertRaisesRegex(ValueError, "GLS information"):
            f.power(results, old)
        results["full_projection"]["measures"]["chi2_min"]["hi"] = "2311.3271803"
        results["small_projection"]["measures"]["dof"] = "1022"
        with self.assertRaisesRegex(ValueError, "uncertified GLS"):
            f.power(results, old)


@unittest.skipUnless(
    all(os.getenv(k) for k in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")),
    "pinned input paths required",
)
class FullDesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r22 = Path(os.environ["R22_INPUTS"])
        cls.samples, cls.old, cls.on = f.design(
            cls.r22, Path(os.environ["PP_INPUTS"]), Path(os.environ["PLUMB_SOURCE"])
        )

    def test_independent_whitened_qr_and_pair(self):
        covariance = np.asarray(
            fits.getdata(self.r22 / "allc_shoes_ceph_topantheonwt6.0_112221.fits"),
            dtype=float,
        )
        expected = {1027: 693.7105717926933, 2662: 2311.327180218759}
        info = {}
        for n, sample in self.samples.items():
            metric = covariance[np.ix_(sample.indices, sample.indices)]
            x = sample.matrix.T
            u = sample.signal
            whitened = linalg.solve_triangular(
                np.linalg.cholesky(metric), np.column_stack((x, u)), lower=True
            )
            q, _ = np.linalg.qr(whitened[:, :4])
            residual = whitened[:, 4] - q @ (q.T @ whitened[:, 4])
            info[n] = float(residual @ residual)
            self.assertAlmostEqual(info[n], expected[n], places=7)

            old = sum(self.old["q00"][1:3]) / 2
            amplitude = float(F("0.0146") * a.c.LOW / old)
            bias = 0.003
            coefficient = linalg.lstsq(whitened[:, :4], whitened[:, 4])[0]
            force_slope = -(amplitude - 4 * bias) * coefficient
            force_slope[0] -= 2 * bias
            e_force = np.where(u == 1, -bias, bias)
            e_rival = -e_force
            mean_force = amplitude * u + e_force + x @ force_slope
            mean_rival = e_rival
            difference = mean_force - mean_rival
            self.assertAlmostEqual(
                float(
                    np.linalg.norm(
                        linalg.solve_triangular(
                            np.linalg.cholesky(metric), difference, lower=True
                        )
                    )
                    ** 2
                ),
                (amplitude - 4 * bias) ** 2 * info[n],
                places=10,
            )
            self.assertLess(
                norm.cdf((amplitude - 4 * bias) * np.sqrt(info[n]) - norm.ppf(0.995)),
                float(
                    next(
                        ceiling
                        for size, key, b, _, ceiling in f.CASES
                        if size == n and key == "q00" and b == F("0.003")
                    )
                ),
            )
        self.assertGreater(info[2662] / info[1027], 3.33)

    def test_strict_stage_refuses_changed_signal(self):
        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp)
            f.stage(work, self.samples, False)
            f.stage(work, self.samples, True)
            path = work / "data/full_signal.fits"
            body = path.read_bytes()
            path.write_bytes(body[:-1] + b"X")
            with self.assertRaisesRegex(ValueError, "unreviewed full information data"):
                f.stage(work, self.samples, True)


if __name__ == "__main__":
    unittest.main()
