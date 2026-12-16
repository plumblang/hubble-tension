"""Input, sign and reporting controls for the historical survey."""

import hashlib
from types import SimpleNamespace
import unittest

import numpy as np

import survey_response as check


class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        index = sorted(
            (int(r["equation0"]), r)
            for r in check.table("membership")
            if r["equation0"]
        )
        cls.data = SimpleNamespace(
            labels=[f"r22_{i:04}_{r['host']}_{r['id']}" for i, r in index],
            indices=[i for i, _ in index],
            group=[check.HOSTS.index(r["host"]) for _, r in index],
            raw=lambda: (),
        )
        cls.rows = list(check.records(cls.data))

    def test_sources_match_review(self):
        lock = check.inj.checked(check.SRC / "reviewed.lock", check.LOCK)
        verified = check.old.read(lock)
        files = dict(check.sources(self.data, self.rows))
        for kind in ("modules", "artifacts"):
            for k, row in verified[kind].items():
                key = row["path"] if kind == "modules" else k
                if key not in (
                    "data/stars.csv",
                    "data/tracers.json",
                    "data/coefficients.json",
                ):
                    self.assertEqual(
                        hashlib.sha256(files[key]).hexdigest(), row["sha256"]
                    )

    def test_reversed_ids_block(self):
        broken = SimpleNamespace(
            **{**vars(self.data), "indices": self.data.indices[::-1]}
        )
        with self.assertRaisesRegex(ValueError, "exposure axes"):
            list(check.records(broken))

    def test_upper_and_lower_are_attainable(self):
        values = np.array([r[6:8] for r in self.rows])
        w = np.array([r[-2] / r[-1] for r in self.rows]) / 901507155160
        self.assertAlmostEqual(sum(w), 0)
        for ref in (19400000, 19500000):
            terms = 2500 * np.log10(values / ref) * w[:, None]
            self.assertAlmostEqual(sum(terms.min(axis=1)), 2.70471609, places=7)
            self.assertAlmostEqual(sum(terms.max(axis=1)), 3.01297472, places=7)
            self.assertGreater(sum(terms[:, 0]), sum(terms.min(axis=1)))

    def test_no_silent_rescaling_or_missing_checks(self):
        self.assertEqual(check.units("1.9404342E-20"), 19404342)
        for bad in ("0", "-1", "1.94043421E-20"):
            with self.assertRaisesRegex(ValueError, "invalid inverse sensitivity"):
                check.units(bad)
        with self.assertRaisesRegex(ValueError, "wrong checks"):
            check.findings({})
