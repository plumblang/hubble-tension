"""Verify the stored signed-radiation point pairs without a local Boltzmann solver."""
import gzip
import os
import shutil
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import camb_points as camb
from triage import read_json


class CambPointTest(unittest.TestCase):
    def test_matched_scores_stay_separate(self):
        for case in camb.POINTS:
            with self.subTest(case=case.theory):
                point = camb.check_point(read_json(case.receipt), case)
                control = camb.check_point(read_json(case.control.receipt), case.control)
                lo, hi = camb.difference(point, control)
                self.assertLess(lo, hi)
                if case == camb.RULER:
                    self.assertLess(hi, 0)
                elif case in (camb.ACT, camb.LENSING):
                    self.assertLess(lo, 0)
                    self.assertGreater(hi, 0)
                elif case == camb.PLIK:
                    self.assertGreater(lo, 0)

    def test_plumb_verifies_both_digests_and_compares_only_matching_blocks(self):
        binary = shutil.which(os.environ.get("PLUMB_BIN", "plumb"))
        if binary is None and "PLUMB_BIN" not in os.environ:
            self.skipTest("set PLUMB_BIN to the Plumb executable")
        self.assertIsNotNone(binary)
        with tempfile.TemporaryDirectory() as work:
            for case in camb.POINTS:
                paths = []
                for item in (case, case.control):
                    path = Path(work) / f"{item.theory}.json"
                    data = item.receipt.read_bytes()
                    path.write_bytes(gzip.decompress(data) if item.spectra else data)
                    paths.append(path)
                camb.compare_pair(binary, case, *paths)

    def test_missing_multipole_or_wider_error_refused(self):
        case = camb.ACT
        receipt = read_json(case.receipt)
        q = receipt["body"]["backend_point"]["quantities"]
        last = q.pop("te[6325]")
        with self.assertRaisesRegex(ValueError, "multipole count"):
            camb.check_point(receipt, case)
        q["te[6325]"] = {**last, "declared_error": "1/100"}
        with self.assertRaisesRegex(ValueError, "invalid multipole"):
            camb.check_point(receipt, case)

    def test_wrong_point_missing_condition_and_wrong_solver_refused(self):
        case = camb.RULER
        receipt = read_json(case.receipt)
        with self.assertRaisesRegex(ValueError, "wrong CAMB point"):
            camb.check_point(receipt, case.control)
        finding = camb.check_point(receipt, case)
        del finding["assumptions"]["assumptions"]["regime.template_near_fiducial"]
        with self.assertRaisesRegex(ValueError, "missing template condition"):
            camb.check_point(receipt, case)
        receipt["body"]["backend_point"]["executable_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "solver provenance"):
            camb.check_point(receipt, case)

    def test_reference_must_fit_both_the_printed_cells_and_score(self):
        case = camb.RULER
        receipt = read_json(case.receipt)
        camb.compare_reference(case, receipt, 149.64854457, 17.51885478)
        with self.assertRaisesRegex(ValueError, "outside allowance"):
            camb.compare_reference(case, receipt, 149.64, 17.51885478)
        # Full CAMB distances and the flat matter-plus-Lambda reduction are different predictions.
        with self.assertRaisesRegex(ValueError, "reference score"):
            camb.compare_reference(case, receipt, 149.64854457, 17.3722398)

    def test_last_multipole_is_checked_in_physical_units(self):
        case = camb.PLIK
        receipt = read_json(case.receipt)
        q = receipt["body"]["backend_point"]["quantities"]
        reference = {}
        for field, (first, end, _) in case.spectra.items():
            reference[field] = {
                ell: float(Fraction(q[f"{field}[{ell}]"]["value"]) * 2725500**2)
                for ell in range(first, end)
            }
        camb.compare_reference(case, receipt, reference, 588.38908071)
        reference["tt"][2508] += 1
        with self.assertRaisesRegex(ValueError, r"outside allowance at tt\[2508\]"):
            camb.compare_reference(case, receipt, reference, 588.38908071)

    def test_scan_distinguishes_a_score_from_a_multipole_bound(self):
        case = camb.PLIK
        receipt = read_json(case.receipt)
        q = receipt["body"]["backend_point"]["quantities"]
        ref = {
            field: {ell: float(Fraction(q[f"{field}[{ell}]"]["value"]) * 2725500**2)
                    for ell in range(first, end)}
            for field, (first, end, _) in case.spectra.items()
        }
        scan, covered = camb.resolution_scan(case, receipt, ref, 588.38908071)
        self.assertTrue(covered)
        self.assertEqual({k: (r.count, r.outside) for k, r in scan.items()},
                         {"tt": (2479, 0), "te": (1967, 0), "ee": (1967, 0)})
        ref["tt"][2508] += 1
        ref["te"][30] -= 2
        missed = {}
        scan, covered = camb.resolution_scan(case, receipt, ref, 588.38908071, outside_cells=missed)
        self.assertTrue(covered)
        self.assertEqual((scan["tt"].outside, scan["tt"].cell), (1, "tt[2508]"))
        self.assertEqual((scan["te"].outside, scan["te"].cell), (1, "te[30]"))
        self.assertEqual(scan["ee"].outside, 0)
        ref["tt"][30] += 3
        self.assertFalse(camb.resolution_scan(case, receipt, ref, 588.8, outside_cells=missed)[1])
        self.assertEqual(missed, {"tt": {"tt[2508]", "tt[30]"}, "te": {"te[30]"}})
        with self.assertRaisesRegex(ValueError, "outside allowance"):
            camb.compare_reference(case, receipt, ref, 588.38908071)
        q["te[30]"]["declared_error"] = "1"
        with self.assertRaisesRegex(ValueError, "invalid multipole"):
            camb.resolution_scan(case, receipt, ref, 588.38908071)

    def test_pr4_checks_dimensionless_pp_including_the_response_tail(self):
        case = camb.LENSING
        receipt = read_json(case.receipt)
        q = receipt["body"]["backend_point"]["quantities"]
        pp = {ell: float(Fraction(q[f"pp[{ell}]"]["value"])) for ell in range(8, 2501)}
        camb.compare_reference(case, receipt, {"pp": pp}, 8.75936995)
        pp[2500] += 4e-11
        with self.assertRaisesRegex(ValueError, r"outside allowance at pp\[2500\]"):
            camb.compare_reference(case, receipt, {"pp": pp}, 8.75936995)
        q["pp[2500]"]["value"] = "-1/1000000000"
        with self.assertRaisesRegex(ValueError, "invalid multipole"):
            camb.check_point(receipt, case)

    def test_pr4_requires_the_marginalized_standalone_likelihood(self):
        case = camb.LENSING.control
        receipt = read_json(case.receipt)
        finding = camb.check_point(receipt, case)
        finding["measures"]["supersession"] = "planck_pr4_camspec_compressed -> other"
        with self.assertRaisesRegex(ValueError, "standalone"):
            camb.check_point(receipt, case)
        del finding["measures"]["supersession"]
        del finding["assumptions"]["assumptions"]["regime.planck_pr4_lensing_cmbmarged"]
        with self.assertRaisesRegex(ValueError, "standalone"):
            camb.check_point(receipt, case)


if __name__ == "__main__":
    unittest.main()
