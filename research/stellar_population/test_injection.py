"""Independent checks of the fixed field injection and both score changes."""

import csv
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from astropy.io import fits
import numpy as np
from scipy.linalg import cho_factor, cho_solve

from injection import (
    central_potential,
    diagnostics,
    pantheon_inputs,
    score,
    write_hosts,
)
from population import R22_HASH, checked, population, positional, r22_operator


class ScoreTest(unittest.TestCase):
    def test_quadratic_change_in_projected_space(self):
        y = np.array([3.0, -1.0, 0.5])
        s = np.array([0.2, 1.0, -2.0])
        for amplitude in (0.0, 0.7, -1.0):
            self.assertAlmostEqual(
                score(y, s, amplitude),
                float((y + amplitude * s) @ (y + amplitude * s) - y @ y),
            )


@unittest.skipUnless(
    os.getenv("R22_INPUTS") and os.getenv("PP_INPUTS"), "pinned inputs required"
)
class ReleasedInputsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r22 = Path(os.environ["R22_INPUTS"])
        cls.pp = Path(os.environ["PP_INPUTS"])
        cls.summary, cls.rows = diagnostics(cls.r22, cls.pp)

    def test_all_central_fields_and_screened_m31(self):
        hosts = sorted(row["host"] for row in self.rows)
        centres, threshold, active = central_potential(self.r22, hosts)
        self.assertEqual(threshold, (centres["N4680"] + centres["M31"]) / 2)
        self.assertEqual(len(active), 28)
        self.assertEqual(self.summary["responding_cepheids"], 1555)
        self.assertEqual(self.summary["M31_cepheids_screened"], 55)
        self.assertEqual(self.summary["M31_below_crossing_grid"], 1)
        self.assertAlmostEqual(
            self.summary["M31_min_proxy_mass_msun"], 4.62189, places=5
        )
        self.assertTrue(
            all(centres[h] >= threshold for h in ("M31", "MW", "LMC", "N4258"))
        )
        self.assertAlmostEqual(self.summary["C_PP_mag"], 0.048, places=12)
        self.assertGreater(self.summary["L_11_mag"], 0.04736512)

    def test_r22_direct_fit_and_cepheid_operator(self):
        names, _, second, _ = population(self.r22)
        active = {row["host"] for row in self.rows if row["active"]}
        g = self.summary["g_mag"]
        signal = np.zeros(3215)
        signal[:2150] = g * second * np.isin(names, sorted(active))
        joint, cepheid, _, _ = r22_operator(self.r22)
        np.testing.assert_allclose(
            cepheid(signal)[:37],
            [row["fitted_shift_mag"] for row in self.rows],
            atol=2e-10,
            rtol=0,
        )
        self.assertAlmostEqual(-joint(signal)[42], self.summary["C_R22_mag"], places=10)
        x = fits.getdata(
            checked(
                self.r22 / "alll_shoes_ceph_topantheonwt6.0_112221.fits",
                R22_HASH["alll_shoes_ceph_topantheonwt6.0_112221.fits"],
            )
        )[:46, :3215].T.astype(float)
        y = fits.getdata(
            checked(
                self.r22 / "ally_shoes_ceph_topantheonwt6.0_112221.fits",
                R22_HASH["ally_shoes_ceph_topantheonwt6.0_112221.fits"],
            )
        )[:3215].astype(float)
        v = fits.getdata(
            checked(
                self.r22 / "allc_shoes_ceph_topantheonwt6.0_112221.fits",
                R22_HASH["allc_shoes_ceph_topantheonwt6.0_112221.fits"],
            )
        )[:3215, :3215].astype(float)
        factor = cho_factor(v, check_finite=False)

        def direct_chi2(vector):
            residual = vector - x @ joint(vector)
            return float(residual @ cho_solve(factor, residual, check_finite=False))

        delta = direct_chi2(y + signal) - direct_chi2(y)
        self.assertAlmostEqual(delta, self.summary["R22_delta_vs_zero"], delta=2e-8)
        scalar = np.zeros(3215)
        scalar[:2150] = self.summary["R22_matched_scalar_step_mag"] * np.isin(
            names, sorted(active)
        )
        self.assertAlmostEqual(
            delta - (direct_chi2(y + scalar) - direct_chi2(y)),
            self.summary["R22_delta_vs_matched_scalar"],
            delta=2e-8,
        )

    def test_pantheon_direct_intercept_projection(self):
        y, v, names, _, _, _, _ = pantheon_inputs(self.pp)
        shifts = {row["host"]: row["fitted_shift_mag"] for row in self.rows}
        response = np.array([shifts[h] for h in names])
        active = {row["host"] for row in self.rows if row["active"]}
        scalar = self.summary["PP_matched_scalar_step_mag"] * np.isin(
            names, sorted(active)
        )
        factor = cho_factor(v, check_finite=False)
        inv_one = cho_solve(factor, np.ones(77), check_finite=False)
        weights = inv_one / inv_one.sum()

        def direct_chi2(vector):
            residual = vector - weights @ vector
            return float(residual @ cho_solve(factor, residual, check_finite=False))

        self.assertAlmostEqual(weights @ response, 0.048, places=10)
        delta = direct_chi2(y - response) - direct_chi2(y)
        self.assertAlmostEqual(delta, self.summary["PP_delta_vs_zero"], delta=2e-9)
        self.assertAlmostEqual(
            delta - (direct_chi2(y - scalar) - direct_chi2(y)),
            self.summary["PP_delta_vs_matched_scalar"],
            delta=2e-9,
        )

    def test_host_csv_replays(self):
        with TemporaryDirectory() as work:
            file = Path(work) / "hosts.csv"
            write_hosts(file, self.rows)
            self.assertEqual(
                file.read_bytes(),
                (Path(__file__).parent / "injection_hosts.csv").read_bytes(),
            )
        with (Path(__file__).parent / "injection_hosts.csv").open(newline="") as stream:
            data = list(csv.DictReader(stream))
        self.assertEqual(len(data), 37)
        self.assertEqual(sum(int(row["active"]) for row in data), 28)
        published_order = positional(self.pp)
        for row in data:
            self.assertAlmostEqual(
                float(row["pp_weight"]), published_order[row["host"]], delta=6e-13
            )


if __name__ == "__main__":
    unittest.main()
