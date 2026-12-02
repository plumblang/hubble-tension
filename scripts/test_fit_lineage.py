import unittest

from fit_lineage import classify, point_fit


def observation(module, name, tags=(), origins=(), releases=None, objects=None):
    return {
        "name": name, "symbol": f"{module}.{name}",
        "lineage": {"tags": tags, "origins": origins, "releases": releases or {}, "objects": objects or {}},
    }


def conflict(*members, core=()):
    return {
        "disposition": {"outcome": {"outcome": "conflict"}},
        "observed": list(members),
        "measures": {"conflict_core": ",".join(core)} if core else {},
    }


class FitLineageTest(unittest.TestCase):
    pantheon = "std.astronomy.supernovae.pantheon_plus"
    shoes = "std.astronomy.supernovae.shoes_2022"
    mb = observation(
        pantheon, "pantheon_plus_calibrator_mb",
        origins=[
            f"{shoes}.r22_anand_common_events",
            "std.astronomy.ladder.parallax.ngc4258_maser",
            "std.astronomy.ladder.parallax.lmc_deb",
            "std.astronomy.ladder.mw_parallax.riess21_mw_inputs",
        ],
        releases={f"{pantheon}.pantheon_calibrators_77": None},
        objects={f"{pantheon}.pantheon_plus_sn": None},
    )
    sn = observation(
        pantheon, "pantheon_plus_disjoint_sn", tags=["benchmark.des_cid1248677"],
        releases={f"{pantheon}.pantheon_disjoint_1298": None},
        objects={f"{pantheon}.pantheon_plus_sn": None},
    )
    early = observation(
        "std.cosmology.cmb.early_lcdm", "planck_pr4_camspec_compressed",
        tags=[
            "benchmark.planck_pr3_simall_ee_low_ell",
            "benchmark.planck_pr4_camspec_ttteee",
            "benchmark.planck_pr4_lensing",
        ],
    )
    dh = {"name": "cooke_2018_dh", "symbol": "std.cosmology.bbn.primordial.cooke_2018_dh"}
    control = [[early, mb, sn]]

    def test_same_source_local_conflict_compared_to_fit_and_control(self):
        findings = {"std.cosmology.expansion::global_joint": conflict(
            self.dh, self.mb, self.sn, core=[self.mb["name"], self.sn["name"]],
        )}
        for fit, shared in (
            ("jhaveri", []), ("act_neff", []), ("act_me", []),
            ("poulin", ["pantheon", "r22"]), ("desi_cpl", ["pantheon"]), ("popovic", ["dovekie"]),
        ):
            with self.subTest(fit=fit):
                result, = classify(findings, "contradicted", fit, self.control)
                self.assertEqual(result["observations"], [self.mb["symbol"], self.sn["symbol"]])
                self.assertIs(result["unrelated_to_fit_and_control"], False)
                self.assertEqual(result["control_relation"], "control_tension")
                self.assertEqual(result["fit_relation"], "shares_fit_inputs" if shared else "outside_fit")
                self.assertEqual(result["shared_families"], shared)

    def test_calibrators_share_no_events_with_dovekie(self):
        findings = {"std.cosmology.expansion::ladder": conflict(self.mb)}
        result, = classify(findings, "contradicted", "popovic", self.control)
        self.assertEqual(result["fit_relation"], "outside_fit")
        self.assertEqual(result["shared_families"], [])

        full_fit = observation(
            self.shoes, "shoes_2022_mb_marginal",
            origins=[f"{self.shoes}.shoes_2022_joint_fit"],
            tags=["benchmark.sn2001ah_event"],
        )
        findings = {"std.cosmology.expansion::ladder": conflict(full_fit)}
        result, = classify(findings, "contradicted", "popovic", self.control)
        self.assertEqual(result["fit_relation"], "shares_fit_inputs")
        self.assertEqual(result["shared_families"], ["dovekie"])

    def test_direct_cooke_singleton_without_lineage(self):
        findings = {"scope::abundance": conflict(self.dh)}
        result, = classify(findings, "contradicted", "poulin", self.control)
        self.assertIs(result["unrelated_to_fit_and_control"], True)
        self.assertEqual((result["fit_relation"], result["control_relation"]), ("outside_fit", "outside_control"))

    def test_unknown_observation_or_origin_fails_closed(self):
        for obs in (
            observation("new", "joint", origins=[self.dh["symbol"]]),
            {**self.dh, "lineage": {"origins": ["new.unsourced_input"]}},
        ):
            with self.subTest(obs=obs):
                result, = classify({"scope::new": conflict(obs)}, "contradicted", "poulin", self.control)
                self.assertIsNone(result["unrelated_to_fit_and_control"])
                self.assertEqual((result["fit_relation"], result["control_relation"]), ("unknown", "unknown"))

    def test_unrecorded_members_do_not_certify_a_smaller_core(self):
        finding = conflict(self.dh, core=[self.dh["name"], "unrecorded"])
        self.assertEqual(classify({"scope::global_joint": finding}, "contradicted", "act_me", self.control), [])
        del finding["observed"]
        self.assertEqual(classify({"scope::global_joint": finding}, "contradicted", "act_me", self.control), [])

    def test_missing_conflict_core_is_not_attributed_to_all_joint_inputs(self):
        self.assertEqual(classify({"scope::global_joint": conflict(self.mb, self.sn)}, "contradicted", "desi_cpl", self.control), [])
        self.assertEqual(classify({"scope::dh": conflict(self.dh)}, "uncovered", "poulin", self.control), [])

    def test_publication_matches_case(self):
        self.assertEqual(point_fit("late_w0wa", "dovekie_at_claim"), "desi_cpl")
        self.assertEqual(point_fit("late_w0wa", "primary_dovekie_witness"), "popovic")
        self.assertEqual(point_fit("late_w0wa", "dovekie_witness"), "popovic")
        self.assertEqual(point_fit("early_dark_energy", "shoes_parthenope_at_claim"), "poulin")
        self.assertEqual(point_fit("early_dark_energy", "parthenope_at_claim"), "jhaveri")
        self.assertEqual(point_fit("varying_electron_mass", "parthenope_at_claim"), "act_me")
        self.assertIsNone(point_fit("early_dark_energy", "primary_box"))
        self.assertIsNone(point_fit("extra_radiation", "positive_box"))
        self.assertIsNone(point_fit("late_w0wa", "historical_box"))
        self.assertIsNone(point_fit("screened_fifth_force", "primary_witness"))
        self.assertIsNone(point_fit("baseline", "primary_witness"))
        self.assertIsNone(point_fit("late_w0wa", "unregistered_at_claim"))


if __name__ == "__main__":
    unittest.main()
