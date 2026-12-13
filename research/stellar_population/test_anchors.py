"""Independent checks of the anchor design calculation."""

from fractions import Fraction
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.stats import wasserstein_distance

from anchors import (
    ANCHORS,
    CONTROL,
    PANEL,
    SHARE,
    Sample,
    cdf_matrix,
    load,
    select,
    solve,
)
from threshold import stage, witness


class AnchorDesignTest(unittest.TestCase):
    def test_cdf_integral_agrees_with_independent_transport(self):
        z = np.array([-0.3, 0.1, -0.2, 0.2])
        sample = Sample(
            np.arange(4),
            np.array(["a", "a", "b", "b"]),
            np.array(["HST"] * 4),
            np.array([1.0, 1.0, -1.0, -1.0]),
            np.column_stack((np.zeros(4), np.zeros(4), z)),
        )
        w = np.full(4, 0.5)
        f, dx, _ = cdf_matrix(sample)
        self.assertAlmostEqual(
            dx @ abs(f @ w),
            wasserstein_distance(z[:2], z[2:], u_weights=w[:2], v_weights=w[2:]),
            places=14,
        )

    def test_unmatched_atom_forces_a_threshold_gap(self):
        z = np.array([-0.31, -0.27, -0.29, 0.0])
        s = np.array([1.0, 1.0, -1.0, -1.0])
        sample = Sample(
            np.arange(4),
            np.array(["t", "t", "LMC", "other"]),
            np.array(["HST"] * 4),
            s,
            np.column_stack((np.zeros(4), np.zeros(4), z)),
        )
        f, _, _ = cdf_matrix(sample)
        w = np.array([0.1, 0.1, 0.2, 0.0])
        self.assertAlmostEqual(max(abs(f @ w)), w[2] / 2, places=14)
        self.assertFalse(any(z[:2] == z[2]))

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 files required")
    def test_released_design_and_minimax_lower_bound(self):
        data = load(Path(os.environ["R22_INPUTS"]))
        original = select(data, CONTROL)
        base = solve(original, CONTROL, fixed={h: 0.5 for h in CONTROL})
        ngc = select(data, CONTROL + ("N4258",))
        ngc_fit = solve(ngc, CONTROL + ("N4258",))
        sample = select(data, CONTROL + ("N4258", "LMC"))
        metal = solve(sample, CONTROL + ("N4258", "LMC"))
        threshold = solve(sample, CONTROL + ("N4258", "LMC"), "ks")
        self.assertAlmostEqual(base["w1"], 0.015082304941091, places=10)
        self.assertAlmostEqual(ngc_fit["w1"], base["w1"], places=10)
        self.assertLess(metal["w1"], 0.000331)
        self.assertAlmostEqual(threshold["ks"], SHARE["N7250"] / 3, places=9)
        self.assertGreater(metal["ks"], 0.18)
        self.assertEqual(len(PANEL), 9)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 files required")
    def test_exact_step_uses_every_catalogue_boundary(self):
        sample = select(load(Path(os.environ["R22_INPUTS"])), CONTROL + ANCHORS)
        idx, _, weights = witness(sample)
        target = Fraction(189317843895, 901507155160)
        active = dict(zip(idx.tolist(), weights, strict=True))
        cdf = Fraction(0)
        gap = Fraction(0)
        cost = Fraction(0)
        previous = Fraction(0)
        for z in np.unique(sample.metal):
            coordinate = Fraction(float(z))
            cost += abs(cdf) * (coordinate - previous)
            for i in np.flatnonzero(sample.metal == z):
                cdf += int(sample.sign[i]) * active.get(i, 0)
            gap = max(gap, abs(cdf))
            previous = coordinate
        self.assertEqual(cdf, 0)
        self.assertEqual(gap, target / 3)
        self.assertAlmostEqual(float(cost), 0.026773064076726, places=14)
        # Separate unknown per-model calibration functions are essential.
        residual = Fraction("0.0146") * Fraction("4.11") / Fraction("4.61591115")
        residual -= 4 * Fraction("0.003")
        self.assertLess(2 * Fraction("0.00714") * gap, residual)
        self.assertGreater(2 * Fraction("0.00715") * gap, residual)
        self.assertLess(Fraction("0.00715") * gap, residual)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 files required")
    def test_reject_changed_staged_row_and_unmatched_lmc_assignment(self):
        data = load(Path(os.environ["R22_INPUTS"]))
        sample = select(data, CONTROL + ANCHORS)
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            stage(sample, folder, False)
            stage(sample, folder, True)
            csv = folder / "data" / "selected.csv"
            csv.write_text(csv.read_text().replace("r22_1999", "r22_1998"))
            with self.assertRaisesRegex(ValueError, "unreviewed design rows"):
                stage(sample, folder, True)
        sample.metal[np.flatnonzero(sample.host == "LMC")[0]] += 1 / 1024
        with self.assertRaisesRegex(ValueError, "metallicity support"):
            witness(sample)


if __name__ == "__main__":
    unittest.main()
