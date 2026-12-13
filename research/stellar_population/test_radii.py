"""Check the conditional radius witnesses against the pinned source rows."""

import math
import os
from pathlib import Path
import tempfile
import unittest

import radii


@unittest.skipUnless(os.getenv("R22_INPUTS"), "set R22_INPUTS to the pinned release")
class RadiusChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.group = radii.stars(Path(os.environ["R22_INPUTS"]))
        cls.n5643 = [s for s in cls.group if s.host == "N5643"]
        cls.n4258 = [s for s in cls.group if s.host == "N4258"]

    def test_locked_rows_and_partition(self):
        self.assertEqual(len(self.group), 694)
        self.assertEqual(
            radii.csv_content(self.group), (radii.HERE / "radii.csv").read_text()
        )
        self.assertEqual(
            (self.n4258[423].row, self.n4258[423].name), (2573, "B3341403")
        )
        self.assertEqual((self.n4258[424].row, self.n4258[424].name), (2574, "C083"))

    def test_constructive_output_cells(self):
        margin, radial_margin, displacement = radii.n5643_witness(self.n5643)
        self.assertGreater(margin, 2e-7)
        self.assertGreater(radial_margin, 4e-7)
        self.assertLess(displacement, 0.23)
        margin, maximum_error, _ = radii.old_grid_witness(self.n4258[424:])
        self.assertGreater(margin, 3e-7)
        self.assertLess(maximum_error, 4.7e-6)

    def test_radial_scale_and_local_pair(self):
        a, b, _, rms = radii.fit(self.n4258[:423])
        self.assertLess(rms, 3.1e-6)
        residuals = [s.t - a - b * radii.star_radius(s) for s in self.n4258[424:]]
        self.assertGreater(min(residuals), 0.020)
        self.assertLess(max(residuals), 0.043)
        old, new = self.n4258[435], self.n4258[352]
        gap = radii.separation(old.ra, old.dec, new.ra, new.dec)
        bound = abs(b) * gap / math.cos(math.radians(67))
        self.assertLess(gap, 0.16)
        self.assertGreater(abs(old.t - new.t), 100 * bound)

    def test_common_radial_slack(self):
        self.assertLess(radii.radial_slack(self.n5643)[2], 1e-8)
        self.assertLess(radii.radial_slack(self.n4258[:423])[2], 1e-8)
        self.assertGreater(radii.radial_slack(self.n4258)[2], 0.0214)

    @unittest.skipUnless(
        os.getenv("RADII_SOURCES"), "set RADII_SOURCES for archived source checks"
    )
    def test_archived_matches_and_science_digest(self):
        source = Path(os.environ["RADII_SOURCES"])
        radii.source_matches(self.n4258, source)
        original = (source / "yuan4258-coordinate-period.tsv").read_text()
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "yuan4258-coordinate-period.tsv"
            path.write_text("# arbitrary retrieval metadata\n" + original)
            self.assertEqual(len(radii.vizier_rows(path)), 669)
            path.write_text(
                original.replace("J121856.37+471611.8", "J121856.38+471611.8", 1)
            )
            with self.assertRaises(AssertionError):
                radii.vizier_rows(path)


if __name__ == "__main__":
    unittest.main()
