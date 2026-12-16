"""Offline controls for the eleven-field WFC3 inventory."""

import csv
from decimal import Decimal as D
from itertools import product
import unittest

import numpy as np

from inputs import HERE
from survey_check import OPTICAL, count_subsets, coverage, visits
from survey_frames import ALIAS, ORIGINAL, Exposure, field, pins


def fixture(visit, band, t=10, d=(1.,), day="2014-01-08"):
    return Exposure("ic13" + visit + "xxq", "N4424", 12880, day, band, D(t), "NORMAL", D("1.94e-20"),
                    np.array(d))


def table(stem):
    with (HERE / "survey" / (stem+".csv")).open() as stream:
        return list(csv.DictReader(stream))


class SurveyTests(unittest.TestCase):
    def test_unique_alias_and_counts(self):
        keys = pins()
        names = {name[:9] for name in keys if name != ALIAS}
        self.assertIn(ORIGINAL, keys)
        rows = table("exposures")
        self.assertEqual(len(rows), len(names))
        self.assertEqual({r["root"] for r in rows}, names)
        self.assertEqual(sum(bool(m) for _, m, _ in keys.values()), 556)
        self.assertEqual(sum(bool(e) for _, _, e in keys.values()), 562)
        self.assertEqual(field("NGC-5643"), "N5643")
        self.assertEqual(field("N0691-UVIS"), "N0691")
        self.assertEqual(field("SN2012CG"), "N4424")

    def test_subset_rounding(self):
        times = list(map(D, ("1", "1", ".125", "2.999999")))
        for s in range(8):
            brute = sum(abs(sum(t*b for b, t in zip(bits, times))-s) < 1
                        for bits in product((0, 1), repeat=len(times)))
            self.assertEqual(count_subsets(times, s), brute)
        self.assertEqual(count_subsets([D("452.936035")]*10, 3623), 45)
        self.assertEqual(count_subsets([D("652.937744")]*22, 13711), 22)
        self.assertEqual(count_subsets([D(4)], 5), 0)
        with self.assertRaisesRegex(ValueError, "nonpositive"):
            count_subsets([D(0)], 1)

    def test_whole_visits_require_joint_membership(self):
        ir = [fixture("26", "F160W"), fixture("30", "F160W", day="2014-02-04")]
        opt = [fixture("26", "F350LP", 20), fixture("30", "F350LP", 21)]
        self.assertEqual(visits(ir, opt, 10, 20, ir[0].day), [("ic1330", True)])
        self.assertEqual(visits(ir, opt, 10, 21, ir[0].day), [("ic1326", False)])
        self.assertEqual(visits(ir, opt, 10, 41, ir[0].day), [])

    def test_edge_and_missing_star(self):
        group = [fixture("26", k, d=(1., .5)) for k in ("F160W", *OPTICAL)]
        rows = [dict(equation0=0), dict(equation0="")]
        coverage(rows, group)
        self.assertEqual((rows[1]["F160W"], rows[1]["F160W_inset"]), (1, 0))
        rows[1]["equation0"] = 1
        with self.assertRaisesRegex(ValueError, "uncovered"):
            coverage(rows, group)

    def test_no_recovery_inference_from_membership(self):
        records = table("membership")
        optical = [r for r in records if r["optical_line"] and not r["equation0"]]
        self.assertEqual(len(optical), 5)
        self.assertGreaterEqual(min(int(r["F160W_inset"]) for r in optical), 10)
        self.assertEqual(sum(bool(r["h16_near_period"]) for r in records if r["equation0"]), 74)
        log = {r["host"]: r for r in table("observations")}
        self.assertEqual(log["N4424"]["omitted_visits_with_date"], "ic1330|ic1331|ic1334")
        self.assertEqual(log["N7250"]["joint_with_date"], "0")
        self.assertEqual(log["U9391"]["ir_whole_visits"], "0")
        self.assertEqual(log["N4639"]["uvis_subsets"], "0")
        self.assertEqual(sum(int(r["frames"]) for r in table("star1177")), 64)
