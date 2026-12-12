"""Exercise the published experiment declarations and the native referee on real receipts."""
import hashlib
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from triage import ROOT, audit_cases, query, read_json


class FitLineageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.binary = os.environ.get("PLUMB_BIN", "plumb")
        cls.study = query(cls.binary, "lineage", "study.plumb")
        index = read_json(ROOT / "triage_report.json")
        cls.rows = {(name, row["case"]): row
                    for name, rows in {"baseline": index["baseline"], **index["analyses"]}.items()
                    for row in rows}
        cls.control = cls.rows["baseline", "primary_box"]["receipt"]
        cls.digest = index["study_sha256"]
        cls.points = {(folder.name, case.name): case.published_fit
                      for folder in [ROOT / "baseline", *sorted((ROOT / "analyses").iterdir())]
                      if folder.is_dir() for case in audit_cases(folder, cls.binary)}

    def replay(self, idea, name, *options, study="study.plumb"):
        row = self.rows[idea, name]
        return query(self.binary, "lineage", study, "--receipt", row["receipt"],
                     "--control", self.control, *options)

    def test_study_and_all_registered_receipts_have_the_declared_inputs(self):
        self.assertEqual(self.study["study_sha256"], self.digest)
        self.assertEqual(self.digest, hashlib.sha256((ROOT / "study.plumb").read_bytes()).hexdigest())
        self.assertEqual(self.points.keys(), self.rows.keys())
        self.assertEqual(len(self.rows), 264)
        self.assertEqual(sum(fit is not None for fit in self.points.values()), 92)
        for key, row in self.rows.items():
            body = read_json(ROOT / row["receipt"])["body"]
            exp = body["audit_summary"]["experiment"]
            self.assertEqual(exp["name"], key[1])
            self.assertEqual(exp["theory"], row["theory"])
            self.assertEqual(exp.get("published_fit"), self.points[key])
            self.assertEqual(row["fit_id"], self.points[key])

    def test_registered_audits_cannot_be_relabelled(self):
        for idea, name in (("early_dark_energy", "primary_witness"), ("baseline", "primary_box")):
            with self.assertRaisesRegex(ValueError, "must match"):
                self.replay(idea, name, "--fit", "poulin")

    def test_same_source_local_conflict_compared_to_fit_and_control(self):
        for idea, shared in (("extra_radiation", []), ("sign_switching_vacuum", ["pantheon"])):
            result, = self.replay(idea, "primary_witness")["conflict_lineage"]
            self.assertEqual(result["control_relation"], "control_tension")
            self.assertEqual(result["fit_relation"], "shares_fit_inputs" if shared else "outside_fit")
            self.assertIs(result["unrelated_to_fit_and_control"], False)
            self.assertEqual(result["shared_families"], shared)

    def test_calibrators_and_shared_events_have_distinct_dataset_identities(self):
        groups = self.study["identities"]
        self.assertNotIn("dovekie", groups["std.astronomy.supernovae.pantheon_plus.pantheon_calibrators_77"])
        self.assertIn("dovekie", groups["benchmark.sn2001ah_event"])
        self.assertIn("r22", groups["benchmark.sn2001ah_event"])
        self.assertEqual(groups["std.cosmology.bbn.primordial.cooke_2018_dh"], ["cooke"])

    def test_incomplete_inventory_cannot_certify_disjointness(self):
        with TemporaryDirectory() as tmp:
            partial = Path(tmp) / "partial.plumb"
            text = (ROOT / "study.plumb").read_text()
            partial.write_text("\n".join(line for line in text.splitlines()
                                          if not line.lstrip().startswith("reviewed ")) + "\n")
            result = self.replay("cold_nede", "parthenope_at_claim", study=partial)
            self.assertTrue(result["conflict_lineage"])
            for core in result["conflict_lineage"]:
                self.assertIsNone(core["unrelated_to_fit_and_control"])
                self.assertEqual(core["fit_relation"], "unknown")

    def test_conflict_requires_an_identified_core(self):
        self.assertEqual(self.replay("extra_radiation", "primary_box")["conflict_lineage"], [])

    def test_repeated_conflicts_match_each_pinned_observation_subset(self):
        for case in ("primary_witness", "dovekie_at_claim", "h0dn_at_claim"):
            actual = self.replay("sn_host_mass_step", case)["conflict_lineage"]
            self.assertEqual(actual, self.rows["sn_host_mass_step", case]["conflict_lineage"])
            outside = [c["observations"] for c in actual if c["unrelated_to_fit_and_control"]]
            self.assertEqual(len(outside), 1)
            self.assertTrue(outside[0][0].endswith(".desi_dr2_bao"))

    def test_reviewed_observations_covered_in_current_receipts(self):
        seen = set()
        for section in ("baseline", "analyses", "research"):
            for path in (ROOT / section).rglob("receipt.json"):
                for finding in read_json(path)["body"]["findings"].values():
                    seen.update(obs["symbol"] for obs in finding.get("observed", []))
        self.assertEqual(set(self.study["reviewed"]) - seen, set())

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
        self.assertEqual({key: set(fit["datasets"]) for key, fit in self.study["fits"].items()}, expected)

    def test_publication_matches_case(self):
        def point_fit(idea, name):
            return self.points.get((idea, name))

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
