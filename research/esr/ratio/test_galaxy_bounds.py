"""Control cases for rate-response bounds and a linear program independent of the recurrence."""

import unittest
from itertools import product
from types import SimpleNamespace

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, diags, vstack

from galaxy_bounds import POS, Chain, links, matrix, response
from galaxy_proof import D, fold
from test_study import OUT, item, table


class Response(unittest.TestCase):
    def test_support(self):
        x = np.array([0.55, 0.62, 0.7, 0.89, 1.25, 1.47, 1.5])
        j = np.rint(POS * x).astype(int)
        h = Chain(j, 0.7)
        k = 2
        for c in (np.arange(7) - 3, [1, -1, 0, 0, 3, -2, 5], [-1, 2, -3, 4, -5, 6, -7]):
            c = np.array(c)
            hi, r = h.maximize(c)
            self.assertAlmostEqual(r @ c, hi, places=13)
            adj = (1 + x[:-1]) / (1 + x[1:])
            curves = [
                np.r_[1, np.cumprod(adj**v)] for v in product([0, 2], repeat=len(adj))
            ]
            self.assertAlmostEqual(hi, max(v @ c / v[k] for v in curves), places=13)
            terms = fold(
                {int(t) + POS: int(b) * D for t, b in zip(j, c, strict=True)},
                17 * POS // 10,
            )
            self.assertAlmostEqual(hi, float(sum(terms)), places=13)

    def test_overlap_linear_program(self):
        kernels = response(OUT)
        for L in links(SimpleNamespace(out=OUT)):
            if L.name not in ("dr16", "dr1", "elgproxy"):
                continue
            j, m = matrix(kernels, L, "radial", "path")
            n = len(j)
            a = ((j[:-1] + POS) / (j[1:] + POS)) ** 2
            mat = vstack(
                [
                    diags([-np.ones(n - 1), np.ones(n - 1)], [0, 1], shape=(n - 1, n)),
                    diags([a, -np.ones(n - 1)], [0, 1], shape=(n - 1, n)),
                ]
            )
            lo, hi = np.searchsorted(j, POS * np.array([0.7, 1.5]))
            C = np.zeros((2, n))
            C[0, lo] = 1
            C[1] = m[1] - L.observed * m[0]
            line = item(
                "galaxy_bounds",
                link=L.name,
                mode="radial",
                kernel="path",
                regime="central",
            )
            for sign, k in ((1, "lo"), (-1, "hi")):
                obj = np.zeros(n)
                obj[hi] = sign
                fit = linprog(
                    obj,
                    mat,
                    np.zeros(mat.shape[0]),
                    csr_matrix(C),
                    np.array([1, 0]),
                    options={"primal_feasibility_tolerance": 1.0e-9},
                )
                self.assertTrue(fit.success)
                self.assertAlmostEqual(
                    fit.fun * sign, float(line["target_" + k]), places=7
                )

    def test_enclosure_and_catalogue(self):
        self.assertEqual(len(table("galaxy_bounds")), 280)
        self.assertEqual(len(table("galaxy_checks")), 580)
        for r in table("galaxy_floor"):
            self.assertLess(float(r["measured"]), 0.94)
            self.assertLess(1.28, float(r["padded_narrowest"]))
            self.assertGreater(1.4, float(r["padded_widest"]))
        fitted = table("galaxy_projection")
        self.assertEqual(len(fitted), 373 * 11)
        for r in fitted:
            if r["mode"] == "point":
                self.assertAlmostEqual(float(r["floor_ratio"]), 1)
                self.assertAlmostEqual(float(r["floor_width"]), 1.339983066)
        self.assertEqual(len(table("galaxy_shifts")), 373 * 17)
