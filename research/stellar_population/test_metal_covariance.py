"""Cross-host reconstruction, pivot independence and scope controls."""

import csv
from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import metal_covariance as m


class TableChecks(unittest.TestCase):
    def test_radius_enclosures(self):
        with (m.c.HERE / "loadings.csv").open() as fh:
            fields = csv.reader(fh)
            self.assertEqual(next(fields), m.HEADER.split())
            rows = [[label, *map(int, data)] for label, *data in fields]
        self.assertEqual(len(rows), 2593)
        seen = set()
        for i, (label, r, h, z, n, t, j, k, x, y, d) in enumerate(rows):
            seen.add(h)
            self.assertEqual((r, label), (i, f"r{i}"))
            self.assertEqual(len({h, rows[j][2], rows[k][2]}), 3)
            self.assertEqual(round(F(z * 100000, 1 << 37)) + 869000, n)
            self.assertGreater(t * x, 0)
            self.assertGreater(t * y, 0)
            self.assertGreater(d, 0)
            ratio = F(x * y * 250000000000, d << 57)
            lo = ratio * 9999999 * 10**7 / 10000001**2
            hi = ratio * 10000001 * 10**7 / 9999999**2
            self.assertTrue((abs(t) - F(1, 2)) ** 2 < lo < hi < (abs(t) + F(1, 2)) ** 2)
        self.assertEqual(len(seen), 38)


@unittest.skipUnless(os.getenv("R22_INPUTS"), "set R22_INPUTS to the pinned release")
class PublishedChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.host, cls.metal, cls.n, cls.v = m.raw_design(
            Path(os.environ["R22_INPUTS"])
        )
        cls.t = m.extract(cls.v, cls.host)

    def test_independent_pivots_and_cell_bounds(self):
        # Obtain each row magnitude from three different-host edges, using
        # exact half-ulp binary32 rounding intervals rather than relative error.
        def interval(v):
            a = np.float32(abs(v))
            below = float(np.nextafter(a, np.float32(0)))
            h = float(np.nextafter(a, np.float32(np.inf)))
            return (float(a) + below) / 2, (float(a) + h) / 2

        for i, h in enumerate(self.host):
            j, k = [a for a in (0, 259, 274) if h != self.host[a]][:2]
            self.assertEqual(len({h, self.host[j], self.host[k]}), 3)
            a, b = interval(self.v[i, j])
            d, e = interval(self.v[i, k])
            f, g = interval(self.v[j, k])
            lo = np.sqrt(a * d / g) * 100000 / m.SCALE
            hi = np.sqrt(b * e / f) * 100000 / m.SCALE
            self.assertLess(hi - lo, 0.0065)
            self.assertEqual(np.ceil(lo - 1e-8), abs(self.t[i]))
            self.assertEqual(np.floor(hi + 1e-8), abs(self.t[i]))
        for triple in [(0, 259, 274), (259, 274, 0), (2006, 0, 1200)]:
            np.testing.assert_array_equal(m.extract(self.v, self.host, triple), self.t)

    def test_grid_is_not_identified_without_assumptions(self):
        m.controls(self.v, self.host, self.n, self.t)
        delta = m.offsets(self.n, self.t)
        self.assertEqual(m.mismatches(self.v, self.host, -delta, m.SCALE**2), 0)
        self.assertEqual(
            m.mismatches(self.v, self.host, m.offsets(self.n, -self.t), m.SCALE**2), 4
        )

    def test_cross_cells_and_sparse_denominator(self):
        rows = m.certify(self.v, self.host, self.metal, self.n, self.t)
        self.assertEqual(
            m.c.packed(m.HEADER, rows), (m.c.HERE / "loadings.csv").read_text()
        )
        delta = m.offsets(self.n, self.t)
        errors = []
        for i in range(len(self.v)):
            mask = self.host[:i] != self.host[i]
            pred = np.float32(delta[:i] * m.SCALE * (m.SCALE * delta[i]))
            np.testing.assert_array_equal(pred[mask], self.v[i, :i][mask])
            simple = np.float32((self.t[:i] * self.t[i]) * (m.SCALE / 100000) ** 2)
            errors.extend(
                (j, i) for j in np.flatnonzero(mask & (simple != self.v[i, :i]))
            )
        self.assertEqual(errors, [(24, 1543), (647, 1543), (789, 1543)])

    def test_unseen_cross_entry_mutation(self):
        d = self.v.copy()
        i, j = 4, 2000
        self.assertNotEqual(self.host[i], self.host[j])
        d[i, j] = d[j, i] = np.nextafter(np.float32(d[i, j]), np.float32(0))
        np.testing.assert_array_equal(m.extract(d, self.host), self.t)
        with self.assertRaisesRegex(ValueError, "cross-host mismatch"):
            m.certify(d, self.host, self.metal, self.n, self.t)
        d[i, j] = self.v[i, j]
        with self.assertRaisesRegex(ValueError, "asymmetric"):
            m.certify(d, self.host, self.metal, self.n, self.t)

    def test_same_host_is_outside_claim(self):
        d = self.v.copy()
        d[:3, :3] = np.eye(3)
        self.assertEqual(len(set(self.host[:3])), 1)
        np.testing.assert_array_equal(m.extract(d, self.host), self.t)
        self.assertEqual(
            m.mismatches(d, self.host, m.offsets(self.n, self.t), m.SCALE**2), 0
        )
        with self.assertRaisesRegex(ValueError, "three hosts"):
            m.extract(d, self.host, (0, 1, 2))

    def test_replay_rejects_altered_table(self):
        rows = m.certify(self.v, self.host, self.metal, self.n, self.t)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            m.stage(root, rows, False)
            (root / "data" / "mode.csv").write_text("truncated")
            with self.assertRaisesRegex(ValueError, "changed mode table"):
                m.stage(root, rows, True)


if __name__ == "__main__":
    unittest.main()
