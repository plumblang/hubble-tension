import os
from pathlib import Path
import unittest

import numpy as np

from diagonal import D, cell, curves, grid, permutation, read, upper


class Printing(unittest.TestCase):
    def test_squared_cell_edges(self):
        # The cell endpoints are inclusive. Zero also has a unique square.
        self.assertEqual(grid(D(".1999995"), D(".0000005"), D(".03")), 1000)
        self.assertEqual(grid(D(".2000005"), D(".0000005"), D(".03")), 1000)
        self.assertEqual(grid(D(".200000"), D(".00000001"), D(".04")), 0)
        self.assertIsNone(grid(D(".19990"), D(".0000005"), D(".04")))
        self.assertIsNone(grid(D(".20002"), D(".0000005"), D(".03")))
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            grid(D(".2"), D(".001"), D(".03"))
        with self.assertRaisesRegex(ValueError, "matrix diagonal"):
            cell(".001234567")

    def test_single_redshift_example(self):
        limit = upper(
            D(".246478"), D(".0000005"), D(".1826"), D(".02013417") + D(".02095099")
        )
        self.assertEqual(limit, D(".01369503449375"))


class Attachment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read(Path(os.environ["R22_INPUTS"]), Path(os.environ["PP_INPUTS"]))

    def test_wrong_axes(self):
        order = permutation()
        order[[0, 116]] = order[[116, 0]]
        with self.assertRaisesRegex(ValueError, "changed redshift"):
            curves(self.data, order)
        with self.assertRaisesRegex(ValueError, "missing square"):
            curves(self.data, np.arange(1701))

    def test_no_outcomes(self):
        before = curves(self.data, permutation())
        for r in self.data.rows:
            for column in ("m_b_corr", "CEPH_DIST", "MU_SH0ES"):
                del r[column]
        self.data.photometry[:] = np.nan
        self.data.distances[:] = np.nan
        self.assertEqual(before, curves(self.data, permutation()))
