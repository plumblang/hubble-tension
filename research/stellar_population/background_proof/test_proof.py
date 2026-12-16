from copy import deepcopy
import os
from pathlib import Path
import tempfile
import unittest

from flint import ctx

from instantiate import concrete
import point as pt


@unittest.skipUnless(
    os.getenv("PLUMB_SOURCE"), "requires the pinned Plumb source directory"
)
class ProofInputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        ctx.prec = 192
        cls.std = Path(os.environ["PLUMB_SOURCE"]) / "std"
        cls.shape = pt.shape(cls.std, "positional")
        cls.center, cls.V = pt.acoustic(cls.std)
        cls.nu = pt.neutrino()

    def test_finite_bound_and_witness(self):
        top, floor = pt.test_point(self.shape, self.center, self.V, self.nu)
        self.assertLess(top, pt.R("-19.38432004"))
        self.assertGreater(floor, pt.R("0.04511842"))
        self.assertLess(floor, pt.R("0.0451184949"))
        self.assertGreater(floor, pt.R("0.04502016"))
        self.assertGreater(floor, pt.R("0.04510172"))
        for score, limit in zip(
            pt.witness(self.shape, self.nu), (9, 40, 9), strict=True
        ):
            self.assertLess(score, limit)

    def test_sign_and_reordering(self):
        s = deepcopy(self.shape)
        s.w = [str(-pt.Fraction(w)) for w in s.w]
        with self.assertRaisesRegex(ValueError, "signed shape"):
            s.validate()
        s = deepcopy(self.shape)
        s.w[0], s.w[1] = s.w[1], s.w[0]
        s.validate()
        with self.assertRaisesRegex(ValueError, "plane|slope"):
            pt.test_point(s, self.center, self.V, self.nu)

    def test_covariance(self):
        s = deepcopy(self.shape)
        s.covariance[0][1] = "0"
        with self.assertRaisesRegex(ValueError, "symmetry"):
            s.validate()
        s = deepcopy(self.shape)
        s.covariance[0][0] = "0"
        with self.assertRaisesRegex(ValueError, "positive definite"):
            s.validate()

    def test_no_zero_node_weight(self):
        s = deepcopy(self.shape)
        s.weights[2] = "0"
        with self.assertRaisesRegex(ValueError, "quadrature"):
            s.validate()

    def test_missing_or_wrong_library(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                pt.shape(Path(tmp), "positional")
        with self.assertRaisesRegex(ValueError, "changed lock"):
            pt.shape(self.std, "mapped")

    def test_binding_uses_covariance(self):
        s = deepcopy(self.shape)
        original = concrete(s)
        s.covariance[0][0] = "0.0001"
        self.assertNotEqual(original, concrete(s))
        s.y[0] = "bad"
        with self.assertRaisesRegex(ValueError, "nondecimal"):
            concrete(s)
