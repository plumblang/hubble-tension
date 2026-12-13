"""Replay the three stellar hypotheses and check the arithmetic without Plumb kernels."""

import json
import math
import os
import shutil
import unittest
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from triage import ROOT, query, read_json, run_audit


PROJECT = Path("research/stellar_calibration")
STUDY = ROOT / "analyses/screened_fifth_force"
PRIMARY = "std.cosmology.expansion"
PAIRED = "std.cosmology.same_host"
JOINT = PRIMARY + "::global_joint"
HOSTS = PAIRED + "::paired_hosts"
LADDER = "pantheon_plus_calibrator_mb"
BUDGETS = {
    LADDER: 9, "pantheon_plus_disjoint_sn": 40, "desi_dr2_bao": 25,
    "planck_pr4_camspec_compressed": 9, "cooke_2018_dh": 9, "aver_2021_yp": 9,
    "moresco_2020_cc15": 25, "valcin_2026_gc_age": 9,
}
PINS = {
    "cchp_r24_paired.axes.json": "98f5d098a8d1df1e5eced1dcc2e3e9bca3c9a17f984aceb037194cc012ca4d8e",
    "cchp_r24_paired.table.json": "902b537baf2999a5e0a4006aa714c5068f0900d0f9fe8335d215c55e9a32ba11",
    "pantheon_calibrator_mean.json": "4080c9fbcdd2ec927fc3d936ff706f72a40ae5a2ba74bd86716eaa30a20093be",
    "pantheon_calibrator_cov.csv": "696d9043d18ad454ba3f0a7bf5ba35b0d29705856754d8c2d1d9da22eaf5c974",
}


def response(x):
    # Desmond Eq. 6 gives a distance ratio. Normalize the tip luminosity
    # to the screened anchor before converting the ratio to a modulus.
    distance_ratio = (1 + x) ** ((1.3 + 2 * 3.85) / 4)
    tip_ratio = (1 - 0.04663 * (1 + x)**8.389) / (1 - 0.04663)
    return 5 * math.log10(distance_ratio), 2.5 * math.log10(tip_ratio)


def reduction(rows, rho=0):
    # Work in exact mag and mag^2 through the reduction. Each indicator
    # zero point is drawn once for the sample. The geometric term cancels.
    pairs = []
    for row in rows:
        a = Fraction(row["sigma_ceph_h0dn_host"])
        b = Fraction(row["sigma_trgb_host"])
        d = Fraction(row["mu_ceph_r24_printed"]) - Fraction("0.001") - Fraction(row["mu_trgb_f115w"])
        pairs.append((d, 1 / (a*a + b*b - 2*rho*a*b)))
    precision = sum(w for _, w in pairs)
    mean = sum(d*w for d, w in pairs) / precision
    variance = 1 / precision + 2 * Fraction("0.025")**2
    scatter = sum(w*(d - mean)**2 for d, w in pairs)
    return float(mean), float(variance), float(scatter)


def score(summary, prediction):
    mean, variance, scatter = summary
    return scatter + (mean - prediction)**2 / variance


def interval(measures, key):
    return tuple(Fraction(measures[key][side]) for side in ("lo", "hi"))


class StellarCalibrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        binary = shutil.which(os.environ.get("PLUMB_BIN", "plumb"))
        if binary is None and "PLUMB_BIN" not in os.environ:
            raise unittest.SkipTest("set PLUMB_BIN to the Plumb executable")
        if binary is None:
            raise ValueError("PLUMB_BIN does not name an executable")
        cls.binary = str(Path(binary).resolve())
        cls.point = read_json(STUDY / "witness.json")
        cls.reference = read_json(STUDY / "receipts/primary_witness/receipt.json")
        cls.lock = sha256((ROOT / PROJECT / "plumb.lock").read_bytes()).hexdigest()
        cls.cache = Path(query(cls.binary, "data", "path")["data_dir"])
        cls.std = Path(os.environ.get("PLUMB_STD_DATA_DIR", ROOT.with_name("plumb") / "std"))

    def data(self, name):
        source = self.std / "data" / name
        if os.environ.get("PLUMB_DATA_NO_LOCAL") == "1" or not source.is_file():
            source = self.cache / PINS[name]
        self.assertEqual(sha256(source.read_bytes()).hexdigest(), PINS[name], name)
        return source

    def rows(self):
        axes = read_json(self.data("cchp_r24_paired.axes.json"))["items"]
        table = read_json(self.data("cchp_r24_paired.table.json"))
        self.assertEqual(table["axis_manifest_sha256"], PINS["cchp_r24_paired.axes.json"])
        ids = [row["label"] for row in table["rows"]]
        self.assertEqual(len(ids), 10)
        self.assertEqual(len(set(ids)), 10)
        self.assertEqual(ids.count("N5643"), 1)
        self.assertEqual(axes, [
            {"id": host, "coordinate": f"h={i}", "unit": "mag", "role": "local_ladder.ceph_minus_trgb"}
            for i, host in enumerate(ids, 1)
        ])
        return [row["values"] for row in table["rows"]]

    def execute(self, command, module, *args):
        target = PROJECT / f"{module}.plumb"
        with TemporaryDirectory() as tmp:
            receipt, _ = run_audit([self.binary, command, str(target), "--locked", *args],
                                   Path(tmp) / "result", target)
        envelope = receipt["envelope"]
        self.assertEqual(envelope["execution"]["state"], "completed")
        self.assertEqual(envelope["workspace_lock_sha256"], self.lock)
        self.assertEqual(envelope["std_lock_sha256"], self.reference["envelope"]["std_lock_sha256"])
        return receipt["body"]

    def check(self, module):
        body = self.execute("check", module)
        self.assertEqual(body["expectations"], dict.fromkeys(body["findings"], True))
        return body["findings"]

    def audit(self, case, theory):
        body = self.execute("audit", "models", "--case", case)
        self.assertEqual(body["audit_summary"]["tested_domain"]["theory"], theory)
        return body

    def fixed(self, theory, scope, point):
        with TemporaryDirectory() as tmp:
            fixed = Path(tmp) / "point.json"
            fixed.write_text(json.dumps(point))
            return self.execute("audit", "models", "--theory", theory,
                                "--scope", scope, "--fix", str(fixed))

    def assert_response(self, finding, theory):
        grants = finding["assumptions"]["assumptions"]
        expected = {"regime.cand.uniform_transfer"}
        if theory == "calibration_only":
            expected.add("regime.cand.host_flux_error")
        else:
            self.assertEqual(theory, "screened")
            expected.update({"ontology.cand.screening", "regime.cand.fixed_stellar_response"})
        self.assertEqual({s for s in grants if ".cand." in s}, expected)

    def calibrator_score(self, magnitude, x):
        center = read_json(self.data("pantheon_calibrator_mean.json"))["rows"][0]["values"]["value"]
        variance = float(self.data("pantheon_calibrator_cov.csv").read_text())
        correction, _ = response(x)
        return (magnitude + correction - float(center))**2 / variance

    def assert_primary(self, body, point):
        summary = body["audit_summary"]
        self.assertEqual(summary["tested_domain"]["fixed"], point)
        self.assertEqual(summary["tested_domain"]["kind"], "fixed_point")
        self.assertEqual(summary["status"], "accommodation")
        self.assertEqual(summary["empirical"], "agreement")
        self.assertEqual(summary["coverage"], "complete")
        self.assertEqual(summary["study_admission"]["status"], "within_limits")
        baseline = summary["predictive_surplus"]["baselines"]["flat_lcdm_background"]
        self.assertEqual(baseline["readers"], {"x": [LADDER]})
        joint = body["findings"][JOINT]
        self.assert_response(joint, summary["tested_domain"]["theory"])
        original = self.reference["body"]["findings"][JOINT]
        self.assertEqual(joint["comparison_inputs"], original["comparison_inputs"])
        self.assertEqual(joint["observed"], original["observed"])
        m = joint["measures"]
        self.assertEqual(m["witness.systematic_fraction.std.cosmology.age::valcin_stellar_scale"], "0")
        self.assertEqual(m["joint.blocks"], original["measures"]["joint.blocks"])
        self.assertNotIn("joint.excluded", m)
        for key, value in point.items():
            coordinate, *units = value.split()
            self.assertEqual(Fraction(m[f"witness.{key}"]), Fraction(coordinate))
            self.assertEqual(m[f"witness.{key}.unit"], units[0] if units else "Dimensionless")
        same_background = point == {**self.point, "x": point["x"]}
        for observation, budget in BUDGETS.items():
            key = observation + ".chi2.hi"
            self.assertLessEqual(Fraction(m[key]), budget, observation)
            if point == self.point or (same_background and observation != LADDER):
                self.assertEqual(m[key], original["measures"][key])
        if point == self.point:
            self.assertEqual(m["chi2"], original["measures"]["chi2"])
        expected = self.calibrator_score(float(point["M_B"].split()[0]), float(point["x"]))
        self.assertAlmostEqual(float(Fraction(m[LADDER + ".chi2.hi"])), expected, delta=1e-10)
        return m

    def test_primary(self):
        gr = self.audit("gr_primary", "flat_lcdm_same_host")
        self.assertEqual(gr["audit_summary"]["status"], "contradicted")
        reference = read_json(ROOT / "baseline/receipts/primary_box/receipt.json")
        self.assertEqual(gr["findings"][JOINT]["measures"],
                         reference["body"]["findings"][JOINT]["measures"])
        calibration = self.assert_primary(self.audit("calibration_primary", "calibration_only"), self.point)
        screened = self.assert_primary(self.audit("screened_primary", "screened"), self.point)
        self.assertEqual(calibration, screened)

    def test_transferred_and_searched_paired_hosts(self):
        gr = self.audit("gr_paired", "flat_lcdm_same_host")["findings"][HOSTS]
        summary = reduction(self.rows())
        mean, variance, scatter = summary
        self.assertAlmostEqual(mean, -0.03154581486, delta=1e-10)
        self.assertAlmostEqual(math.sqrt(variance), 0.04710898549, delta=1e-10)
        self.assertAlmostEqual(scatter, 4.61129912123, delta=1e-10)
        witness = float(self.point["x"])
        c, t = response(witness)
        self.assertAlmostEqual(c, 2.5 * math.log10((1 + witness)**4.5), delta=1e-14)
        self.assertLess(abs(t), math.sqrt(2) * 0.025)
        self.assertLess(math.sqrt(2) * 0.025, math.sqrt(variance))
        previous = read_json(STUDY / "receipts/same_host/receipt.json")["body"]["findings"][HOSTS]
        search = self.audit("screened_search", "screened")["findings"][HOSTS]
        self.assertEqual(search["measures"]["witness.x"], "7/320")
        self.assertEqual(search["measures"]["chi2.hi"], previous["measures"]["chi2.hi"])
        cs, ts = response(7 / 320)
        cases = {"gr": (gr, 0), "searched": (search, ts - cs)}
        for name, theory, prediction in (("calibration", "calibration_only", -c),
                                          ("screened", "screened", t - c)):
            fixed = self.audit(name + "_paired", theory)
            domain = fixed["audit_summary"]["tested_domain"]
            self.assertEqual(domain["fixed"], {"x": self.point["x"]})
            self.assertEqual(domain["profiled"], {})
            self.assertEqual(set(domain["unprobed"]), set(self.point) - {"x"})
            self.assert_response(fixed["findings"][HOSTS], theory)
            cases[name] = fixed["findings"][HOSTS], prediction
            zero = self.fixed(theory, PAIRED, {"x": "0"})
            cases[name + "_zero"] = zero["findings"][HOSTS], 0
        for name, (finding, prediction) in cases.items():
            with self.subTest(case=name):
                self.assertEqual(finding["comparison_inputs"], previous["comparison_inputs"])
                self.assertEqual(finding["disposition"]["outcome"]["outcome"], "compared")
                self.assertAlmostEqual(float(Fraction(finding["measures"]["chi2.hi"])),
                                       score(summary, prediction), delta=1e-10)
        if __name__ == "__main__":
            print(f"\nPaired mean {mean:+.9f} mag, SE {math.sqrt(variance):.9f} mag")
            print("Fixed prediction         C (mag)    d (mag)    paired chi2 / 18")
            for name in ("gr", "calibration", "screened"):
                finding, d = cases[name]
                chi2 = float(Fraction(finding["measures"]["chi2.hi"]))
                print(f"{name:23s} {0 if name == 'gr' else c:+.6f}  {d:+.6f}   {chi2:.6f}")
            print(f"Separate screened search at x = 7/320, d = {ts-cs:+.6f} mag, "
                  f"paired chi2 = {score(summary, ts-cs):.6f}")

    def test_refusals(self):
        f = self.check("controls")
        self.assertEqual(f["reused_hosts"]["measures"]["overlap.class"], "Duplicate")
        self.assertEqual(f["shared_ladder_photometry"]["measures"]["overlap.class"], "SharedLineage")
        self.assertEqual(f["shared_ladder_photometry"]["measures"]["overlap.first"],
                         "std.astronomy.ladder.same_host.r22_ceph_host_overlap")
        self.assertEqual(f["missing_transfer"]["disposition"]["blocked_by"],
                         "calibration.pantheon_cepheid_distances")
        self.assertEqual(f["repeated_interval"]["disposition"]["outcome"]["reason"], "work_limit")
        self.assertGreater(Fraction(f["zero_correction"]["measures"]["chi2"]["lo"]), 9)

    def assert_primary_projection(self, f, mean, variance):
        # Check that the exclusions cover the original box without a gap
        # between the supernova and calibrator tests.
        original = self.reference["body"]["findings"][JOINT]["measures"]
        bright = f["too_bright"]["measures"]
        low_h, high_h = (f["too_faint_" + s]["measures"] for s in ("low_h", "high_h"))
        small, large = (f[s]["measures"] for s in ("too_small", "too_large"))
        for excluded in (bright, low_h, high_h):
            for key in ("at.b", "at.bc"):
                self.assertEqual(excluded[key], original[key])
        self.assertEqual(bright["at.little_h"], original["at.little_h"])
        h_min, split = interval(low_h, "at.little_h")
        other_split, h_max = interval(high_h, "at.little_h")
        self.assertEqual(split, other_split)
        self.assertEqual((h_min, h_max), interval(original, "at.little_h"))
        self.assertEqual(low_h["at.M_B"], high_h["at.M_B"])
        first, lower = interval(bright, "at.M_B")
        upper, last = interval(low_h, "at.M_B")
        self.assertEqual((first, last), interval(original, "at.M_B"))
        ceiling = f["calibrator_ceiling"]["measures"]
        self.assertEqual(Fraction(ceiling["at.M_B.fixed"]), upper)
        max_x = float(Fraction(ceiling["at.x.fixed"]))
        self.assertAlmostEqual(float(Fraction(ceiling["chi2"]["hi"])),
                               self.calibrator_score(float(upper), max_x), delta=1e-10)
        for excluded in (small, large):
            self.assertEqual(interval(excluded, "at.M_B"), (lower, upper))
            self.assertGreater(Fraction(excluded["chi2"]["lo"]), BUDGETS[LADDER])
        first, lower = interval(small, "at.x")
        upper, last = interval(large, "at.x")
        self.assertEqual((first, last), interval(original, "at.x"))
        self.assertEqual((lower, upper), (Fraction("0.00879"), Fraction("0.0768")))
        c_low, t_low = response(float(lower))
        c_high, t_high = response(float(upper))
        self.assertTrue(0.0427 < c_low < c_high < 0.362)
        self.assertTrue(-0.0467 < t_high < t_low < -0.004)
        self.assertLess(0.0467, math.sqrt(variance))
        self.assertLess(-c_low, mean)
        self.assertLess(t_low - c_low, -0.0468)
        screen_max = Fraction(f["screened_outside"]["measures"]["at.x"]["lo"])
        c, t = response(float(screen_max))
        self.assertTrue(c - t < 0.204 < response(max_x)[0])

    def test_domain_and_intersection(self):
        f = self.check("domain")
        summary = reduction(self.rows())
        mean, variance, scatter = summary
        self.assert_primary_projection(f, mean, variance)
        # The lower endpoint for d is the only one reached by negative predictions.
        limit = mean - math.sqrt((18 - scatter) * variance)
        for name, use_tip in (("screened", True), ("calibration", False)):
            inside = f[name + "_inside"]["measures"]
            outside = f[name + "_outside"]["measures"]
            self.assertEqual(Fraction(outside["at.x"]["lo"]) - Fraction(inside["at.x.fixed"]),
                             Fraction("0.000001"))
            self.assertEqual(Fraction(outside["at.x"]["hi"]), Fraction("0.35"))
            self.assertGreater(Fraction(outside["core.chi2_min.lo"]), 18)
            for x, passes in ((inside["at.x.fixed"], True), (outside["at.x"]["lo"], False)):
                c, t = response(float(Fraction(x)))
                self.assertEqual((t if use_tip else 0) - c >= limit, passes)
            c, t = response(0.04)
            split = f[name + "_at_split"]["measures"]["chi2_min"]
            self.assertAlmostEqual(float(Fraction(split["hi"])),
                                   score(summary, (t if use_tip else 0) - c), delta=1e-10)
        for theory in ("calibration_only", "screened"):
            point = {**self.point, "x": "0.04"}
            self.assert_primary(self.fixed(theory, PRIMARY, point), point)
        c, t = response(float(self.point["x"]))
        other = 10**((c - t) / 11.25) - 1
        self.assertTrue(0.035423 < other < 0.035424)
        self.assertAlmostEqual(-response(other)[0], t - c, delta=1e-13)
        for x in ("0.014181", str(other), "0.052378"):
            point = {**self.point, "x": x}
            self.assert_primary(self.fixed("calibration_only", PRIMARY, point), point)
        edge = dict(little_h="0.6901", b="0.022565", bc="0.13868",
                    M_B="-19.385 mag", delay="0.25 Gyr", x="0.0095")
        cal = self.assert_primary(self.audit("calibration_edge", "calibration_only"), edge)
        c, t = response(float(edge["x"]))
        d = -c
        self.assertGreater(d, -0.0468)
        paired = f["calibration_edge_paired"]["measures"]
        self.assertEqual(Fraction(paired["at.x.fixed"]), Fraction(edge["x"]))
        self.assertAlmostEqual(float(Fraction(paired["chi2.hi"])), score(summary, d), delta=1e-10)
        # At these same five background coordinates, screening covers
        # everything from the lower paired cut up to T(edge) - C(edge).
        self.assertEqual(cal, self.assert_primary(self.fixed("screened", PRIMARY, edge), edge))
        end = {**edge, "x": "0.03838"}
        self.assert_primary(self.fixed("screened", PRIMARY, end), end)
        host = self.fixed("screened", PAIRED, {"x": edge["x"]})["findings"][HOSTS]
        self.assertAlmostEqual(float(Fraction(host["measures"]["chi2.hi"])),
                               score(summary, t - c), delta=1e-10)
        self.assertTrue(limit < -0.05059 < t - c < -0.0468)
        self.assertLess(0.05059 - 0.0427, 0.17 * math.sqrt(variance))

    def test_primary_alone_can_exceed_common_error(self):
        point = dict(little_h="0.6735", b="0.0221", bc="0.141",
                     M_B="-19.453 mag", delay="0.25 Gyr", x="0.062")
        screen = self.assert_primary(self.audit("above_common_error", "screened"), point)
        cal = self.assert_primary(self.fixed("calibration_only", PRIMARY, point), point)
        self.assertEqual(screen, cal)
        c, t = response(float(point["x"]))
        self.assertGreater(abs(t), math.sqrt(2) * 0.025)
        summary = reduction(self.rows())
        for d in (-c, t - c):
            self.assertGreater(score(summary, d), 18)

    def test_covariance_sensitivity(self):
        f = self.check("sensitivity")
        summary = reduction(self.rows(), rho=Fraction(1, 2))
        c, t = response(float(self.point["x"]))
        other_c, other_t = response(0.02)
        for name, d in (("gr_half", 0), ("calibration_half", -c), ("screened_half", t - c),
                        ("screened_alternative", other_t - other_c)):
            self.assertAlmostEqual(float(Fraction(f[name]["measures"]["chi2_min"]["hi"])),
                                   score(summary, d), delta=1e-10)


if __name__ == "__main__":
    unittest.main()
