import json
import os
from pathlib import Path
import tempfile
import unittest

from input_identity import STANDARD, encoded, same_inputs, sha


@unittest.skipUnless(os.getenv("PLUMB_SOURCE"), "requires the indexed standard library")
class Locks(unittest.TestCase):
    def setUp(self):
        original = Path(os.environ["PLUMB_SOURCE"]) / "std" / "lock.json"
        same_inputs(original)
        self.lock = json.loads(original.read_bytes())
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "lock.json"

    def test_archived(self):
        for artifact in self.lock["artifacts"].values():
            artifact.pop("axis_roles", None)
        self.path.write_bytes(encoded(self.lock))
        self.assertEqual(sha(self.path.read_bytes()), STANDARD)
        same_inputs(self.path, indexed=False)
        with self.assertRaisesRegex(ValueError, "axis-role"):
            same_inputs(self.path)

    def test_changed_index(self):
        self.lock["artifacts"]["data/pantheon_disjoint_axes.json"]["axis_roles"] = []
        self.path.write_bytes(encoded(self.lock))
        with self.assertRaisesRegex(ValueError, "axis-role"):
            same_inputs(self.path)

    def test_changed_covariance(self):
        self.lock["artifacts"]["data/pantheon_disjoint_cov.csv"]["sha256"] = "0" * 64
        self.path.write_bytes(encoded(self.lock))
        with self.assertRaisesRegex(ValueError, "scientific inputs"):
            same_inputs(self.path)

    def test_duplicate(self):
        self.path.write_bytes(b'{"modules": {},' + encoded(self.lock)[1:])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            same_inputs(self.path)
