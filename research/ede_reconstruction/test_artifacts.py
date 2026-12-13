"""Refusal controls for published reconstruction artifacts."""

import copy
import tempfile
import unittest
from pathlib import Path

import artifacts


class ArtifactControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = artifacts.DATA / "runs/tracer_1.json"
        cls.sample = artifacts.validate_run(artifacts.read_json(path), 1)

    def test_pinned_spectra_and_duplicate_keys(self):
        self.assertIn("rd", artifacts.read_spectrum(artifacts.DATA, "ede"))
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "duplicate.json"
            path.write_text('{"frame": 1, "frame": 2}')
            with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
                artifacts.read_json(path)
            copied = Path(scratch) / "ede.npz"
            copied.write_bytes((artifacts.DATA / "ede.npz").read_bytes() + b"x")
            with self.assertRaisesRegex(ValueError, "wrong pinned"):
                artifacts.read_spectrum(scratch, "ede")

    def test_missing_swapped_axes_counts_and_frame_refuse(self):
        mutations = (
            lambda x: x.pop("xi"),
            lambda x: x["xi"].pop("fid_pre"),
            lambda x: x["spatial_axes"].reverse(),
            lambda x: x["multipoles"].reverse(),
            lambda x: x["shell_centers"].reverse(),
            lambda x: x["rows"].pop(),
            lambda x: x["xi"]["fid_pre"].pop(),
            lambda x: x.__setitem__("random_count", x["random_count"] + 1),
            lambda x: x.__setitem__("frame", "physical_Mpc"),
            lambda x: x.__setitem__("spectra_dir", "untrusted-data"),
        )
        for mutate in mutations:
            with self.subTest(mutate=mutate):
                run = copy.deepcopy(self.sample)
                mutate(run)
                with self.assertRaises(ValueError):
                    artifacts.validate_run(run, 1)

    def test_analysis_shift_axes_and_phase_count_refuse(self):
        path = artifacts.DATA / "runs/tracer_1_cv_analysis.json"
        analysis = artifacts.validate_analysis(artifacts.read_json(path), 1)
        for change in ("axes", "count", "index"):
            wrong = copy.deepcopy(analysis)
            if change == "axes":
                wrong["shift_axes"].reverse()
            elif change == "count":
                wrong["seeds"] = 11
            else:
                wrong["tracer_index"] = 2
            with self.subTest(change=change), self.assertRaises(ValueError):
                artifacts.validate_analysis(wrong, 1, 12)

    def test_inconsistent_phase_or_fit_metadata(self):
        path = artifacts.DATA / "runs/tracer_1_cv_analysis.json"
        source = artifacts.read_json(path)
        mutations = (
            lambda x: x["fit"]["fid_pre"].__setitem__("extra", 1),
            lambda x: x["fit"]["ede_post"]["fitted"].reverse(),
            lambda x: x["refused"].__setitem__("fid_post", "unknown"),
            lambda x: x["phases"]["post"].__setitem__("extra", False),
            lambda x: x["phases"]["post"]["halves_pct"].pop(),
            lambda x: x["phases"]["post"]["differential_pct"].reverse(),
            lambda x: x["phases"]["post"]["jackknife_se_pct"].__setitem__(1, -1),
            lambda x: x["phases"].pop("pre"),
            lambda x: x["phases"]["reconstruction_only"].__setitem__(
                "jackknife_refusals", -1
            ),
        )
        for mutate in mutations:
            wrong = copy.deepcopy(source)
            mutate(wrong)
            with self.assertRaises(ValueError):
                artifacts.validate_analysis(wrong, 1, 12)

    def test_json_numbers_require_a_numeric_type(self):
        for value in (True, "4", float("inf"), None):
            with self.assertRaises(ValueError):
                artifacts.finite_array([value], (1,), "bad measurement")

    def test_no_second_control_adjustment(self):
        import cv

        source = artifacts.DATA / "runs/tracer_1_cv.json"
        with self.assertRaisesRegex(ValueError, "already applied"):
            cv.transform(source)


if __name__ == "__main__":
    unittest.main()
