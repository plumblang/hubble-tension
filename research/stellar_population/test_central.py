"""Independent arithmetic and isolated compiler regressions for the fixed examples."""

import csv
from fractions import Fraction as F
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import central_check as c


def transfer():
    return c.rows(c.WORKSPACE / "data/transfer.csv")


class StoredData(unittest.TestCase):
    def test_digest_and_field(self):
        self.assertEqual(c.digest(c.WORKSPACE / "plumb.lock"), c.LOCK)
        table = transfer()
        active = [r for r in table if F(r["potential"]) < F("-8.31085")]
        self.assertEqual(len(active), 28)
        self.assertEqual(sum(int(r["stars"]) for r in active), 1555)
        self.assertEqual(
            {r["id"] for r in active if int(r["index"])},
            {"N2442", "N4038", "N5643", "N7250"},
        )
        self.assertEqual(sum(F(r["weight"]) for r in active), F(".767328374574"))
        self.assertLess(
            abs(
                sum(F(r["weight"]) * F(r["response"]) for r in table)
                - F("3.687532622916")
            ),
            F("1e-10"),
        )

    def test_separation_and_anchor_covariance(self):
        packed = c.rows(c.WORKSPACE / "data/widths.csv")
        with (c.REDUCTIONS / "pairs.csv").open() as stream:
            pairs = list(csv.DictReader(stream))
        self.assertEqual([r["host"] for r in pairs], [r["id"] for r in packed])
        weights = [1 / (F(r["a"]) ** 2 + F(r["b"]) ** 2) for r in packed]
        p = sum(weights[i] for i in [2, 4, 8, 9])
        s = sum(weights)
        info = p - p * p / (800 + s)
        self.assertTrue(F("244.82") < info < F("244.84"))
        self.assertLess(info, p)
        x = F(".012061102659916747")
        t = 2.5 * np.log10(
            1
            - float(F("0.04663") / F("0.95337")) * np.expm1(8.389 * np.log1p(float(x)))
        )
        self.assertAlmostEqual(
            abs(t) * np.sqrt(float(info)), 0.08814623330466, places=12
        )

    def test_no_hidden_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            c.unique([("scope", "first"), ("scope", "second")])

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "R22 data unavailable")
    def test_n4258_projection_by_separate_normal_equations(self):
        source = Path(os.environ["R22_INPUTS"])
        y, x, v, _ = c.inj.r22_inputs(source)
        stars, _, s, _ = c.inj.population(source)
        hosts = [r["id"] for r in transfer()]
        _, _, active = c.inj.central_potential(source, hosts)
        labels = np.isin(stars, sorted(active))
        obs = np.r_[0:3130, 3209:3214]
        design = np.delete(x[obs], 42, axis=1)
        w = cho_solve(cho_factor(v[np.ix_(obs, obs)]), design)
        signal = np.zeros(len(obs))
        signal[:2150] = np.where(labels, s, 0.0)
        answer = np.linalg.solve(
            w.T @ design, w.T @ (y[obs] + signal)
        ) - np.linalg.solve(w.T @ design, w.T @ y[obs])
        np.testing.assert_allclose(
            answer[:37] - answer[37],
            [float(r["relative"]) for r in transfer()],
            atol=2e-10,
            rtol=0,
        )


@unittest.skipUnless(os.getenv("PLUMB_BIN"), "set PLUMB_BIN for locked compiler checks")
class Validation(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.folder = self.root / "projection"
        shutil.copytree(c.WORKSPACE, self.folder)
        self.bin = Path(os.environ["PLUMB_BIN"]).resolve()

    def plumb(self, *args, ok=True):
        result = subprocess.run(
            [self.bin, "--offline", *args],
            cwd=self.folder,
            check=False,
            text=True,
            capture_output=True,
            timeout=180,
        )
        self.assertEqual(
            result.returncode == 0, ok, (result.stderr + result.stdout)[-500:]
        )
        return result

    def audit(self, case, tag):
        directory = self.root / tag
        self.plumb(
            "audit",
            "--no-cache",
            "--locked",
            "central.plumb",
            "--case",
            case,
            "--out",
            directory,
        )
        return c.read(directory / "receipt.json")["body"]

    def test_wrong_case_wrong_file_and_relock(self):
        candidate = self.audit("stellar_primary", "evidence")
        c.verify_audit(candidate, "stellar", "primary", {})
        with self.assertRaisesRegex(ValueError, "experiment"):
            c.verify_audit(candidate, "patterned", "primary", {})
        self.plumb(
            "replay", self.root / "evidence", "--target", "responses.plumb", ok=False
        )
        path = self.folder / "data/transfer.csv"
        path.write_text(path.read_text().replace("0.01946197936", "0.11946197936"))
        self.plumb("lock", "--check", ".", ok=False)
        self.plumb("lock", ".")
        self.assertNotEqual(c.digest(self.folder / "plumb.lock"), c.LOCK)
        self.plumb("validate", ".", ok=False)

    def test_syntax_price_boundary(self):
        # Only the ten integer coordinates of this scope are at issue.
        self.assertEqual(
            [
                h
                for h in range(1, 11)
                if (1 < h < 6 and h % 2 == 1) or (8 < h and h % 1 == 0)
            ],
            [3, 5, 9, 10],
        )
        before = {
            s: self.audit("step_gravity_" + s, "submitted-" + s) for s in c.LABELS
        }
        path = self.folder / "law.plumb"
        source = (
            path.read_text()
            .replace(
                "def tip(x):", "def tip_fraction = 0.04663 / (1 - 0.04663)\ndef tip(x):"
            )
            .replace(
                "(1 - 0.04663 * (1 + x)^8.389) / (1 - 0.04663)",
                "1 - tip_fraction*((1 + x)^8.389 - 1)",
            )
            .replace(
                "h == 3 or h == 5 or h == 9 or h == 10",
                "(h > 1 and h < 6 and mod(h,2) == 1) or (h > 8 and mod(h,1) == 0)",
            )
        )
        path.write_text(source)
        self.plumb("lock", ".")
        self.plumb("validate", ".")
        for scope, old in before.items():
            current = self.audit("step_gravity_" + scope, "alternative-" + scope)
            self.assertEqual(old["findings"], current["findings"])
            for body, price, status in [
                (old, 15, "rejected"),
                (current, 12, "within_limits"),
            ]:
                summary = body["audit_summary"]
                self.assertEqual(summary["complexity"]["price"], price)
                self.assertEqual(summary["study_admission"]["status"], status)


if __name__ == "__main__":
    unittest.main()
