"""Independent endpoint, power and counterexample checks for the mapped primary."""

import csv
from fractions import Fraction as F
import itertools
import os
from pathlib import Path
import re
import tempfile
import unittest

import numpy as np
from scipy.special import ndtr, ndtri

import attachment as a
import geometric as g


class Attachment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raw = Path(os.environ["PP_INPUTS"])
        cls.domains = Path(os.environ["PP_DOMAINS"])
        root = Path(os.environ.get("PLUMB_SOURCE", a.DEFAULT_SOURCE))
        cls.idx, cls.arms = a.assignments(raw, cls.domains)
        cls.fields = a.read_fields(raw)
        cls.data = a.order.load(raw)
        cls.w, _, _ = a.reductions(raw, root)
        cls.table, cls.peak = a.layers(cls.fields, cls.w)
        with cls.domains.open() as stream:
            cls.allowed = [
                set(map(int, r["possible_slots_given_CSP_and_ZSHIFT"].split()))
                for r in csv.DictReader(stream)
            ]

    def test_certified_boxes_cover_the_original_domain(self):
        source = (a.HERE / "attachment_bound.plumb.in").read_text()
        boxes = re.findall(
            r"at M_B in \[(-[.0-9]+), (-[.0-9]+)\] mag, little_h in \[([.0-9]+), ([.0-9]+)\]",
            source,
        )
        self.assertEqual(len(boxes), 8)
        regions = {}
        for box in boxes:
            low, high, left, right = map(F, box)
            self.assertLess(low, high)
            self.assertLess(left, right)
            regions.setdefault((low, high), []).append((left, right))
        end = F(a.MAGNITUDE)
        for (low, high), spans in sorted(regions.items()):
            self.assertEqual(low, end)
            h = F("0.6")
            for left, right in sorted(spans):
                self.assertEqual(left, h)
                h = right
            self.assertEqual(h, F("0.8"))
            end = high
        self.assertEqual(end, F("-19.1"))

    def test_brute_force_each_tied_group(self):
        # Fix the covariance slots and explicitly enumerate every small group
        # of measured magnitudes, even when it interleaves physical hosts.
        slots = np.array(a.order.candidate())[self.idx]
        raw = self.data.rows
        y = np.array(
            [float(raw[i]["m_b_corr"]) - float(raw[i]["CEPH_DIST"]) for i in self.idx]
        )
        v = self.arms["mapped"].covariance
        w = np.linalg.solve(v, np.ones(77))
        self.assertAlmostEqual(1 / w.sum(), float(a.VARIANCE), delta=5e-15)
        w /= w.sum()
        for tag, arm in self.arms.items():
            pos = {key: i for i, key in enumerate(slots)}
            weights = w[[pos[t] for t in arm.slots]]
            self.assertAlmostEqual(weights @ y, float(arm.minimum), places=12)
            self.assertEqual(sorted(slots), sorted(arm.slots))
            lo, hi, n = 0, 0, 1
            for block in self.data.groups():
                ids = [i for i, j in enumerate(self.idx) if j in block]
                if not ids:
                    continue
                choices = []
                for p in itertools.permutations(ids):
                    if tag == "mapped" and list(p) != ids:
                        continue
                    if tag == "survey" and any(
                        slots[k] not in self.allowed[self.idx[j]]
                        for j, k in zip(ids, p, strict=True)
                    ):
                        continue
                    choices.append(w[list(p)] @ y[ids])
                lo += min(choices)
                hi += max(choices)
                n *= len(choices)
            self.assertAlmostEqual(lo, float(arm.minimum), places=12)
            self.assertAlmostEqual(hi, float(arm.maximum), places=12)
            self.assertEqual(n, arm.count)

    def test_inverse_variance_and_cross_block(self):
        # Neither the marginal variance nor the projected shape covariance row
        # depends on how calibrator observations are attached to a fixed slot set.
        source = np.fromfile(
            Path(os.environ["PP_INPUTS"]) / "Pantheon+SH0ES_STAT+SYS.cov", sep=" "
        )[1:].reshape(1701, 1701)
        source = (source + source.T) / 2
        q = np.array(a.order.candidate())
        rows = self.data.rows
        excluded = {
            r["CID"]
            for r in rows
            if r["IS_CALIBRATOR"] == "1" or r["USED_IN_SH0ES_HF"] == "1"
        }
        shape = [
            q[i]
            for i, r in enumerate(rows)
            if r["CID"] not in excluded and float(r["zHD"]) > 0.01
        ]
        self.assertEqual(len(shape), 1298)
        original = None
        for arm in self.arms.values():
            i = arm.slots
            self.assertFalse(set(i) & set(shape))
            v = source[np.ix_(i, i)]
            w = np.linalg.solve(v, np.ones(77))
            w /= w.sum()
            self.assertAlmostEqual(w @ v @ w, float(a.VARIANCE), delta=5e-15)
            cross = w @ source[np.ix_(i, shape)]
            if original is not None:
                np.testing.assert_allclose(cross, original, atol=1e-16, rtol=0)
            original = cross

    def test_all_layers_and_saturating_example(self):
        t = np.array(a.ROUNDED) / sum(a.ROUNDED)
        values = []
        for tag, weight in self.w.items():
            if tag == "positional":
                continue
            for p in g.layer_support(self.fields, {tag: weight}).values():
                values.append(float(p.mass) / (t @ p.bits))
        self.assertEqual(len(values), 4 * 352)
        self.assertLess(max(values), float(a.RATIO))
        self.assertAlmostEqual(max(values), 0.8835388671147317, places=13)
        self.assertEqual(self.peak.label, "010101011")
        for arm in self.arms.values():
            window = self.fields[self.peak.field]
            high = min(
                g.interval(window[h], g.WIDTH)[1]
                for h in (set(a.PANEL) - self.peak.members) | set(g.ANCHORS)
            )
            self.assertTrue(
                all(g.interval(window[h], g.WIDTH)[0] < high for h in self.peak.members)
            )
            self.assertTrue(
                all(
                    g.interval(window[h], g.WIDTH)[1] >= high
                    for h in set(arm.host_weights) - self.peak.members
                )
            )
            self.assertLess(float(arm.shift / self.peak.mass), 11.25 * np.log10(1.15))
            self.assertGreater(
                float(arm.shift) / max(values), float(a.precision(arm.name)[0])
            )

    def test_scope_and_quartet(self):
        for name, arm in self.arms.items():
            a.verify_floor(arm)
            limit = F(a.LIMITS[name])
            floor = (
                float(arm.minimum) - 3 * float(a.VARIANCE) ** 0.5 - float(a.MAGNITUDE)
            )
            self.assertLess(float(limit), floor)
            point = float(a.FIXED["M_B"].split()[0]) + float(arm.shift)
            score = (float(arm.mean) - point) ** 2 / float(a.VARIANCE)
            self.assertLess(score, 9)
            all_on, hidden = a.examples(arm, self.fields)
            self.assertTrue(a.FOUR.isdisjoint(hidden))
            self.assertTrue(a.FOUR.issubset(all_on))
            capacity = (
                11.25 * np.log10(1.15) * float(a.weight(arm.host_weights, hidden))
            )
            if name == "mapped":
                self.assertLess(capacity, float(limit))
            else:
                self.assertGreater(capacity, float(arm.shift))
                self.assertLess(arm.residual(hidden), 96)

    def test_power_and_loss_of_identification(self):
        t = np.array(a.ROUNDED) / sum(a.ROUNDED)
        for tag in a.POINTS:
            signal, diag, arb = a.precision(tag)
            for sigma, scale in [(diag, np.sqrt(t @ t + 0.5)), (arb, 2)]:
                d = (float(signal) - 0.012) / (float(sigma) * scale)
                self.assertGreater(ndtr(d - ndtri(0.995)), 0.90)
        arm = self.arms["continuous"]
        active, _ = a.examples(arm, self.fields)
        step = arm.shift / a.weight(arm.host_weights, active)
        self.assertTrue(F(".00415") < step / 4 < F(".00416"))
        # Centre the means about a common offset. Opposed deterministic errors
        # then make all eleven coordinates identical under both hypotheses.
        for h in (*a.PANEL, *a.CONTROL):
            sign = 1 if h in active else -1
            force = step * int(h in active) - step / 2 - sign * step / 4
            uniform = sign * step / 4
            self.assertEqual(force, uniform)

    def test_bad_domains_and_references(self):
        with tempfile.TemporaryDirectory() as d:
            where = Path(d)
            wrong = where / "domains.csv"
            wrong.write_bytes(self.domains.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "survey constraints"):
                a.restrict(wrong, self.idx, [], [])
            (where / "attachment.csv").write_text("wrong")
            with self.assertRaisesRegex(ValueError, "reviewed"):
                a.verify(where, {"attachment.csv": "unexpected"}, True)


if __name__ == "__main__":
    unittest.main()
