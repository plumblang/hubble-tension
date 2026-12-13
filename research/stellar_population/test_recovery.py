"""Independent checks of the finite synthetic recovery calculation."""

from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

from recovery import (
    COUNTS,
    CUT,
    OLD_COEFFICIENT,
    POINTS,
    RESIDUAL,
    FRESH_SLOPE,
    ROUNDED,
    minimum_switches,
    old_counts,
    penalty,
    stage,
    verify_toy,
)


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.shares = tuple(F(x, sum(ROUNDED)) for x in ROUNDED)

    def test_explicit_recovery_mean(self):
        n = 21
        before = [-F("0.12"), F("0.12")] * 10 + [F(0)]
        c = F("0.048")
        shift = c * FRESH_SLOPE / OLD_COEFFICIENT[0]
        self.assertEqual(len(before), n)
        self.assertEqual(sum(before), 0)
        self.assertGreater(RESIDUAL, CUT)
        self.assertLess(RESIDUAL - shift, CUT)
        after = [x - shift for x in before] + [RESIDUAL - shift]
        measured_shift = sum(before) / n - sum(after) / (n + 1)
        self.assertEqual(measured_shift, shift - RESIDUAL / (n + 1))
        one = (0, 0, 0, 0, 0, 1, 0, 0, 0)
        self.assertEqual(
            penalty(self.shares, COUNTS, one), self.shares[5] * (shift - measured_shift)
        )

    def test_dynamic_programming_confirms_exact_minimum_counts(self):
        maximum = 14
        # A separate knapsack recurrence checks the globally best loss for
        # every candidate count, including hosts absent from the witness.
        opt = [F(0)] + [None] * maximum
        for p, n in zip(self.shares, COUNTS, strict=True):
            next_opt = [None] * (maximum + 1)
            for used, old in enumerate(opt):
                if old is None:
                    continue
                for add in range(maximum - used + 1):
                    value = old + p * RESIDUAL * add / (n + add)
                    j = used + add
                    if next_opt[j] is None or value > next_opt[j]:
                        next_opt[j] = value
            opt = next_opt
        for c, floor, expected_zero in POINTS:
            low = c * FRESH_SLOPE / OLD_COEFFICIENT[1]
            high = c * FRESH_SLOPE / OLD_COEFFICIENT[0]
            count, chosen, loss = minimum_switches(self.shares, COUNTS, low, high, F(0))
            self.assertEqual(count, expected_zero)
            self.assertEqual(loss, opt[count])
            self.assertGreaterEqual(low - opt[count - 1], 0)
            self.assertLess(high - opt[count], 0)
            self.assertEqual(sum(chosen.values()), count)
            self.assertGreater(low, floor)

    def test_stage_rejects_changed_module(self):
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder) / "study"
            stage(work, False)
            stage(work, True)
            module = work / "recovery.plumb"
            module.write_text(module.read_text() + "\n")
            with self.assertRaisesRegex(ValueError, "unreviewed study module"):
                stage(work, True)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 files required")
    def test_pinned_design(self):
        counts = old_counts(Path(os.environ["R22_INPUTS"]))
        self.assertEqual(counts, COUNTS)
        results = verify_toy(counts)
        self.assertEqual([x[5] for x in results], [14, 12])


if __name__ == "__main__":
    unittest.main()
