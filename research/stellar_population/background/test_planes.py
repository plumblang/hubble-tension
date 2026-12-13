"""Independently check the two tangent planes and reject changed shape inputs."""

import os
from pathlib import Path
import re
import shutil
import tempfile
import unittest

import numpy as np
from verify_background import F, HERE, VALUES, binds, LOCK, TEMPLATE, rows, verify_bins


def read_value(src, key):
    return float(re.search(rf"^def {key} = ([-.0-9]+)$", src, re.M)[1])


class Planes(unittest.TestCase):
    def test_exact_inputs(self):
        binds(HERE / "plumb.lock", LOCK)
        binds(HERE / "point.plumb.in", TEMPLATE)
        for group, (_, floor, point) in VALUES.items():
            self.assertTrue(0 < F(point) - F(floor) < F("8e-8"), group)

    def test_expansion(self):
        # Independent factorization of the CMB projection, numerical GL8 nodes and complex-step derivative.
        t, w = np.polynomial.legendre.leggauss(8)
        cmb = np.array(
            [
                [6.6209942e-12, 1.24442058e-10, -1.19287532e-9],
                [1.24442058e-10, 2.13441666e-8, -9.40008323e-8],
                [-1.19287532e-9, -9.40008323e-8, 1.48841714e-6],
            ]
        )
        inv = np.linalg.inv(
            np.array(
                [[0.002994150913, -0.03771310251, 0.010601193032], [0, 1, 0], [0, 0, 1]]
            )
        )
        centre = (
            np.array([0.672512, 0.02223208, 0.14207901])
            + inv @ np.array([0.01041027 - 0.0104102693761, 0, 0])
        )[[0, 2]]
        L = (inv @ np.linalg.cholesky(cmb))[[0, 2]]
        for tag in ("positional", "mapped"):
            module = (HERE / (tag + ".plumb")).read_text()
            bins = rows(HERE / "data" / (tag + "_bins.csv"))

            def get(name):
                return read_value(module, name)

            x = np.array([get("h"), get("m")])
            y = np.array([float(i["mag"]) for i in bins])
            marks = [
                F(i)
                for i in module.split("def w =", 1)[1]
                .split("[", 1)[1]
                .split("]", 1)[0]
                .split(",")
            ]
            self.assertEqual(sum(marks), -1)
            self.assertLess(sum(map(abs, marks)), F("1.8"))
            weights = np.array(marks, float)
            z = np.array([float(i["z"]) for i in bins])
            kernel = (1 + z[:, None] * ((1 + t) / 2)) ** 3 - 1

            def objective(p):
                d = (p[0] ** 2 + (p[1] + 0.000644024489375075) * kernel) ** (-0.5)
                return weights @ (
                    25 + 5 * np.log10(2997.92458 * z * (1 + z) * (d @ w) / 2) - y
                )

            gradients = np.array(
                [
                    np.imag(objective(x + 1j * 1e-20 * step)) / 1e-20
                    for step in np.eye(2)
                ]
            )
            slopes = np.array([get("slope_h"), get("slope_bc")])
            np.testing.assert_allclose(slopes, gradients, rtol=0, atol=1e-7)
            u = np.linalg.lstsq(L, x - centre, rcond=None)[0]
            self.assertLess(u @ u, 9)
            bound = (
                get("plane")
                - slopes @ (x - centre)
                + 0.0005 * (9 + u @ u)
                + 3 * np.linalg.norm(slopes @ L - 0.001 * u)
                + 0.044e-7
            )
            self.assertLess(bound, get("upper"))
            if tag == "mapped" or os.getenv("PLUMB_SOURCE"):
                path = (
                    HERE / "data/mapped.csv"
                    if tag == "mapped"
                    else Path(os.environ["PLUMB_SOURCE"])
                    / "std/data/pantheon_disjoint_cov.csv"
                )
                cov = np.loadtxt(path, delimiter=",")
                self.assertTrue(np.array_equal(cov, cov.T))
                np.linalg.cholesky(cov)
                plane = objective(x) + np.sqrt(40 * (weights @ cov @ weights))
                self.assertLess(plane, get("plane"))
                self.assertLess(get("plane") - plane, 2e-9)

    @unittest.skipUnless(
        os.getenv("PLUMB_SOURCE"), "requires the pinned standard library"
    )
    def test_axis_and_value_attachment(self):
        with tempfile.TemporaryDirectory() as temp:
            d = Path(temp) / "data"
            d.mkdir()
            for name in ("pantheon_disjoint_axes.json", "pantheon_disjoint_means.json"):
                shutil.copyfile(
                    Path(os.environ["PLUMB_SOURCE"]) / "std" / "data" / name, d / name
                )
            verify_bins(d.parent, "positional")
            table = d / "pantheon_disjoint_means.json"
            table.write_text(
                table.read_text().replace("14.7383242138", "14.7383242139")
            )
            with self.assertRaisesRegex(ValueError, "shape values"):
                verify_bins(d.parent, "positional")


if __name__ == "__main__":
    unittest.main()
