import unittest

from fit_lineage import classify, point_fit


def observation(module, name, tags=(), origins=()):
    return {
        "name": name, "symbol": f"{module}.{name}",
        "lineage": {"tags": tags, "origins": origins, "releases": {}, "objects": {}},
    }


def conflict(*members, core=()):
    return {
        "disposition": {"outcome": {"outcome": "conflict"}},
        "observed": list(members),
        "measures": {"conflict_core": ",".join(core)} if core else {},
    }


class FitLineageTest(unittest.TestCase):
    mb = observation("std.astronomy.sne_ia", "mb_projection", origins=["std.astronomy.sne_ia.shoes_2022_joint_fit"])
    sn = observation("std.astronomy.pantheon_plus", "pantheon_disjoint_sn", tags=["benchmark.des_cid1248677"])
    dh = observation("std.cosmology.bbn", "cooke_2018_dh")
    control = [[mb, sn]]

    def test_joint_core_compared_to_both_fit_and_control(self):
        findings = {"scope::global_joint": conflict(self.dh, self.mb, self.sn, core=[self.mb["name"], self.sn["name"]])}
        result, = classify(findings, "contradicted", "act_me", self.control)
        self.assertIs(result["unrelated_to_fit_and_control"], False)
        self.assertEqual(result["control_relation"], "control_tension")
        self.assertEqual(result["fit_relation"], "outside_fit")
        result, = classify(findings, "contradicted", "popovic", self.control)
        self.assertEqual(result["shared_families"], ["dovekie"])

    def test_external_singleton_and_unidentified_observation(self):
        findings = {"scope::abundance": conflict(self.dh)}
        result, = classify(findings, "contradicted", "poulin", self.control)
        self.assertIs(result["unrelated_to_fit_and_control"], True)
        self.assertEqual((result["fit_relation"], result["control_relation"]), ("outside_fit", "outside_control"))
        obs = observation("new", "joint", origins=[self.dh["symbol"]])
        result, = classify({"scope::new": conflict(obs)}, "contradicted", "poulin", self.control)
        self.assertIsNone(result["unrelated_to_fit_and_control"])
        self.assertEqual((result["fit_relation"], result["control_relation"]), ("unknown", "unknown"))

    def test_missing_conflict_core_is_not_attributed_to_all_joint_inputs(self):
        self.assertEqual(classify({"scope::global_joint": conflict(self.mb, self.sn)}, "contradicted", "desi_cpl", self.control), [])
        self.assertEqual(classify({"scope::dh": conflict(self.dh)}, "uncovered", "poulin", self.control), [])

    def test_publication_matches_case(self):
        self.assertEqual(point_fit("late_w0wa", "dovekie_at_claim"), "desi_cpl")
        self.assertEqual(point_fit("late_w0wa", "dovekie_witness"), "popovic")
        self.assertEqual(point_fit("early_dark_energy", "shoes_parthenope_at_claim"), "poulin")
        self.assertIsNone(point_fit("early_dark_energy", "primary_box"))


if __name__ == "__main__":
    unittest.main()
