"""Exercise the comparisons, their failure controls and the two-point certificate."""

from collections import Counter
import csv
from fractions import Fraction as F
from math import comb
import os
from pathlib import Path
import unittest

import numpy as np
from scipy.stats import norm

import brackets
import certificate
import resolution
from fetch import manifest
from histories import menu
from monotone import atoms, forms
from observations import Block, HUBBLE, K, Library
from test_search import OUT, rows

QUINT = "b4_05_12345"
RAW = "b5_12_123456789abc"


def one(name, **conditions):
    (answer,) = [
        r for r in rows(name) if all(r[k] == str(v) for k, v in conditions.items())
    ]
    return answer


class Search(unittest.TestCase):
    def test_rectangular(self):
        for sub in ("fits", "roots"):
            self.assertEqual(
                len(list((OUT / sub).glob("*.csv"))), 26 if sub == "fits" else 12
            )
        for file in [
            *OUT.glob("*.csv"),
            *(OUT / "fits").glob("*.csv"),
            *(OUT / "roots").glob("*.csv"),
        ]:
            with file.open() as f:
                read = csv.reader(f)
                keys = next(read)
                self.assertEqual(len(set(keys)), len(keys), file)
                self.assertTrue(all(len(r) == len(keys) for r in read), file)
        self.assertEqual(
            {Path(p).name: s for host, p, s in manifest()},
            {r["file"]: r["sha256"] for r in rows("inputs")},
        )

    def test_second_grammar(self):
        candidates = forms()
        self.assertEqual(len(candidates), 520)
        self.assertAlmostEqual(sum(np.exp(-m.code()) for m in candidates.values()), 1)
        for r in rows("monotone_checks"):
            self.assertLess(float(r["max_score_error"]), 1e-5)
            self.assertLess(abs(float(r["nested_difference"])), 1e-7)
            self.assertEqual(
                Counter(t["model"] for t in rows("roots/" + r["panel"])),
                Counter(candidates.keys()),
            )
        m = candidates["p2_1"]
        t = np.array([65.0, 0.43])
        z = np.linspace(0, 2.5, 41)
        for a, b in zip(m.evaluate(z, t), menu()["lcdm"].evaluate(z, t), strict=True):
            np.testing.assert_allclose(a, b, atol=1e-13)
        with self.assertRaises(ValueError):
            m.evaluate([2.51], t)
        with self.assertRaises(ValueError):
            m.evaluate(z, np.array([70.0, -0.01]))

    def test_nuisance(self):
        ref = one("step", model="lcdm")
        self.assertAlmostEqual(float(ref["step_refit"]), 0.03724554, places=6)
        for r in rows("step"):
            for keys in (
                ("gain_at_fixed_shape", "extra_after_refit"),
                ("sn_gain", "clock_gain", "geometry_gain"),
            ):
                self.assertAlmostEqual(
                    sum(float(r[k]) for k in keys),
                    float(r["common_chi2"]) - float(r["free_chi2"]),
                    delta=2e-6,
                )
        for name, threshold in [("cpl", 0.81), (QUINT, 0.76)]:
            r = one("projection", model=name)
            self.assertGreater(float(r["fraction"]), threshold)
            self.assertAlmostEqual(
                float(r["shape_norm2"]),
                float(r["step_norm2"]) + float(r["residual_norm2"]),
                places=6,
            )
        self.assertLess(
            float(one("summary", panel="des", criterion="cpl")["delta_Q"]), 0
        )
        self.assertGreater(
            float(one("summary", panel="des_step", criterion="cpl")["delta_Q"]), 0
        )

    def test_failed_omission_stays_recorded(self):
        r = one("heldout", panel="des", omit="lya", rule="raw")
        self.assertEqual(r["model"], RAW)
        self.assertGreater(float(r["conditional_chi2"]), 190)
        joint = one("refits", panel="des", model=RAW, point="joint")
        self.assertLess(float(joint["lya_chi2"]), 0.06)
        self.assertLess(float(joint["training_increase"]), 0.21)
        self.assertGreater(
            float(
                one("refits", panel="des", model="stretch", point="train_plus_9")[
                    "lya_chi2"
                ]
            ),
            200,
        )
        for name in ("des", "des_step"):
            selected = one("monotone_folds", panel=name, omit="lya", rule="score")
            specific = one("monotone_folds", panel=name, omit="lya", rule="post_p1_34")
            self.assertNotEqual(selected["model"], specific["model"])

    def test_all_omissions(self):
        transfer = {r["model"]: r for r in rows("transfer")}
        self.assertEqual(set(transfer), set(menu()) | set(forms()))
        for file, field in (
            ("heldout", "delta_to_lcdm"),
            ("monotone_folds", "difference"),
        ):
            for row in rows(file):
                k = row["panel"] + "_" + row["omit"]
                self.assertAlmostEqual(
                    float(transfer[row["model"]][k]), float(row[field]), delta=2e-6
                )
        for panel in ("des", "des_step"):
            data = {
                r["model"]: r
                for sub in ("fits", "roots")
                for r in rows(sub + "/" + panel)
            }
            for model, r in transfer.items():
                for field in ("chi2", "Q"):
                    change = float(data[model][field]) - float(data["lcdm"][field])
                    self.assertAlmostEqual(
                        float(r[panel + "_" + field]), change, delta=1e-5
                    )
                self.assertGreaterEqual(
                    max(float(r[panel + "_" + f]) for f in ("lya", "clocks", "sn")),
                    -1e-5,
                )
        for r in transfer.values():
            self.assertEqual(float(r["worst"]), float(r[r["where"]]))
            self.assertEqual(
                float(r["worst"]),
                max(
                    float(r[p + "_" + k])
                    for p in ("des", "des_step")
                    for k in ("lya", "clocks", "sn")
                ),
            )
        self.assertEqual(
            {m for m, r in transfer.items() if float(r["worst"]) <= 1e-5},
            {"lcdm", "p2_1"},
        )
        self.assertEqual(
            {m for m, r in transfer.items() if 1e-5 < float(r["worst"]) <= 1},
            {"p1_148", "p2_17", "p2_127", "p2_167", "p2_179"},
        )
        self.assertFalse(any(float(r["des_step_Q"]) < -1e-5 for r in transfer.values()))

    def test_simulations(self):
        first = rows("nulls")
        second = rows("monotone_nulls")
        self.assertEqual(len(first), 1026)
        for a, b in zip(first, second, strict=True):
            self.assertEqual((a["panel"], a["draw"]), (b["panel"], b["draw"]))
            self.assertEqual(
                max(float(a["raw_gain"]), float(b["root_raw"])), float(b["either_raw"])
            )
            self.assertEqual(
                max(float(a["any_score_gain"]), float(b["root_score"])),
                float(b["either_score"]),
            )
        for name, count in [("des", 53), ("des_step", 407)]:
            obs, *sims = [r for r in second if r["panel"] == name]
            self.assertEqual([int(r["draw"]) for r in sims], list(range(512)))
            self.assertEqual(
                sum(float(r["either_raw"]) >= float(obs["either_raw"]) for r in sims),
                count,
            )

    def test_native(self):
        for name, total, passed in [
            ("menu_audits", 1608, 82),
            ("monotone_audits", 520, 98),
        ]:
            rr = rows(name)
            self.assertEqual(len({r["tag"] for r in rr}), total)
            self.assertEqual(sum(r["status"] == "consistent" for r in rr), passed)
            self.assertTrue(
                all(
                    float(r["max_score_diff"]) < 1e-5 and len(r["body_sha256"]) == 64
                    for r in rr
                )
            )
        self.assertEqual(one("audits", tag="missing")["status"], "incomplete")
        self.assertEqual(one("audits", tag="des_lcdm")["status"], "consistent")
        self.assertEqual(one("audits", tag="des_constant")["first_conflict"], "clocks")
        self.assertEqual(
            Counter(r["status"] for r in rows("companions")),
            Counter(compared=163, conflict=2, circular_calibration=15),
        )
        self.assertEqual(
            Counter(r["outcome"] for r in rows("growth_native")),
            Counter(
                compared=23,
                conflict=4,
                incompatible_conditioning=1,
                unknown_dataset_dependence=1,
            ),
        )
        self.assertEqual(len(rows("proofs")), 41)
        self.assertEqual(len(rows("resolution")), 46)
        self.assertEqual(int(one("clusters", diameter=1)["passed_clusters"]), 40)

    def test_conditioning(self):
        r = one("restricted", panel="des", model=QUINT, omega="0.3", partitions=32)
        self.assertGreater(float(r["kinetic_cap"]), 0.3)
        self.assertLess(float(r["cost"]), 0.51)
        v = one("convex", panel="des", omega="0.3")
        self.assertGreater(float(v["above_lcdm"]), 0)
        self.assertGreater(float(v["exact_mass_numerator"]), 0)
        for frac, n in [(0, 1), (0.1, 0)]:
            row = one(
                "reversal", seed="scalar030", k_h_Mpc=0.001, initial_f=1, fraction=frac
            )
            self.assertEqual(int(row["reversals"]), n)
        self.assertLess(
            float(
                one("imitation", panel="des_step", model="b4_12_123456789abc")[
                    "same_nuisance_norm2"
                ]
            ),
            2e-10,
        )
        self.assertGreater(
            float(one("quasar", completion="lcdm", initial_f=1.5)["pull"]), -2
        )
        self.assertLess(
            float(one("quasar", completion="lcdm", initial_f=0.5)["pull"]), -3
        )

    def test_siren_and_stacks(self):
        self.assertLess(
            float(
                one(
                    "siren",
                    panel="des",
                    model="stretch",
                    spin="low",
                    linear=0,
                    volume=0,
                )["relative_weight"]
            ),
            0.1,
        )
        selected = [r for r in rows("stack_selection") if r["used"] == "1"]
        self.assertEqual(
            (len(selected), sum(int(r["galaxies"]) for r in selected)), (201, 214932)
        )
        (r,) = rows("stack_replay")
        self.assertEqual(
            (r["n"], r["cov_rank"], r["chain_size"]), ("201", "4", "238480")
        )
        self.assertGreater(float(r["max_error"]), 100)
        self.assertLess(float(r["parity_error"]), 1e-7)
        (x,) = [
            r for r in rows("stack_omissions") if float(r["max_probe_error"]) < 1e-7
        ]
        self.assertEqual((x["group"], x["stack"]), ("320355", "54"))
        r = one("slopes", sample="clipped", weighted=0)
        self.assertAlmostEqual(float(r["slope1"]), -0.461664, places=5)
        self.assertEqual(len(rows("figure5")), 70)
        for r in rows("memberships"):
            self.assertEqual(r["n"], "40")


class Resolution(unittest.TestCase):
    def test_restrict_basis(self):
        for q in certificate.pair(OUT)[-1]:
            poly = certificate.power(q)
            for j in range(8):
                local = resolution.on_cell(poly, j, 8)
                for t in (F(0), F(1, 3), F(1)):
                    ref = certificate.values(poly, F(5, 2) * (t + j) / 8)[0]
                    value = sum(
                        c * comb(12, k) * t**k * (1 - t) ** (12 - k)
                        for k, c in enumerate(local)
                    )
                    self.assertEqual(ref, value)

    def test_log_error_and_tamper(self):
        for t in [F(2), F(1, 3), F(8, 7)]:
            center, radius = certificate.logbound(t, 7)
            self.assertLessEqual(
                abs(np.log(float(t)) - float(center)), float(radius) + 1e-15
            )
        A = np.eye(2, dtype=np.int64) * 200000000
        w = np.array([40000000, 10000000], np.int64)
        self.assertGreater(certificate.gram_sn(A, w), 0)
        with self.assertRaises(np.linalg.LinAlgError):
            certificate.gram_sn(A, 2 * w)

    def test_uniform_precision(self):
        p = one(
            "errors",
            panel="pp_ceph",
            model=certificate.LABEL,
            choice="fixed_cap",
            limit="3.2",
        )
        self.assertGreater(float(p["radius_Gyr"]), 0.045)
        self.assertLessEqual(
            max(float(p[k]) - float(p["best"]) for k in ("short_chi2", "long_chi2")),
            9.00001,
        )
        self.assertAlmostEqual(
            sum(float(p[k]) for k in ("d2_sn", "d2_cc", "d2_bao")),
            float(p["d"]) ** 2,
            places=6,
        )
        self.assertGreater(norm.cdf(-np.sqrt(0.5 + 0.7 + 9.3) / 2), 0.05)
        for r in rows("separation_proof"):
            self.assertGreater(float(r["margin"]), 0)
            self.assertLess(float(r["approximate_d2"]), float(r["ceiling"]))
        self.assertEqual(len(rows("errors")), 291)

    def test_distance_endpoints(self):
        for order in ("positional", "candidate"):
            r = one("candle_intervals", mapping=order, level=0.95)
            self.assertLess(float(r["delta_DM_lower"]), 0)
            self.assertEqual(float(r["pair_lower_Gyr"]), 0)
            r = one("candles", mapping=order)
            self.assertAlmostEqual(
                np.log10(float(r["DM_b"]) / float(r["DM_a"])) * 5,
                float(r["change"]),
                places=7,
            )
        for sign in (-1, 0, 1):
            self.assertLess(
                abs(float(one("direction", sign=sign)["integral_error_233"])), 1e-11
            )
        self.assertAlmostEqual(
            float(one("brackets", side="lower", nominal=0.95)["Gyr"]),
            0.43032616,
            places=6,
        )
        self.assertAlmostEqual(
            float(one("brackets", side="upper", nominal=0.95)["Gyr"]),
            1.12995784,
            places=6,
        )
        self.assertEqual(
            brackets.fieller(
                np.array([1.0, 0]), np.array([0.0, 1]), np.ones(2), np.eye(2), 2
            ),
            (0, np.inf),
        )

    def test_order_bound_on_synthetic_histories(self):
        lib = Library(Path(os.environ.get("PLUMB_STD", HUBBLE.parent / "plumb/std")))
        clocks, ruler = [lib.block(k) for k in ("cc_moresco15", "desi_dr2_bao")]
        for p, h, amp in [
            (0, 66, 28),
            (0.45, 75, 32),
            (1, 70, 31),
            (1.5, 60, 19),
            (2.3, 80, 35),
        ]:
            # H=h*(1+z)^p, c/(h rd)=amp. No data leakage into these means.
            v = amp * (1 + ruler.z) ** (-p)
            m = amp * (
                np.log1p(ruler.z)
                if p == 1
                else np.expm1((1 - p) * np.log1p(ruler.z)) / (1 - p)
            )
            y = np.where(ruler.role == "bao.d_h_over_r_d", v, m)
            y[0] = np.cbrt(ruler.z[0] * m[0] ** 2 * v[0])
            t = K / h * ((2.8 ** (-p) - 3.2 ** (-p)) / p if p else brackets.LOG)
            data = Block(ruler.z, y, ruler.cov, ruler.role)
            cc = Block(clocks.z, h * (1 + clocks.z) ** p, clocks.cov, clocks.role)
            bounds, _ = brackets.limits(cc, data)
            self.assertLessEqual(max(v[-1] for v in bounds[:2]), t + 1e-12)
            self.assertGreaterEqual(min(v[-1] for v in bounds[2:]), t - 1e-12)

    def test_transformed_rule(self):
        lib = Library(Path(os.environ.get("PLUMB_STD", HUBBLE.parent / "plumb/std")))
        z = np.unique(np.r_[lib.block("desi_dr2_bao").z, lib.block("dovekie_split").z])
        x, w = np.polynomial.legendre.leggauss(8)
        t = (2 * np.arange(4)[:, None] + 1 + x).ravel() / 8
        weights = np.tile(w, 4) / 8
        X = atoms(z[:, None] * t**3)
        candidates = forms()
        for row in rows("roots/des"):
            m = candidates[row["model"]]
            b = np.array([float(row["b" + str(i)]) for i in range(1, int(row["k"]))])
            pred = z * (
                (1 + X[:, :, m.support] @ b) ** (-1 / m.root) @ (3 * t**2 * weights)
            )
            expected = m.evaluate(z, np.r_[70.0, b])[1]
            if m.label == "p3_2":
                raw = z * (
                    (1 + atoms(z[:, None] * t)[:, :, m.support] @ b) ** (-1 / m.root)
                    @ weights
                )
                self.assertGreater(max(abs(raw / expected - 1)), 1e-8)
            self.assertLess(max(abs(pred / expected - 1)), 1e-10, m.label)


if __name__ == "__main__":
    unittest.main()
