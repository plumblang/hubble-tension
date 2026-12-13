"""Small rejection tests. The full numerical checks run in verify.py."""

import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from run import coefficients, receipt, verify_lock
from verify import bound_mixtures


class Inputs(unittest.TestCase):
    def test_refuse_synthetic_calibration_exports(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "runs" / "design" / "receipt.json"
            path.parent.mkdir(parents=True)
            for key in ("projected", "separation.response", "ladder_shift.M_B"):
                body = dict(
                    findings={"check": {}},
                    expectations={"check": True},
                    emitted={key: {}},
                )
                path.write_text(
                    json.dumps(dict(envelope={"target": "design.plumb"}, body=body))
                )
                if key == "ladder_shift.M_B":
                    self.assertIn("check", receipt(Path(root), "design"))
                else:
                    with self.assertRaisesRegex(ValueError, "synthetic"):
                        receipt(Path(root), "design")

    def test_refuse_substitution_and_failed_expectations(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "runs" / "response" / "receipt.json"
            path.parent.mkdir(parents=True)
            for target, checks in (
                ("calibrator.plumb", {"control": True}),
                ("response.plumb", {"control": False}),
                ("response.plumb", {}),
                ("response.plumb", {"other": True}),
                ("response.plumb", {"control": 1}),
            ):
                with self.subTest(target=target, checks=checks):
                    path.write_text(
                        json.dumps(
                            {
                                "envelope": {"target": target},
                                "body": {
                                    "findings": {"control": {}},
                                    "expectations": checks,
                                },
                            }
                        )
                    )
                    with self.assertRaises(ValueError):
                        receipt(Path(root), "response")

    def test_unreviewed_lock_fails_before_execution(self):
        with tempfile.TemporaryDirectory() as root:
            (Path(root) / "plumb.lock").write_text("{}")
            with self.assertRaisesRegex(ValueError, "reviewed reduction lock"):
                verify_lock("unused", Path(root))

    def test_selected_equations(self):
        design = np.zeros((46, 3215))
        design[[0, 38], :2150] = 1
        with tempfile.TemporaryDirectory() as root:
            coefficients(design, Path(root) / "valid.csv")
            for row, value in ((1, 1), (0, 0), (0, -1), (41, np.nan)):
                with self.subTest(row=row, value=value):
                    edited = design.copy()
                    edited[row, 0] = value
                    with self.assertRaises((ValueError, AssertionError)):
                        coefficients(edited, Path(root) / "invalid.csv")

    def test_bound_uses_conservative_edges(self):
        def finding(score, mb):
            return {
                "measures": {
                    "chi2_min": {"lo": "0", "hi": score},
                    "qhat.M_B": {"lo": "-0.1538966", "hi": mb},
                }
            }

        projections = {
            "uniform_shift": finding("0", "-0.1538965"),
            "all_second": finding("0.24", "-0.14"),
            "all_third": finding("0.10", "-0.14"),
        }
        bound_mixtures(projections)
        for score, mb in (("0.36", "-0.14"), ("0.24", "0"), ("0.24", "-0.13")):
            with self.subTest(score=score, mb=mb):
                projections["all_third"] = finding(score, mb)
                with self.assertRaises(ValueError):
                    bound_mixtures(projections)
