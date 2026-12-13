"""Small algebra and input checks. The end-to-end check is run.py --check."""

from pathlib import Path
import tempfile
import unittest

import numpy as np

from reduction import joint_projection, parse_order, read_order, reassign, verify_covariance


HEADER = b"table_index,covariance_index\n"


class Assignment(unittest.TestCase):
    def test_non_involution_on_both_axes_before_selection(self):
        q = parse_order(HEADER + b"0,2\n1,0\n2,1\n3,3\n", [1, 1, 1, 2])
        cov = np.array([[10, 1, 2, 3], [1, 20, 4, 5], [2, 4, 30, 6], [3, 5, 6, 40]])
        mapped = reassign(cov, q)
        # Row 2 is later excised but supplies the covariance for table row 0.
        index = [0, 1, 3]
        np.testing.assert_array_equal(mapped[np.ix_(index, index)],
                                      [[30, 2, 6], [2, 10, 3], [6, 3, 40]])
        np.testing.assert_array_equal(reassign(mapped, np.argsort(q)), cov)
        np.testing.assert_array_equal(reassign(cov, np.arange(4)), cov)

    def test_refuse_wrong_domains_and_header(self):
        for pairs in (b"0,1\n1,1\n", b"0,0\n", b"0,2\n1,0\n", b"1,0\n0,1\n",
                      b"0,-1\n1,0\n", b"0,0,1\n1,1\n"):
            with self.subTest(pairs=pairs), self.assertRaises(ValueError):
                parse_order(HEADER + pairs, [1, 1])
        with self.assertRaisesRegex(ValueError, "zHD"):
            parse_order(HEADER + b"0,1\n1,0\n", [1, 2])
        with self.assertRaisesRegex(ValueError, "columns"):
            parse_order(b"covariance_index,table_index\n0,0\n", [1])

    def test_refuse_unpinned_map_even_if_bijective(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "q.csv"
            path.write_bytes(HEADER + b"0,0\n")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                read_order(path, [{"zHD": "0.001"}])

    def test_refuse_wrong_signed_cell_in_replay(self):
        stored = Path(__file__).parent / "results/mapped_shape_cov.csv"
        cov = np.loadtxt(stored, delimiter=",")
        self.assertEqual(cov.shape, (20, 20))
        cov[2, 1] *= -1
        cov[1, 2] *= -1
        with self.assertRaises(AssertionError):
            verify_covariance(stored, cov)

    def test_signed_cross_uses_both_marginal_estimators(self):
        cov = np.diag([4., 1., 2., 2., 4., 1.])
        cov[:2, 2:5] = [[0.10, -0.05, -0.20], [0.20, 0.10, -0.05]]
        cov[2:5, :2] = cov[:2, 2:5].T
        cal, keep = np.arange(6) < 2, np.isin(np.arange(6), [2, 3, 4])
        x = np.array([[1., 0.], [1., 0.], [0., 1.]])
        cb = np.diag([1., 4.])
        w, joint = joint_projection(cov, cal, keep, x, cb)
        np.testing.assert_allclose(w, [0.2, 0.8])
        np.testing.assert_allclose(joint, [[0.8, 0.125, -0.08], [0.125, 1., 0.], [-0.08, 0., 4.]])
        # Moving observations, masks, design and covariance together is a relabeling.
        q = np.array([4, 0, 5, 3, 1, 2])
        _, relabeled = joint_projection(reassign(cov, q), cal[q], keep[q], x[::-1], cb)
        np.testing.assert_allclose(joint, relabeled, atol=1e-14)
        with self.assertRaises(AssertionError):
            joint_projection(cov, cal, keep, x, cb * 2)
        cov[0, 2] = cov[2, 0] = 50
        with self.assertRaises(np.linalg.LinAlgError):
            joint_projection(cov, cal, keep, x, cb)


if __name__ == "__main__":
    unittest.main()
