"""Independent mask enumeration, projected optimization, feedback and negative controls."""

import csv
from fractions import Fraction as F
import io
from itertools import combinations, product
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.optimize import linprog, minimize

import colour as co


def rows(key):
    root = co.HERE.parent / "stellar_reductions"
    with (root / f"{key}.csv").open() as stream:
        return list(csv.DictReader(stream))


class Contrasts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, _, cls.fields, cls.cases, cls.names, table = co.collect(
            Path(os.environ["PP_INPUTS"]),
            Path(os.environ.get("PLUMB_SOURCE", co.DEFAULT_SOURCE)),
        )
        cls.records = co.hosts(cls.names)
        cls.patterns = co.possible_masks(cls.fields, cls.cases, cls.names)
        cls.masks = np.array([list(map(int, p)) for p in sorted(cls.patterns)])
        cls.c = np.array(co.COEF) / 1e10
        cls.k = np.array([float(r["k"]) for r in cls.records.values()])
        cls.q = np.array([r["q"] for r in cls.records.values()])
        cls.design = np.stack([np.ones(10), cls.k, cls.q], axis=1)
        cls.v = table[-1]

    def test_all_ten_masks(self):
        # Independent sweep at each distinct upper endpoint. Check all
        # 2^10 possible classifications, including a screened NGC 7250.
        found = {}
        for f in self.fields.values():
            cap = min(f[h][2] for h in co.ANCHORS)
            for x in {cap} | {f[h][2] for h in self.names if f[h][2] < cap}:
                fixed = {h for h in self.names if f[h][2] < x}
                possible = [h for h in self.names if f[h][0] < x <= f[h][2]]
                others = {
                    h
                    for h in self.cases["positional"]
                    if h not in self.names and f[h][0] < x
                }
                for bits in product([0, 1], repeat=len(possible)):
                    group = fixed | {
                        h for h, k in zip(possible, bits, strict=True) if k
                    }
                    key = "".join(str(int(h in group)) for h in self.names)
                    high = max(
                        sum(w[h] for h in group | others) for w in self.cases.values()
                    )
                    if high * co.MAXIMUM[0] > co.LIMIT[1]:
                        found[key] = max(found.get(key, 0), high)
                    else:
                        self.assertLess(high * co.MAXIMUM[1], co.LIMIT[0])
        self.assertEqual(found, {key: v[0] for key, v in self.patterns.items()})

    def test_certificates_and_replay_staging(self):
        tables = co.certificate(self.records, self.patterns)
        self.assertEqual(tables[1], (co.HERE / "colour_patterns.csv").read_text())
        self.assertEqual(len(list(csv.DictReader(io.StringIO(tables[1])))), 45)
        co.verify_order(self.fields)
        co.simple(self.records, self.patterns)
        co.verify_power()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "study"
            co.stage(root, tables)
            co.stage(root, tables, True)
            (root / "data/hosts.csv").write_text("swapped")
            with self.assertRaisesRegex(ValueError, "hosts"):
                co.stage(root, tables, True)

    def test_four_host_floors_and_weaker_tip_law(self):
        with (co.HERE / "colour_patterns.csv").open() as stream:
            shifts = {r["id"][1:11]: F(r["t_lo"]) for r in csv.DictReader(stream)}
        floors = co.simple(self.records, self.patterns)
        for (host, control), (nominal, rounded) in floors.items():
            idx = [self.names.index(h) for h in ("N7250", "N4536", host, control)]
            colours = [self.records[self.names[i]]["k"] for i in idx]

            def bound(errors):
                a, b, j, k = [
                    v + F(e, 2000) for v, e in zip(colours, errors, strict=True)
                ]
                ratio = (b - a) / (j - k)
                return min(
                    s
                    * (
                        int(m[idx[0]])
                        - int(m[idx[1]])
                        + ratio * (int(m[idx[2]]) - int(m[idx[3]]))
                    )
                    for m, s in shifts.items()
                )

            self.assertEqual(bound((0,) * 4), nominal)
            self.assertEqual(min(map(bound, product((-1, 1), repeat=4))), rounded)
        self.assertEqual(min(floors, key=floors.get), ("N4038", "N4639"))
        weight = self.patterns["1010101011"][0]
        # A zero tip correction meets the sign condition alone.
        high = co.LIMIT[1] / weight * F(138, 129)
        self.assertLess(high, F(".182621"))

    def test_shared_colour_noise(self):
        error = np.zeros(10)
        error[-1] = 0.010
        true_colour = self.k - error
        # True tip absolute magnitude follows a line in true colour.
        z = 5 - (-0.863) * true_colour - error
        self.assertAlmostEqual(self.c @ z, -0.01863)

    def test_fixed_lower_bound_and_optimum(self):
        # Fit directly from the floating-point responses without the
        # reviewed coefficients or the upper certificate.
        weight = np.array([float(t[0]) for _, t in sorted(self.patterns.items())])
        x = 1.032 ** (1 / weight) - 1
        change = 11.25 * np.log10(1 + x) - 2.5 * np.log10(
            (1 - 0.04663 * (1 + x) ** 8.389) / 0.95337
        )
        effects = self.masks * change[:, None]
        design, v = self.design, self.v
        fit = minimize(
            lambda a: a @ v @ a,
            np.zeros(10),
            jac=lambda a: 2 * v @ a,
            method="SLSQP",
            constraints=[
                dict(type="eq", fun=lambda a: a @ design, jac=lambda a: design.T),
                dict(type="ineq", fun=lambda a: effects @ a - 1, jac=lambda a: effects),
            ],
            options={"ftol": 1.0e-13, "maxiter": 500},
        )
        self.assertTrue(fit.success)
        self.assertAlmostEqual(fit.fun ** (-0.5), 1.274406016, places=7)
        np.testing.assert_allclose(fit.x / fit.x[-1], self.c, atol=5.0e-7, rtol=0)
        np.testing.assert_allclose(design.T @ self.c, 0, atol=1.0e-14, rtol=0)
        self.assertGreater(min(effects @ self.c), 0.2732744)
        self.assertAlmostEqual(np.sqrt(self.c @ v @ self.c), 0.21443277538, places=10)

    def test_fixed_and_refitted_calibration(self):
        # A same-colour and same-membership refit of arbitrary size
        # changes each row but leaves this linear statistic fixed.
        for beta, delta in [(-0.863, 0.042), (-0.880, 0.080), (0.5, -0.4)]:
            extra = 5 + beta * (self.k + delta * self.q)
            np.testing.assert_allclose(self.c @ extra, 0, atol=2.0e-14, rtol=0)
        # Reconstruct the two nonlinear injections using the extra
        # colour digits in Figure 8. The analysis uses printed colours.
        coords = rows("calibration_points")[:10]
        self.assertEqual([r["field"] for r in coords], self.names)
        raw = np.array([float(r["colour"]) for r in coords])
        design = np.stack([np.ones(10), raw, self.q], axis=1)
        for tag, leakage in [("plotted", -0.000530847), ("archive", -0.000577446)]:
            inj = [r for r in rows("colour_transfer") if r["group"] == tag]
            self.assertEqual([r["host"] for r in inj], self.names)
            delta = np.array([float(r["output_change"]) for r in inj])
            b = np.linalg.lstsq(design, delta, rcond=None)[0]
            np.testing.assert_allclose(design @ b, delta, atol=1.0e-8, rtol=0)
            self.assertAlmostEqual(self.c @ delta, leakage, places=8)
            self.assertAlmostEqual(self.c @ delta, self.c @ raw * b[1], places=8)

    def test_second_slope_prevents_uniform_direction(self):
        X = np.column_stack([self.design, self.k * self.q])
        result = linprog(
            np.zeros(10),
            -self.masks,
            -np.ones(45),
            X.T,
            np.zeros(4),
            bounds=(None, None),
        )
        self.assertEqual(result.status, 2)
        self.assertIn("1000000001", self.patterns)
        self.assertIn("0000000001", self.patterns)

    def test_sparsest_contrasts(self):
        candidates = co.minimal(self.records, self.patterns)
        expected = {frozenset([co.TARGET, "N4536", a, b]) for a, b in candidates}
        found = set()
        for size in range(1, 5):
            for idx in combinations(range(10), size):
                result = linprog(
                    np.zeros(size),
                    -self.masks[:, idx],
                    -np.ones(45),
                    self.design[list(idx)].T,
                    np.zeros(3),
                    bounds=(None, None),
                )
                if result.success:
                    found.add(frozenset(self.names[i] for i in idx))
                else:
                    self.assertEqual(result.status, 2)
        self.assertEqual(found, expected)
        self.assertEqual(len(found), 9)

    def test_invalid_assignments(self):
        with self.assertRaisesRegex(ValueError, "contrast retains"):
            co.contrast(self.records, {"N7250": 1, "N4536": -1})
        fields = {k: dict(f) for k, f in self.fields.items()}
        f = fields["potential_0_4"]
        f["N4038"] = f["N4536"]
        with self.assertRaisesRegex(ValueError, "three others"):
            co.verify_order(fields)
        with self.assertRaisesRegex(ValueError, "convex"):
            co.observed(self.records, {}, dict(co.MIX, other=-1), co.AVERAGE, co.SINGLE)
        with self.assertRaisesRegex(ValueError, "inconsistent observation"):
            co.hosts(list(reversed(self.names)))
        with self.assertRaisesRegex(ValueError, "inexact decimal"):
            co.fixed(F(1, 3), 9)


if __name__ == "__main__":
    unittest.main()
