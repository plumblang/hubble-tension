"""Independent checks of the synthetic selection accelerator."""

import itertools
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

from selection import (
    bits,
    compile_engine,
    data,
    field_boxes,
    fixed_positional_tail,
    gains,
    intercept_penalty,
    native,
    step,
)
from patterns import families
from fractions import Fraction


INPUTS = os.environ.get("PP_INPUTS")
SOURCE = os.environ.get("PLUMB_SOURCE")


def brute_gain(cfg, mask, y):
    answer = []
    perms = {
        tuple(group): np.array(list(itertools.permutations(group)))
        for group in cfg["simple"]
    }
    for j in range(5):
        a = cfg["target"] / (cfg["weights"][j] @ mask)
        if a > cfg["cap"]:
            answer.append(-np.inf)
            continue
        z = mask @ cfg["projected"][j]
        b = z @ y
        if j:
            for group in cfg["simple"]:
                g = np.array(group)
                b += np.min((z[g] * y[perms[tuple(group)]]).sum(axis=1)) - z[g] @ y[g]
        answer.append(2 * a * b - a * a * (mask @ cfg["quadratic"][j] @ mask))
    return np.array(answer)


class Selection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not INPUTS or not SOURCE:
            raise unittest.SkipTest("set PP_INPUTS and PLUMB_SOURCE for pinned data")
        cls.cfg = data(Path(INPUTS), Path(SOURCE))

    def test_development_targets_and_fixed_intercept(self):
        c = self.cfg
        self.assertAlmostEqual(c["target"], 0.069915679206551, places=12)
        self.assertAlmostEqual(
            gains(c, c["m17"], c["observed"]).min(), 3.086343371059, places=8
        )
        self.assertAlmostEqual(
            gains(c, c["m12"], c["observed"])[0], 6.907179178106, places=8
        )
        mean, var, weak, benchmark, difference = intercept_penalty(c)
        self.assertAlmostEqual(mean, -19.24888454008357, places=11)
        self.assertAlmostEqual(var, 0.0009063526713517931, places=15)
        self.assertAlmostEqual(difference, 8.748652233683, places=8)
        self.assertAlmostEqual(
            difference - c["thresholds"][1], 4.212715956594, places=7
        )
        self.assertAlmostEqual(
            difference - c["thresholds"][2], 1.841473055577, places=7
        )
        self.assertAlmostEqual(
            fixed_positional_tail(c, c["m17"], c["thresholds"][1], "positional"),
            0.0128496358513,
            places=9,
        )
        self.assertAlmostEqual(
            fixed_positional_tail(c, c["m17"], c["thresholds"][1], "q00"),
            0.0138919134196,
            places=9,
        )
        self.assertLess(step(0.15), 0.7)

    def test_field_counts_and_cap(self):
        c = self.cfg
        one, all_fields = [], []
        for box in families(c["fields"], c["names"], Fraction(1), set()):
            fixed = bits(box.required)
            code = np.array([fixed], dtype=np.uint64)
            for i in box.optional:
                code = np.r_[code, code | np.uint64(1 << i)]
            only17 = code[np.bitwise_count(code) == 17]
            all_fields.append(only17)
            if box.field == "acceleration_1_4":
                one.append(only17)
        one = np.unique(np.concatenate(one))
        all_fields = np.unique(np.concatenate(all_fields))
        self.assertEqual(len(one), 95_243)
        self.assertEqual(len(all_fields), 173_217)
        self.assertTrue(np.isin(one, all_fields).all())
        for codes in (one, all_fields):
            for chunk in np.array_split(codes, 32):
                mask = ((chunk[:, None] >> np.arange(37, dtype=np.uint64)) & 1).astype(
                    float
                )
                self.assertTrue(
                    ((mask @ c["weights"].T) * c["cap"] >= c["target"]).all()
                )

    def test_native_against_explicit_permutations_on_subsets(self):
        c = self.cfg
        all_boxes = field_boxes(c)
        self.assertGreater(len(all_boxes), 0)
        rng = np.random.default_rng(7465685)
        chosen = [
            (bits(np.flatnonzero(c["m17"])), 1),
            (bits(np.flatnonzero(c["m12"])), 0),
        ]
        for row in all_boxes[rng.choice(len(all_boxes), 62, replace=False)]:
            fixed, optional, field = map(int, row)
            members = [i for i in range(37) if optional & (1 << i)]
            code = fixed | bits(i for i in members if rng.integers(2))
            if code:
                chosen.append((code, field))
        chosen = list(dict.fromkeys(chosen))
        singleton = np.array(
            [(code, 0, field) for code, field in chosen], dtype=np.uint64
        )
        normal = rng.standard_normal((16, 77))
        draw = np.vstack(
            (
                normal[:8] @ np.linalg.cholesky(c["covs"][0]).T,
                normal[8:] @ np.linalg.cholesky(c["covs"][1]).T,
            )
        )
        expected = np.zeros((len(draw), 8), dtype=np.uint8)
        for k, y in enumerate(draw):
            scored = []
            for code, field in chosen:
                mask = ((code >> np.arange(37)) & 1).astype(float)
                gain = brute_gain(c, mask, y)
                scored.append((code, field, gain))
            m17 = scored[0][2]
            m12 = scored[1][2]
            threshold, pos17, pos12 = c["thresholds"]
            expected[k] = [
                m17.min() >= threshold,
                any(
                    field and code.bit_count() == 17 and a.min() >= threshold
                    for code, field, a in scored
                ),
                any(
                    code.bit_count() == 17 and a.min() >= threshold
                    for code, field, a in scored
                ),
                any(a.min() >= threshold for code, field, a in scored),
                m17[0] >= pos17,
                any(a[0] >= pos17 for code, field, a in scored),
                m12[0] >= pos12,
                any(a[0] >= pos12 for code, field, a in scored),
            ]
        with tempfile.TemporaryDirectory() as temp:
            actual = native(c, singleton, draw, compile_engine(temp))
        np.testing.assert_array_equal(actual, expected)

    def test_full_search_against_flat_mask_sweep_on_eight_draws(self):
        c = self.cfg
        boxes = field_boxes(c)
        all_codes, one_field = [], []
        for fixed, optional, field in boxes:
            code = np.array([fixed], dtype=np.uint64)
            for i in range(37):
                if optional & np.uint64(1 << i):
                    code = np.r_[code, code | np.uint64(1 << i)]
            all_codes.append(code)
            if field:
                one_field.append(code)
        all_codes = np.unique(np.concatenate(all_codes))
        one_field = np.unique(np.concatenate(one_field))
        self.assertEqual(len(all_codes), 1_771_949)
        draw = []
        for tag, seed in ((0, 82749315), (1, 82749316)):
            z = np.random.Generator(np.random.PCG64(seed)).standard_normal((4, 77))
            draw.append(z @ np.linalg.cholesky(c["covs"][tag]).T)
        draw = np.vstack(draw)
        expected = np.zeros((len(draw), 8), dtype=np.uint8)
        for i, y in enumerate(draw):
            expected[i, 0] = gains(c, c["m17"], y).min() >= c["thresholds"][0]
            expected[i, 4] = gains(c, c["m17"], y)[0] >= c["thresholds"][1]
            expected[i, 6] = gains(c, c["m12"], y)[0] >= c["thresholds"][2]
        for chunk in np.array_split(all_codes, 217):
            mask = ((chunk[:, None] >> np.arange(37, dtype=np.uint64)) & 1).astype(
                float
            )
            a = c["target"] / (mask @ c["weights"][0])
            q = ((mask @ c["quadratic"][0]) * mask).sum(axis=1)
            pos = (
                2 * a[:, None] * ((mask @ c["projected"][0]) @ draw.T)
                - (a * a * q)[:, None]
            )
            pos[a > c["cap"]] = -np.inf
            expected[:, 5] |= (pos >= c["thresholds"][1]).any(axis=0)
            expected[:, 7] |= (pos >= c["thresholds"][2]).any(axis=0)
            for k, y in enumerate(draw):
                active = pos[:, k] >= c["thresholds"][0]
                m, code = mask[active], chunk[active]
                for j in range(1, 5):
                    if not len(code):
                        break
                    a = c["target"] / (m @ c["weights"][j])
                    z = m @ c["projected"][j]
                    b = z @ y
                    for group in c["simple"]:
                        b += (
                            np.sort(z[:, group], axis=1)[:, ::-1] @ np.sort(y[group])
                            - z[:, group] @ y[group]
                        )
                    q = ((m @ c["quadratic"][j]) * m).sum(axis=1)
                    keep = (a <= c["cap"]) & (
                        2 * a * b - a * a * q >= c["thresholds"][0]
                    )
                    m, code = m[keep], code[keep]
                if len(code):
                    expected[k, 3] = 1
                    seventeen = code[np.bitwise_count(code) == 17]
                    expected[k, 2] |= bool(len(seventeen))
                    expected[k, 1] |= bool(np.isin(seventeen, one_field).any())
        with tempfile.TemporaryDirectory() as temp:
            actual = native(c, boxes, draw, compile_engine(temp))
        np.testing.assert_array_equal(actual, expected)


if __name__ == "__main__":
    unittest.main()
