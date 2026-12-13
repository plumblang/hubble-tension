"""Independent quadratic controls for the joint conditional calculation."""

import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from scipy.linalg import cholesky, helmert, solve_triangular, svdvals

import joint
import native


class JointTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = os.environ.get("PP_INPUTS")
        if not raw:
            raise ValueError("Set PP_INPUTS to the pinned Pantheon+ input directory")
        plumb = Path(os.environ.get("PLUMB_SOURCE", joint.PLUMB))
        rows, cal, keep, covariance = joint.source(Path(raw))
        attachments, cls.profiles, q = joint.inputs(joint.HUBBLE, rows, cal)
        sys.path.insert(0, str(joint.HUBBLE / "research/stellar_residuals"))
        from catalogue import load

        cls.catalogue = load(Path(raw), plumb)
        cls.projections = {}
        for arm, order in (("positional", np.arange(1701)), ("q00", q)):
            cls.projections[arm] = joint.project(rows, cal, keep, covariance, order)
            joint.check_projection(arm, cls.projections[arm], plumb)
        cls.attachments = attachments

    def test_only_the_response_assignment_changes_across_cases(self):
        for arm, p in self.projections.items():
            with TemporaryDirectory() as scratch:
                reference = None
                for profile in self.profiles:
                    case = profile["case"]
                    mask = self.catalogue.mask(case)
                    work = Path(scratch) / case
                    native.stage(
                        work, arm, profile["x"], mask, p, self.catalogue.indices
                    )
                    data = work / "data"
                    axes = json.loads((data / "axes.json").read_text())["items"]
                    self.assertEqual(len(axes), 97)
                    roles = [a["role"] for a in axes[:77]]
                    self.assertEqual(roles, ["joint.calibrator"] * 77)
                    assignment = [a.pop("coordinate") for a in axes[:77]]
                    self.assertEqual(assignment, [f"d={d}" for d in mask])
                    self.assertEqual(
                        sum(int(d) for d in mask), int(profile["shifted_curves"])
                    )
                    observed = (
                        axes,
                        (data / "values.csv").read_bytes(),
                        (data / "covariance.fits").read_bytes(),
                    )
                    if reference is None:
                        reference = observed
                    else:
                        self.assertEqual(reference, observed)

    def test_reverse_schur_factorization(self):
        # Condition shape on all 77 calibrator rows, the reverse of the
        # reported 21 + 76 factorization.
        for arm, p in self.projections.items():
            cc, cross, k = p["cc"], p["cross"], p["k"]
            solved = np.linalg.solve(cc, cross)
            conditional_shape = k - cross.T @ solved
            np.linalg.cholesky(conditional_shape)
            prediction = joint.fixed_shape(p["zbin"])
            for profile in self.profiles:
                mask = np.array(self.catalogue.mask(profile["case"]), float)
                step = 11.25 * np.log10(1 + float(profile["x"]))
                ec = p["cal"] - step * mask + 19.408
                es = p["shape"] - prediction
                es_given_cal = es - cross.T @ np.linalg.solve(cc, ec)
                reverse = ec @ np.linalg.solve(cc, ec) + es_given_cal @ np.linalg.solve(
                    conditional_shape, es_given_cal
                )
                actual = joint.scores(p, mask, step, prediction)
                self.assertAlmostEqual(
                    reverse, actual["full"], delta=2e-8, msg=f"{arm}/{profile['case']}"
                )

    def test_contrast_basis_invariance(self):
        # Orthogonal Helmert contrasts are a second basis for the discarded
        # subspace, independent of the adjacent differences used by joint.py.
        h = helmert(77, full=False)
        np.testing.assert_allclose(h @ np.ones(77), 0, atol=1e-14)
        for arm, p in self.projections.items():
            w, cc, c, k = p["w"], p["cc"], p["cross"], p["k"]
            ucov = np.block(
                [
                    [np.array([[p["scalar_var"]]]), (w @ c)[None, :]],
                    [(w @ c)[:, None], k],
                ]
            )
            tu = np.column_stack((h @ cc @ w, h @ c))
            conditional_cov = h @ cc @ h.T - tu @ np.linalg.solve(ucov, tu.T)
            np.linalg.cholesky(conditional_cov)
            profile = next(r for r in self.profiles if r["case"] == "wide")
            mask = np.array(self.catalogue.mask(profile["case"]), float)
            step = 11.25 * np.log10(1 + float(profile["x"]))
            ec = p["cal"] - step * mask + 19.408
            es = p["shape"] - joint.fixed_shape(p["zbin"])
            innovation = h @ ec - tu @ np.linalg.solve(ucov, np.r_[w @ ec, es])
            alternative = innovation @ np.linalg.solve(conditional_cov, innovation)
            score = joint.scores(p, mask, step, joint.fixed_shape(p["zbin"]))
            self.assertAlmostEqual(
                alternative, score["conditional"], delta=2e-8, msg=arm
            )

    def test_reported_points_and_correlation(self):
        for arm, p in self.projections.items():
            shape = joint.fixed_shape(p["zbin"])
            shape_error = p["shape"] - shape
            shape_chi2 = shape_error @ np.linalg.solve(p["k"], shape_error)
            expected_shape = 33.92249964 if arm == "positional" else 34.60037430
            self.assertAlmostEqual(shape_chi2, expected_shape, delta=2e-7)
            d = np.diff(np.eye(77), axis=0)
            self.assertGreater(np.max(abs(d @ p["cross"])), 3e-4)
            self.assertLess(np.max(abs(d @ p["cc"] @ p["w"])), 2e-14)
            t = d @ p["cc"] @ d.T
            k_given_scalar = (
                p["k"]
                - np.outer(p["w"] @ p["cross"], p["w"] @ p["cross"]) / p["scalar_var"]
            )
            left = solve_triangular(cholesky(t, lower=True), d @ p["cross"], lower=True)
            whitened = solve_triangular(
                cholesky(k_given_scalar, lower=True), left.T, lower=True
            ).T
            self.assertEqual(np.linalg.matrix_rank(whitened), 20)
            expected_rho = 0.18838306285 if arm == "positional" else 0.19001126390
            self.assertAlmostEqual(svdvals(whitened)[0], expected_rho, delta=2e-9)
            cases = {}
            for profile in self.profiles:
                mask = np.array(self.catalogue.mask(profile["case"]), float)
                step = 11.25 * np.log10(1 + float(profile["x"]))
                cases[profile["case"]] = joint.scores(p, mask, step, shape)
                if arm == "positional":
                    self.assertAlmostEqual(
                        cases[profile["case"]]["marginal"],
                        float(profile["fixed_chi2"]),
                        delta=2e-7,
                    )
            reference = cases["uniform"]["conditional"]
            self.assertTrue(
                all(
                    cases[name]["conditional"] > reference
                    for name in ("sharp", "weak", "first", "wide")
                )
            )
            self.assertGreater(cases["first"]["conditional"] - reference, 140)
            self.assertGreater(cases["wide"]["conditional"] - reference, 130)


if __name__ == "__main__":
    unittest.main()
