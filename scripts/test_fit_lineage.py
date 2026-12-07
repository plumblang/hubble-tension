import json
import unittest
from pathlib import Path

from fit_lineage import FITS, REVIEWED, classify, dataset_families, point_fit, qualified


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
        self.assertEqual(classify({"scope::dh": conflict(self.dh)}, "incomplete", "poulin", self.control), [])

    def test_published_fit_inventories(self):
        expected = {
            "jhaveri": {"planck", "act", "spt", "desi"},
            "poulin": {"planck", "act", "desi", "pantheon", "r22"},
            "act_neff": {"planck", "act", "desi"},
            "act_me": {"planck", "act", "desi"},
            "desi_cpl": {"planck", "act", "desi", "pantheon"},
            "popovic": {"planck", "act", "spt", "desi", "dovekie"},
            "cold_nede": {"planck", "pantheon_2017", "6df_bao", "sdss_mgs_bao", "boss_dr12_bao_rsd",
                          "aver", "shoes_r19"},
            "sign_switching_vacuum": {"planck", "act", "spt", "desi", "pantheon"},
            "cepheid_crowding": {"r22", "riess24_jwst_ceph"},
            "sn_host_mass_step": {"h0dn", "pantheon", "r22", "f25_trgb"},
            "jedamzik_pmf_shoes_medians": {"planck", "desi", "pantheon", "r22"},
            "worldcup_ide_a": {"planck", "act", "spt", "desi", "pantheon"},
            "worldcup_ide_ab": {"planck", "act", "spt", "desi", "pantheon", "r22"},
            "camarena_p3": {
                "planck", "pantheon_2017", "shoes_r19", "6df_bao",
                "sdss_mgs_bao", "boss_dr12_bao_rsd", "moresco", "firas", "spt_ksz",
            },
            "act_sidr": {"planck", "act", "desi"},
            "world_cup_emg_a": {"planck", "act", "spt", "desi", "pantheon"},
            "aloni_wzdr_d_plus": {
                "planck", "boss_dr12_bao_rsd", "6df_bao", "sdss_mgs_bao", "pantheon_2017", "r22",
            },
            "lane_timescape": {"pantheon"},
        }
        self.assertEqual({key: families for key, (_, families) in FITS.items()}, expected)

    def test_ranked_conflicts_distinguish_shared_inputs_and_comparators(self):
        helium = observation("std.cosmology.bbn.primordial", "aver_2021_yp",
                             tags=["benchmark.hebcd_sbs0940_544_2"])
        sn = observation(self.pantheon, "pantheon_plus_disjoint_sn", tags=["benchmark.sn2006ob_event"])
        h0dn = observation("std.astronomy.ladder.h0dn", "h0dn_v00_h0_mb",
                           tags=["benchmark.h0dn_hubble_flow_masers"])
        for fit, obs, expected in (
            ("cold_nede", helium, ["aver"]),
            ("cold_nede", self.dh, []),
            ("cold_nede", sn, ["pantheon_2017"]),
            ("cold_nede", self.mb, ["shoes_r19"]),
            ("sign_switching_vacuum", sn, ["pantheon"]),
            ("sn_host_mass_step", h0dn, ["h0dn", "pantheon", "r22"]),
            ("sn_host_mass_step", self.early, []),
            (None, self.mb, []),
        ):
            with self.subTest(fit=fit, observation=obs["name"]):
                result, = classify({"scope::one": conflict(obs)}, "contradicted", fit, self.control)
                self.assertEqual(result["shared_families"], expected)
                relation = "shares_fit_inputs" if expected else "outside_fit"
                self.assertEqual(result["fit_relation"], relation if fit else "no_published_point")

    def test_reviewed_observations_covered_in_current_receipts(self):
        root = Path(__file__).resolve().parents[1]
        seen = set()
        for section in ("baseline", "analyses", "research"):
            for path in (root / section).rglob("receipt.json"):
                findings = json.loads(path.read_text())["body"]["findings"]
                for finding in findings.values():
                    for obs in finding.get("observed", ()):
                        if obs["symbol"] in REVIEWED:
                            self.assertTrue(dataset_families(obs), (path, obs))
                            self.assertTrue(qualified(obs), (path, obs))
                            seen.add(obs["symbol"])
        self.assertEqual(seen, REVIEWED)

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
        self.assertEqual(point_fit("cold_nede", "primary_witness"), "cold_nede")
        self.assertEqual(point_fit("cold_nede", "bbn_at_claim"), "cold_nede")
        self.assertEqual(point_fit("cold_nede", "parthenope_at_claim"), "cold_nede")
        self.assertEqual(point_fit("sign_switching_vacuum", "dovekie_at_claim"), "sign_switching_vacuum")
        self.assertEqual(point_fit("sn_host_mass_step", "h0dn_at_claim"), "sn_host_mass_step")
        self.assertIsNone(point_fit("cepheid_crowding", "primary_witness"))
        self.assertIsNone(point_fit("cepheid_crowding", "fixed_pantheon_template"))
        self.assertEqual(point_fit("pmf_baryon_clumping", "primary_witness"), "jedamzik_pmf_shoes_medians")
        self.assertEqual(point_fit("pmf_baryon_clumping", "parthenope_at_claim"), "jedamzik_pmf_shoes_medians")
        self.assertIsNone(point_fit("interacting_vacuum_h_rho_vac", "primary_witness"))
        self.assertIsNone(point_fit("interacting_vacuum_h_rho_vac", "zero_coupling"))
        self.assertEqual(point_fit("interacting_vacuum_h_rho_vac", "fluid_uncalibrated"), "worldcup_ide_a")
        self.assertEqual(point_fit("interacting_vacuum_h_rho_vac", "fluid_calibrated"), "worldcup_ide_ab")
        self.assertEqual(point_fit("compensated_lambda_ltb", "primary_witness"), "camarena_p3")
        self.assertEqual(point_fit("self_interacting_dark_radiation", "bbn_at_claim"), "act_sidr")
        self.assertEqual(point_fit("quartic_early_modified_gravity", "bbn_at_claim"), "world_cup_emg_a")
        self.assertEqual(point_fit("wess_zumino_dark_radiation", "bbn_at_claim"), "aloni_wzdr_d_plus")
        self.assertEqual(point_fit("timescape", "dovekie_at_claim"), "lane_timescape")
        self.assertIsNone(point_fit("ide_h_rho_dm", "primary_witness"))
        self.assertIsNone(point_fit("late_g_transition", "primary_witness"))
        self.assertIsNone(point_fit("local_void_kbc", "primary_witness"))
        self.assertIsNone(point_fit("pmf_phenomenological_clumping", "primary_witness"))


if __name__ == "__main__":
    unittest.main()
