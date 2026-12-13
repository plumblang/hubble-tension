"""Identities and negative controls for the fixed ten-host contrast."""

import os
from pathlib import Path
import unittest

import numpy as np

from research.stellar_population.sn_tip import study


class AlgebraTests(unittest.TestCase):
    def setUp(self):
        self.colour = np.array(
            [1.359, 1.473, 1.491, 1.298, 1.495, 1.402, 1.385, 1.366, 1.468, 1.247]
        )
        self.filter = np.array([1, 0, 0, 0, 0, 0, 1, 0, 0, 1])
        self.plotted_filter = np.array([1, 0, 0, 0, 0, 0, 0, 1, 0, 1])
        self.response = np.array([int(h in study.RESPONDERS) for h in study.HOSTS])
        self.design = np.column_stack(
            (np.ones(10), self.colour, self.filter, self.plotted_filter, self.response)
        )
        self.weights = study.minimum_variance(np.eye(10), self.design)

    def test_distance_and_recalibration_cancel_after_refit(self):
        distances = np.linspace(29.1, 31.7, 10)
        supernova = distances - 19.25
        tip = distances - 5.2 - 0.863 * self.colour + 0.036 * self.filter
        baseline = self.weights @ (supernova - tip)
        for intercept, slope, filter_offset, plot_offset in (
            (0.0, 0.0, 0.0, 0.0),
            (0.17, -0.31, 0.08, 0.04),
            (-0.07, 0.22, -0.05, -0.02),
        ):
            recalibrated = (
                tip
                + intercept
                + slope * self.colour
                + filter_offset * self.filter
                + plot_offset * self.plotted_filter
            )
            np.testing.assert_allclose(
                self.weights @ (supernova - recalibrated), baseline, atol=1e-13, rtol=0
            )
        force_tip = tip - study.TIP_TRUE_MINUS_INFERRED * self.response
        np.testing.assert_allclose(
            self.weights @ (supernova - force_tip) - baseline,
            study.TIP_TRUE_MINUS_INFERRED,
            atol=1e-13,
            rtol=0,
        )

    def test_host_offsets_or_sn_response_can_mimic_force(self):
        # A host-pattern SN response has the same contrast as the force tip
        # response with the opposite apparent-magnitude sign.
        np.testing.assert_allclose(self.weights @ self.response, 1, atol=1e-13, rtol=0)
        nuisance = np.column_stack((self.design, self.response))
        self.assertEqual(np.linalg.matrix_rank(nuisance), 5)


class SourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.environ.get("PP_INPUTS")
        if not path:
            raise unittest.SkipTest(
                "set PP_INPUTS to the pinned pantheon-response directory"
            )
        cls.pp = Path(path)
        (
            cls.obs,
            cls.weights,
            cls.value,
            cls.response,
            cls.floor,
            cls.requirement,
            cls.conditional,
        ) = study.results(cls.pp)

    def test_pinned_crosswalk_and_signal(self):
        self.assertEqual(len(self.obs.curves), 19)
        self.assertEqual(
            tuple(study.HOSTS[i] for i in np.flatnonzero(self.obs.response)),
            ("N2442", "N4038", "N5643", "N7250"),
        )
        np.testing.assert_allclose(
            self.obs.event_mean @ self.obs.attachment, np.eye(10), atol=1e-15, rtol=0
        )
        np.testing.assert_allclose(
            self.weights @ self.obs.design, [0, 0, 0, 0, 1], atol=1e-12, rtol=0
        )
        self.assertAlmostEqual(self.value, 0.029474789843, places=10)
        self.assertAlmostEqual(self.response, -0.0056333710, places=9)
        self.assertAlmostEqual(self.floor, 0.034473835938, places=10)
        self.assertAlmostEqual(self.requirement, 0.001925014013, places=10)

    def test_band_response_and_unmeasured_tip_law(self):
        result = study.transfer_sensitivities(self.weights)
        self.assertAlmostEqual(result["luminosity_chord"], -0.013634907036, places=10)
        self.assertLess(result["monotone_lower"], result["luminosity_chord"])
        self.assertLess(result["luminosity_chord"], self.response)
        self.assertEqual(result["monotone_upper"], 0)
        self.assertAlmostEqual(result["long_band_null"], 0.012161031497, places=10)
        self.assertAlmostEqual(
            study.calibrated_change(-self.response, result["long_band_null"], -0.863),
            0,
            places=14,
        )
        for beta in (-0.863, -0.88, 0.5):
            self.assertAlmostEqual(
                study.calibrated_change(-self.response, -self.response, beta),
                -self.response,
                places=14,
            )
        self.assertAlmostEqual(
            -result["N7250_only_dimming"] * self.weights[study.HOSTS.index("N7250")],
            self.response,
            places=14,
        )

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned field table required")
    def test_field_variants(self):
        result = study.field_masks(
            Path(os.environ["R22_INPUTS"]), self.weights, self.response
        )
        self.assertAlmostEqual(result["toggle_none"], self.response, places=13)
        self.assertAlmostEqual(result["toggle_N4038"], -0.004577708640, places=11)
        self.assertAlmostEqual(result["toggle_M101"], -0.003660409986, places=11)
        self.assertAlmostEqual(result["toggle_N4038_M101"], -0.002604747621, places=11)
        self.assertAlmostEqual(
            result["toggle_N4038_M101"] + result["toggle_none"],
            result["toggle_N4038"] + result["toggle_M101"],
            places=13,
        )

    def test_slope_identity_and_host_choice(self):
        values = study.sensitivities(self.obs, self.weights)
        self.assertAlmostEqual(
            values["separate_filter_slopes_tip_sigma"], 0.064594048154, places=9
        )
        self.assertAlmostEqual(
            values["free_N4038_offset_observed"], -0.014516865784, places=9
        )
        self.assertAlmostEqual(
            (
                values["N5643_2013aa_only_observed"]
                + values["N5643_2017cbv_only_observed"]
            )
            / 2,
            self.value,
            places=13,
        )

    def test_repeated_supernova_is_one_event_per_host(self):
        i = study.HOSTS.index("N5643")
        selected = [
            (j, row["r22_event"])
            for j, row in enumerate(self.obs.curves)
            if row["host"] == "N5643"
        ]
        self.assertEqual(
            [name for _, name in selected], ["2013aa", "2013aa", "2017cbv", "2017cbv"]
        )
        np.testing.assert_allclose(
            self.obs.event_mean[i, [j for j, _ in selected]], [0.25] * 4, atol=0, rtol=0
        )

    def test_conditional_covariance_is_distinct_from_composite(self):
        for label in ("positional", "candidate"):
            result = self.conditional[label]
            self.assertLess(result["fixed_sigma"], result["composite_sigma"])
            self.assertLessEqual(result["optimal_sigma"], result["fixed_sigma"])
        self.assertAlmostEqual(
            self.conditional["positional"]["optimal_sigma"], 0.112514555217, places=9
        )
        self.assertAlmostEqual(
            self.conditional["candidate"]["optimal_sigma"], 0.096128745879, places=9
        )


if __name__ == "__main__":
    unittest.main()
