"""The rule uses spectra only, with distinct host and star perturbations."""

import csv
from fractions import Fraction as F
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np
from scipy.stats import norm

import spectroscopy as sp
from sharp_weights import COUNTS, PERCENT, UNIT


def contrast(w, values):
    return sum(a * b for a, b in zip(w, values, strict=True))


class SpectralTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (sp.c.HERE / "spectral_weights.csv").open() as fh:
            fields = csv.reader(fh)
            header = next(fields)
            if header != sp.HEADER.split():
                raise ValueError("unrecognized table")
            cls.rows = [[label, *map(int, data)] for label, *data in fields]
        cls.dens = tuple(sum(r[j] for r in cls.rows if r[3] == 1) for j in (-2, -1))
        cls.z = [F(r[6], UNIT) for r in cls.rows]
        cls.w = [sp.apply(cls.rows, cls.dens, F(k)) for k in (0, 1)]

    def test_normalization_and_moments(self):
        self.assertEqual(len({r[1] for r in self.rows}), 515)
        for j, w in enumerate(self.w):
            self.assertEqual(sum(w), 0)
            self.assertEqual(sum(map(abs, w)), 2)
            for i in [4, 5]:
                self.assertEqual(contrast(w, [r[i] for r in self.rows]), 0)
            self.assertEqual(contrast(w, self.z), F(2 * j - 1, 25))
            for host, (total, n) in enumerate(zip(PERCENT, COUNTS, strict=True), 1):
                sign = 1 if host <= 9 else -1
                part = [
                    wt * sign
                    for row, wt in zip(self.rows, w, strict=True)
                    if row[2] == host
                ]
                self.assertEqual(len(part), n)
                self.assertEqual(sum(part), F(total, 100))
                self.assertGreaterEqual(min(part), F(total, 2000 * n))
                self.assertLessEqual(max(part), F(1, 20))

    def test_cancels_unknown_zero_point_and_scale(self):
        generator = np.random.default_rng(515)
        for _ in range(13):
            true = [
                z + F(int(x), 1000)
                for z, x in zip(
                    self.z, generator.integers(-15, 16, len(self.z)), strict=True
                )
            ]
            raw = [F(19, 5) + F(7, 10) * z for z in true]
            readings = [contrast(w, raw) for w in self.w]
            mix = sp.mixture(*readings)
            wt = sp.apply(self.rows, self.dens, mix)
            self.assertEqual(contrast(wt, true), 0)
            self.assertEqual(contrast(wt, raw), 0)
            self.assertLess(contrast(wt, wt), F(".27207928") ** 2)
            for perturb in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:
                noisy = [
                    y + F(7, 10000) * s for y, s in zip(readings, perturb, strict=True)
                ]
                w = sp.apply(self.rows, self.dens, sp.mixture(*noisy))
                self.assertLessEqual(abs(contrast(w, true)), F(".001"))

    def test_one_host_contrast_suffices_only_at_common_offsets(self):
        h = [F(r[2] - 5, 400) for r in self.rows]
        self.assertEqual(contrast(self.w[0], h), contrast(self.w[1], h))
        # Different errors within a host can leave one contrast unchanged while moving the other.
        a, b = self.w
        i, j = next(
            (i, j)
            for i in range(len(a))
            for j in range(i)
            if self.rows[i][2] == self.rows[j][2] and a[i] * b[j] != a[j] * b[i]
        )
        dx = [F(0)] * len(a)
        dx[i], dx[j] = a[j] / 4, -a[i] / 4
        self.assertEqual(contrast(a, dx), 0)
        self.assertLess(max(map(abs, dx)), F(".015"))
        self.assertNotEqual(contrast(b, dx), 0)

    def test_alias_with_two_spectral_readings(self):
        for mass in (F("4.61591115"), F("4.61591116")):
            amp = F("4.11") * F(".0146") / mass
            b, gamma = F(".003"), F(".2")
            threshold = (amp - 4 * b) / (2 * gamma)
            self.assertLess(threshold, F(".0025"))
            for error in [F(0), F(".001"), threshold]:
                force, rival = [], []
                zf, zr = [], []
                for row, z in zip(self.rows, self.z, strict=True):
                    sign = row[3]
                    zf.append(z - sign * error / 2)
                    zr.append(z + sign * error / 2)
                    force.append(amp * int(sign > 0) - sign * b + gamma * zf[-1])
                    rival.append(amp / 2 + sign * b + gamma * zr[-1])
                for w in self.w:
                    self.assertEqual(contrast(w, zf) + error, contrast(w, self.z))
                    self.assertEqual(contrast(w, zr) - error, contrast(w, self.z))
                gap = amp - 4 * b - 2 * gamma * error
                self.assertEqual(
                    [x - y for x, y in zip(force, rival, strict=True)],
                    [r[3] * gap / 2 for r in self.rows],
                )
                self.assertEqual(force == rival, error == threshold)

    def test_coverage_with_random_spectra(self):
        sp.check_scales()
        upper = F(".27207928")
        s = float(upper) * 0.0010559
        self.assertLess(4 * norm.sf(0.001 / s), 0.001)
        for spread in [2 * 0.00007613, float(upper) * 0.00055962]:
            self.assertGreater(
                norm.cdf(0.0005998169 / spread - norm.ppf(0.996)) - 0.001, 0.9
            )
        self.assertLess(
            norm.cdf(0.0005998170 / (2 * 0.00007775) - norm.ppf(0.995)), 0.9
        )

    def test_reject_unbracketed_or_extrapolated(self):
        for left, right in [(0, 1), (-1, 0), (1, 2), (-2, -1), (2, -2)]:
            with self.assertRaises(ValueError):
                sp.mixture(left, right)
        with self.assertRaises(ValueError):
            sp.apply(self.rows, self.dens, F(-1, 100))
        with self.assertRaises(ValueError):
            sp.apply(self.rows, self.dens, F(11, 10))

    def test_reject_changed_coefficients_or_template(self):
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "fresh"
            sp.stage(work, self.rows, self.dens, False)
            sp.stage(work, self.rows, self.dens, True)
            with self.assertRaisesRegex(ValueError, "denominator"):
                sp.stage(work, self.rows, self.dens[::-1], True)
            with self.assertRaisesRegex(ValueError, "weights"):
                sp.stage(work, self.rows[::-1], self.dens, True)
            f = work / "spectroscopy.plumb"
            f.write_bytes(f.read_bytes().replace(b"0.0146", b"0.0147"))
            with self.assertRaisesRegex(ValueError, "unreviewed"):
                sp.stage(work, self.rows, self.dens, True)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 files required")
    def test_recover_against_pinned_input(self):
        panel = sp.c.catalogue(Path(os.environ["R22_INPUTS"]), 2662)
        rows, dens = sp.endpoints(panel)
        self.assertEqual(rows, self.rows)
        self.assertEqual(dens, self.dens)
        for _, i, host, _, p, k, z, *_ in self.rows:
            self.assertEqual(panel.rows[i], (sp.sw.GROUPS[host - 1], p, k, z))
