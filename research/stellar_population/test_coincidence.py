"""Exercise the individual-star restrictions and check the extrema independently."""

from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy import linalg
from scipy.optimize import linprog

import coincidence as c


def qr_coefficients(r22, pp, source, full):
    x, v, _ = c.system(r22)
    hosts, directions = c.directions(pp, source)
    lower = linalg.cholesky(v, lower=True)
    q, r = linalg.qr(linalg.solve_triangular(lower, x, lower=True), mode="economic")
    d = np.asarray(directions[1:], float).T
    dual = q @ linalg.solve_triangular(r.T, d, lower=True)
    gain = linalg.solve_triangular(lower.T, dual)[: c.STARS]
    membership = np.array([full.rows[i][0] for i in range(c.STARS)])
    np.testing.assert_array_equal(
        np.array(hosts)[x[: c.STARS, :37].argmax(axis=1)], membership
    )
    result = {}
    for key, vec in zip(c.NAMES, gain.T, strict=True):
        high = np.maximum(4.11 * vec, 5.17 * vec)
        result[key] = {h: F(float(high[membership == h].sum())) for h in hosts}
    return result


def height(design, data, width, objective, needed):
    # Solve in the other direction with a variable H, one extra column,
    # and the old magnitude requirement imposed as an equality.
    p = c.program(design, data, width, F("0.1"))
    mat = np.zeros((len(p.rows), len(p.names) + 1))
    for k, (row, b) in enumerate(zip(p.rows, p.bounds, strict=True)):
        for j, v in row.items():
            mat[k, j] = float(v)
        mat[k, -1] = -float(b) * 10
    target = [
        float(objective.get(k[2:], 0)) if k.startswith("g_") else 0 for k in p.names
    ] + [0]
    res = linprog(
        [0] * len(p.names) + [1],
        A_ub=mat,
        b_ub=np.zeros(len(mat)),
        A_eq=[target],
        b_eq=[float(needed)],
        bounds=np.array([*p.limits, (0, 0.2)], float),
        method="highs-ipm",
        options={
            "primal_feasibility_tolerance": 1e-10,
            "dual_feasibility_tolerance": 1e-10,
            "ipm_optimality_tolerance": 1e-12,
        },
    )
    if res.status == 2:
        return np.inf
    if not res.success:
        raise ValueError(res.message)
    return res.fun


class AlgebraTests(unittest.TestCase):
    def test_dual_with_signed_bounds(self):
        p = c.Program(
            ("g_x", "g_y"),
            ((F(0), F(1)), (F(0), F(1))),
            [{0: F(3), 1: F(2)}],
            [F(2)],
            F(0),
        )
        got = p.upper({"x": F(7), "y": F(1)})
        self.assertGreaterEqual(got, F(14, 3))
        self.assertLess(got - F(14, 3), F(3, 10**12))

    def test_touching_edges_and_screened_anchor(self):
        data = {h: [2, 2, 2] for h in c.ANCHORS}
        data.update(x=[0, 0, 1], y=[1, 1, 2], z=[2, 2, 3])
        _, off, order = c.field_order(("x", "y", "z", *c.EXTRA), data, F(1))
        self.assertIn("z", off)
        self.assertIn(("y", "x"), order)
        self.assertNotIn(("x", "y"), order)


@unittest.skipUnless(
    all(os.getenv(s) for s in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")),
    "pinned inputs required",
)
class ExactCoordinates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b, pp, source = [
            Path(os.environ[k]) for k in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")
        ]
        cls.designs = {s: c.catalogue(b, s) for s in c.BOTH}
        cls.fields = c.read_fields(pp)
        cls.coef = qr_coefficients(b, pp, source, cls.designs[2662])

    def test_count_all_host_edges(self):
        for size, panel in self.designs.items():
            by_host = {
                h: {z for name, _, _, z in panel.rows.values() if h == name}
                for h in panel.extrema
            }
            pairs = {
                (h, k)
                for h in by_host
                for k in by_host
                if h < k and by_host[h] & by_host[k]
            }
            self.assertEqual(pairs, set(panel.pairs))
            self.assertIn(("N3583", "N4258"), pairs)
            self.assertEqual(len(pairs), 4 if size == 1027 else 38)
            self.assertLessEqual(max(abs(v) for v in panel.rows[1173][1:]), 2**38)

    def test_height_by_independent_qr_and_variable_amplitude(self):
        for n, panel in enumerate(self.designs.values()):
            for case, needed, keys, width, lo, wit in c.CASES:
                if not wit:
                    continue
                optimum = min(
                    height(panel, data, width, self.coef[keys[0]], needed)
                    for data in self.fields.values()
                )
                with self.subTest(case=case, stars=panel.size):
                    self.assertGreater(optimum, lo[n] / c.SCALE)
                    self.assertLess(optimum, (lo[n] + 1) / c.SCALE)

    def test_each_witness_reconstructs_both_photometric_means(self):
        for n, panel in enumerate(self.designs.values()):
            for case, needed, keys, width, lo, wit in c.CASES:
                if not wit:
                    continue
                hmax = F(lo[n] + 1, c.SCALE)
                field = self.fields[wit[n]]
                p = c.program(panel, field, width, hmax)
                x, shift = p.point(self.coef[keys[0]])
                self.assertGreater(shift, F(needed))
                locations, curves = c.realize(panel, field, width, hmax, x)
                for h, _, _, m in panel.rows.values():
                    base = x["a"] + x["b"] * F(m, 1 << c.BITS)
                    g = x["g_" + h]
                    d = x["d_" + h] / 2
                    f = (curves[m] - base) / 2
                    k = (curves[m] - 2 * d) / g if g else c.LOW
                    self.assertEqual(k * g + d - f, base - d + f)
                    self.assertLessEqual(abs(d), c.BIAS)
                    self.assertLessEqual(abs(f), hmax)
                    self.assertTrue(c.LOW <= k <= c.HIGH)
                self.assertTrue(
                    all(
                        locations[k] < locations[j]
                        for k in panel.names
                        for j in panel.names
                        if x["g_" + k] > x["g_" + j]
                    )
                )

    def test_summary_and_mutation(self):
        table, rows = c.summaries(self.designs, self.fields, self.coef)
        self.assertEqual(table, (c.HERE / "coincidence.csv").read_text())
        self.assertEqual(len({r[0] for r in rows}), 270)
        self.assertTrue(all(F(v) < F(needed) for _, _, _, needed, v in rows))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            c.stage(root, self.designs[2662], rows, False)
            c.stage(root, self.designs[2662], rows, True)
            f = root / "data/ties.csv"
            f.write_text(f.read_text().replace("r1173,1173", "r1173,1174"))
            with self.assertRaisesRegex(ValueError, "ties"):
                c.stage(root, self.designs[2662], rows, True)

    def test_reject_out_of_range_and_missing_layer(self):
        panel = self.designs[1027]
        with self.assertRaisesRegex(ValueError, "height"):
            c.program(panel, next(iter(self.fields.values())), c.WIDTH, F(21, 100))
        with self.assertRaisesRegex(ValueError, "family"):
            c.summaries(self.designs, dict(list(self.fields.items())[:-1]), self.coef)


if __name__ == "__main__":
    unittest.main()
