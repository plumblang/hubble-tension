"""Independent checks for the reconstruction sampling experiment."""

import csv
from fractions import Fraction as Q
import hashlib
import math
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import volumes as v


def table(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


class Volumes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.arrays = v.read_archive(v.VOLUME / "xi.npz")
        cls.fits = table(v.VOLUME / "shifts.csv")
        cls.scores = table(v.VOLUME / "scores.csv")
        cls.sequences = {s.name: s for s in v.design()}

    def test_paired_seed_identity_and_pilot_equality(self):
        rows = table(v.VOLUME / "seeds.csv")
        self.assertEqual(len(rows), 2 * (120 * 5 + 1092))
        self.assertEqual(len(self.arrays), 48)
        for i, tracer in enumerate(v.LABELS):
            group = [r for r in rows if r["tracer"] == tracer]
            self.assertEqual(len(group), 2 * (1092 if i == 5 else 120))
            for j, r in enumerate(group):
                self.assertEqual(int(r["phase"]), j // 2)
                self.assertEqual(int(r["seed"]), 20261213 + j // 2)
                self.assertEqual(r["cosmology"], ("fid", "ede")[j % 2])
                self.assertGreater(int(r["count"]), 0)
            for tag, suffix in (("raw", ""), ("cv", "_cv")):
                pilot = v.artifacts.read_json(v.RUNS / f"tracer_{i}{suffix}.json")
                for axis, vector in pilot["xi"].items():
                    np.testing.assert_array_equal(
                        self.arrays[f"{tag}_{i}_{axis}"][:12], vector
                    )

    def test_integrity(self):
        arrays = self.arrays.copy()
        key = "cv_5_ede_post"
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            path = folder / "xi.npz"
            meta = folder / "seeds.csv"
            body = (v.VOLUME / meta.name).read_bytes()
            self.assertEqual(hashlib.sha256(body).hexdigest(), v.SEED_HASH)
            meta.write_bytes(body.replace(b"20261213", b"20261214", 1))
            with self.assertRaisesRegex(ValueError, "metadata"):
                v.read_archive(path)
            meta.write_bytes(body)
            arrays[key] = self.arrays[key][::-1]
            np.savez(path, **arrays)
            with self.assertRaisesRegex(ValueError, "vectors"):
                v.read_archive(path)
        arrays[key] = self.arrays[key][:-1]
        with self.assertRaisesRegex(ValueError, "multipoles"):
            v.digest(arrays)
        for invalid in [(), (2, 1), (12, 12), (-1,), (1092,)]:
            with self.assertRaisesRegex(ValueError, "phase index"):
                v.response(self.arrays, "raw", 5, invalid, "actual")

    def test_disjoint_groups_and_shared_phases(self):
        samples = self.sequences
        self.assertEqual(len(samples), 109)
        self.assertEqual(len(self.scores), 218)
        self.assertEqual(len(self.fits), 6 * 218)
        for name, start, count, size in [
            ("matched", 12, 9, 12),
            ("hybrid", 12, 9, 12),
            ("expanded", 12, 10, 108),
            ("new", 120, 9, 108),
        ]:
            target = tuple(range(start, start + size * count))
            self.assertEqual(samples[name].qso, target)
            self.assertEqual(
                samples[name + "_a"].qso + samples[name + "_b"].qso, target
            )
            for i in range(count):
                batch = samples[f"{name}_batch{i:02d}"]
                omit = samples[f"{name}_omit{i:02d}"]
                self.assertEqual(batch.qso, target[i * size : (i + 1) * size])
                self.assertEqual(
                    omit.qso, target[: i * size] + target[(i + 1) * size :]
                )
                for sample in batch, omit:
                    expected = (
                        sample.qso
                        if name == "matched"
                        else tuple(range(12))
                        if name == "hybrid"
                        else tuple(range(12, 120))
                    )
                    self.assertEqual(sample.other, expected)
        self.assertEqual(
            samples["expanded"].qso, samples["matched"].qso + samples["new"].qso
        )

    def test_shared_increment_is_a_synthetic_control(self):
        xi = {k: self.arrays[f"cv_5_{k}"][:12] for k in v.AXES}
        for source in ("fid", "ede"):
            values = v.shared_increment(xi, source)
            change = (xi[source + "_post"] - xi[source + "_pre"]).mean(axis=0)
            for which in ("fid", "ede"):
                pre = values[which + "_pre"][0]
                np.testing.assert_array_equal(pre, xi[which + "_pre"].mean(axis=0))
                np.testing.assert_allclose(
                    values[which + "_post"][0] - pre, change, atol=2e-17, rtol=0
                )
        with self.assertRaises(ValueError):
            v.shared_increment(xi, "unknown")

    def test_refused_fit_never_becomes_zero(self):
        for method, batches in [("raw", {8}), ("cv", {5, 8})]:
            expected = {
                f"{label}_batch{j:02d}"
                for label in ("matched", "hybrid")
                for j in batches
            }
            failed = [
                r for r in self.scores if r["method"] == method and r["post_refusals"]
            ]
            self.assertEqual({r["case"] for r in failed}, expected)
            for row in failed:
                self.assertEqual(row["post_refusals"], "QSO")
                self.assertTrue(
                    all(
                        not row[k]
                        for k in ("rd0_chi2", "rd1_chi2", "qso_M_pct", "qso_H_pct")
                    )
                )
            for j in range(9):
                ids = self.sequences[f"matched_batch{j:02d}"].qso
                phases, refused = v.response(self.arrays, method, 5, ids, "actual")
                self.assertEqual("post" not in phases, j in batches)
                self.assertEqual(
                    any(k.endswith("_post") for k in refused), j in batches
                )
        fits = [({"post": (1,)}, {})] + [({"post": (1, 2, 3, 4)}, {})] * 4
        self.assertIsNone(v.shift_vector(fits + [({}, {"fid_post": "refused"})]))
        with self.assertRaisesRegex(ValueError, "unexplained"):
            v.shift_vector(fits + [({}, {})])
        self.assertIsNone(v.delete_error([2, 3, None]))
        self.assertEqual(v.formatted(None), "")

    def test_scores_and_deletion_scales(self):
        series = table(v.VOLUME / "deletions.csv")
        for r in series:
            if (
                r["method"] != "cv"
                or r["tracer"] not in ("QSO", "DR2")
                or r["metric"] not in ("post_M_pct", "post_H_pct", "rd0", "rd1")
            ):
                continue
            field = {
                "post_M_pct": "qso_M_pct",
                "post_H_pct": "qso_H_pct",
                "rd0": "rd0_chi2",
                "rd1": "rd1_chi2",
            }[r["metric"]]
            values = [
                float(s[field])
                for s in self.scores
                if s["method"] == r["method"]
                and s["case"].startswith(r["series"] + "_omit")
            ]
            n = len(values)
            self.assertEqual(n, int(r["deletions"]))
            mean = math.fsum(values) / n
            self.assertAlmostEqual(
                float(r["se"]),
                math.sqrt((n - 1) / n * math.fsum((x - mean) ** 2 for x in values)),
                delta=3e-9,
            )
        for side in ["rd0_chi2", "rd1_chi2"]:
            above = [s["case"] for s in self.scores if s[side] and float(s[side]) > 25]
            self.assertEqual(above, ["pilot_omit02"] * 2)

    def test_dense_reconstruction_scores(self):
        root = v.score.ROOT
        raw = Path(os.environ.get("PLUMB_EDE_RAW", root / ".cache/spectra"))
        if not raw.is_dir():
            self.skipTest("pinned DR2 release cache absent")
        inputs = v.score.solvers.pinned_inputs(raw, root.parent / "plumb/std")
        case, rows, cov, gl8, _ = inputs
        covariance = np.array(cov, dtype=float)
        lo, hi = (
            v.score.locked.distances(rows, case.params, gl8, side)
            for side in [False, True]
        )
        d = np.array([float((a + b) / 2) for a, b in zip(lo, hi, strict=True)])
        y = np.array([float(r[2]) for r in rows])
        for method in ["raw", "cv"]:
            for name in [
                "pilot",
                "pilot_omit02",
                "matched",
                "new",
                "expanded",
                "expanded_shared_fid",
            ]:
                sample = self.sequences[name]
                (record,) = [
                    row
                    for row in self.scores
                    if row["method"] == method and row["case"] == name
                ]
                _, fits = next(v.responses(self.arrays, method, [sample]))
                shifts = [fits[0][0]["post"][0]]
                for vpost, _ in fits[1:]:
                    shifts.extend(vpost["post"][-2:])
                shift = tuple(Q(round(pct * 1e7), 10**9) for pct in shifts) + (
                    Q(0),
                    Q(0),
                )
                self.assertEqual(v.shift_vector(fits), shift)
                if name == "pilot" and method == "cv":
                    self.assertEqual(v.score.shifts(v.RUNS)[0], shift)
                for k, rd in enumerate(case.ends):
                    residual = d * (1 + np.asarray(shift, dtype=float)) / float(rd) - y
                    val = residual @ np.linalg.solve(covariance, residual)
                    self.assertAlmostEqual(
                        val, float(record[f"rd{k}_chi2"]), delta=5.1e-10
                    )


if __name__ == "__main__":
    unittest.main()
