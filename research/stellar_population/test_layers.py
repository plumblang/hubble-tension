"""Small independent reductions, boundary cases and pinned design rechecks."""

import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import itertools
import os
from pathlib import Path
import unittest

import numpy as np
from scipy.linalg import cholesky, solve_triangular, qr
from scipy.special import ndtr, ndtri

import influence as cf
import layers as study
from geometric import read_fields, support
from population import population


class TransferTests(unittest.TestCase):
    def test_strict_layers_with_ties(self):
        field = {
            "a": [1, 1, 2],
            "b": [1, 2, 2],
            "c": [2, 2, 3],
            "d": [3, 3, 4],
            "e": [0, 1, 4],
            "ref": [1, 2, 3],
        }
        hosts = list("abcde")
        layers = list(
            study.patterns({"phi": field}, hosts, width=F(1), anchors=["ref"])
        )
        found = set()
        for layer in layers:
            for n in range(len(layer.optional) + 1):
                for rest in itertools.combinations(layer.optional, n):
                    found.add(frozenset(hosts[j] for j in (*layer.forced, *rest)))
        expected = set()
        for n in range(1, len(hosts) + 1):
            for subset in itertools.combinations(hosts, n):
                cap = min(field[h][-1] for h in field.keys() - set(subset))
                if all(field[h][0] < cap for h in subset):
                    expected.add(frozenset(subset))
        self.assertEqual(found, expected)
        self.assertNotIn(frozenset("c"), found)
        self.assertNotIn(frozenset("d"), found)

    def test_signed_star_choices_are_global(self):
        slopes = [(481, 420), (414, 447), (467, 449)]
        stars = [0, 0, 1]
        contrast = [3, -5, 7]
        weight = [-4, 9, 1]
        q = 8812291
        for mode in ("period", "common", "separate"):
            bounds = (
                slopes
                if mode == "period"
                else [[411 * study.K // 100, 517 * study.K // 100]] * 3
            )
            a, b = study.parts(["a", "b"], stars, contrast, weight, slopes, mode, q)
            choices = list(itertools.product(*bounds))
            possibilities = (
                itertools.product(choices, repeat=2)
                if mode == "separate"
                else zip(choices, choices, strict=True)
            )
            brute = min(
                sum(
                    study.R * s * lcoef - q * t * wcoef
                    for s, t, lcoef, wcoef in zip(
                        left, right, contrast, weight, strict=True
                    )
                )
                for left, right in possibilities
            )
            self.assertEqual((study.R * sum(a) - q * sum(b)), brute * study.U)

    def test_dual_defect_and_residual_independently_block(self):
        f = np.zeros((1, 1), object)
        e = np.zeros((1, 1), object)
        cf.verify_error([1], f, e, 1)
        with self.assertRaises(ValueError):
            cf.verify_error([1], f + F(1, 10**18), e, 1)
        with self.assertRaises(ValueError):
            cf.verify_error([1], f, e + 1, 10**20)
        with self.assertRaises(ValueError):
            cf.integral(np.array([2**-65]), 64)

    def test_masses_outside_table_are_rejected(self):
        for p in (-1, 2):
            with self.assertRaises(ValueError):
                list(study.coefficients([p]))

    def test_calibration_slope_is_not_reused_for_fresh_targets(self):
        num, den = study.parts(
            ["N7250", "N4424"], [0, 1], [-1, 2], [4, -3], [(0, 1)] * 2, "fresh", 0
        )
        self.assertEqual(F(num[0], study.DEN), F("4.11") * F(study.ROUNDED[5], study.U))
        self.assertEqual(num[1], 0)
        self.assertEqual(F(den[0], study.DEN), F("5.17") * 4 / cf.GRID)
        self.assertEqual(F(den[1], study.DEN), F("4.11") * (-3) / cf.GRID)


@unittest.skipUnless(
    all(os.getenv(s) for s in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")),
    "pinned inputs required",
)
class RealTransferTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        b, pp, src = [
            Path(os.environ[s]) for s in ("R22_INPUTS", "PP_INPUTS", "PLUMB_SOURCE")
        ]
        cls.x, cls.v, _ = cf.system(b)
        cls.hosts, cls.directions = cf.directions(pp, src)
        cls.fields = read_fields(pp)
        cls.cases = cf.reductions(pp, src)[0]
        cls.names = population(b)[0]
        cls.z = cf.certified(cls.x, cls.v, cls.directions)
        cls.slopes = list(study.coefficients(cls.x[: cf.STARS, 41]))

    def test_every_star_against_independent_decimal_mass(self):
        with localcontext() as ctx:
            ctx.prec = 55
            for period, endpoints in zip(
                self.x[: cf.STARS, 41], self.slopes, strict=True
            ):
                mass = D(10) ** (D("0.7705") + D("0.2754") * D(float(period)))
                j = int(mass) - 5
                for table, k in zip(
                    (study.SECOND, study.THIRD), endpoints, strict=True
                ):
                    value = (
                        table[j] + 65 + (mass - int(mass)) * (table[j + 1] - table[j])
                    ) / 100
                    self.assertLess(abs(value - D(k) / study.K), D("1e-14"))

    def test_each_dual_against_qr(self):
        lower = cholesky(self.v, lower=True)
        a = solve_triangular(lower, self.x, lower=True)
        basis, upper = qr(a, mode="economic")
        dual = solve_triangular(upper.T, np.array(self.directions, float).T, lower=True)
        weights = solve_triangular(lower.T, basis @ dual)
        np.testing.assert_allclose(
            weights[: cf.STARS, :].T, np.array(self.z) / cf.GRID, atol=2e-13, rtol=0
        )

    def test_layer_coverage_against_target_subsets(self):
        reference = support(self.fields, self.cases)
        panel = [self.hosts.index(h) for h in study.PANEL]
        matches = set()
        for layer in study.patterns(self.fields, self.hosts):
            group = sorted(set(panel) & set(layer.optional))
            for n in range(len(group) + 1):
                for free in itertools.combinations(group, n):
                    active = set(layer.forced + free)
                    matches.add("".join(str(int(i in active)) for i in panel))
        self.assertEqual(set(reference), matches)
        self.assertEqual(len(matches), 352)

    def test_all_twenty_bound_pairs(self):
        data = study.tables(self.hosts, self.fields, self.names, self.slopes, self.z)
        self.assertEqual(data["ratios"], (study.HERE / "ratios.csv").read_text())
        rows = list(csv.DictReader(data["margins"].splitlines()))
        self.assertEqual(len(rows), 1930)
        for row in rows:
            self.assertGreater(F(row["c_min"]), F(".038"))
            for k in study.MODES:
                self.assertGreater(
                    F(row[k + "_l"]), F(row[k + "_c"]) * F(row[k + "_q"])
                )
        for row in csv.DictReader(data["witnesses"].splitlines()):
            self.assertLess(F(row["l_hi"]), F(row["c_lo"]) * F(row["q_hi"]))

    def test_rank_bound_rejects_moved_column(self):
        with self.assertRaises(AssertionError):
            cf.scales(self.x[:, ::-1], self.v)

    def test_bias_overlap_and_noise_thresholds(self):
        x = self.x
        hosts = self.hosts
        field = self.fields["potential_0_4"]
        cap = min(field[a][-1] for a in study.ANCHORS)
        responding = {h for h in hosts if field[h][0] < cap}
        self.assertEqual(len(responding), 32)
        w = np.array([float(self.cases["q00"][h]) for h in hosts] + [0] * 8)
        # Solve the GLS projection directly for the maximizing binary layer.
        slopes = np.where(np.array(self.z[2]) >= 0, 5.17, 4.11)
        s = np.zeros(len(x))
        s[: cf.STARS] = np.where(np.isin(self.names, list(responding)), slopes, 0)
        a = np.linalg.solve(self.v, x)
        cal = w @ np.linalg.solve(a.T @ x, a.T @ s)
        self.assertLess(4.61591115, cal)
        self.assertLess(cal, 4.61591116)
        # Reconstruct the second saturation example in published order.
        nominal = np.array(
            [float(self.cases["positional"][h]) for h in hosts] + [0] * 8
        )
        influence = a @ np.linalg.solve(x.T @ a, nominal)
        enabled = np.isin(self.names, list(responding))
        coef = influence[: cf.STARS][enabled]
        correction = np.sum(np.maximum(5.17 * coef, 4.11 * coef))
        self.assertLess(4.74158880, correction)
        self.assertLess(correction, 4.74158881)
        self.assertAlmostEqual(coef.sum(), 0.901507155155, places=11)
        step = 0.0146 * 4.11 / cal
        self.assertLess(step, 4 * 0.00325)
        signs = np.r_[np.ones(9), -np.ones(2)]
        rival = np.full(11, step / 2)
        effect = np.r_[np.full(9, step), 0, 0]
        np.testing.assert_allclose(
            rival + signs * step / 4, effect - signs * step / 4, atol=1e-14
        )
        floor = 0.01424 * 0.8858657
        c = np.r_[np.array(study.ROUNDED) / study.U, -0.5, -0.5]
        for sd, scale in [
            (0.00019950, np.linalg.norm(c)),
            (0.00007968, np.linalg.norm(c, ord=1)),
        ]:
            self.assertGreater(ndtr((floor - 0.012) / (sd * scale) - ndtri(0.995)), 0.9)
        for sd, scale in [(0.00033157, (1 / 9 + 1 / 2) ** 0.5), (0.00012960, 2)]:
            self.assertLess(ndtr((step - 0.012) / (sd * scale) - ndtri(0.995)), 0.9)


if __name__ == "__main__":
    unittest.main()
