"""Numerical reconstruction with an independent host join and whitening route."""

import csv
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from astropy.io import fits
import numpy as np
from scipy.linalg import cholesky, solve_triangular

from catalogue import HERE, SCREEN, STEPS, load, profile_table
from metric import Metric, brightening
from minimax import minimax_results
from orders import (
    analyze,
    attachment_table,
    change_table,
    extrema,
    contrast_table,
    order_table,
    rematch,
    targets,
)
from residuals import (
    DEFAULT_SOURCE,
    enclosed,
    record,
    residuals,
    stage,
    verify_workspace,
)


def whiten(y, cov):
    lower = cholesky(cov, lower=True)
    u, z = solve_triangular(lower, np.stack([np.ones(len(y)), y], axis=1), lower=True).T
    mean = u @ z / (u @ u)
    return (
        mean,
        1 / (u @ u),
        np.linalg.norm(z - mean * u) ** 2,
        np.linalg.norm(z + 19.408 * u) ** 2,
    )


def raw(directory):
    with (directory / "Pantheon+SH0ES.dat").open() as stream:
        rows = list(csv.DictReader(stream, delimiter=" ", skipinitialspace=True))
    indices = [i for i, r in enumerate(rows) if int(r["IS_CALIBRATOR"])]
    with (SCREEN / "hosts.csv").open() as stream:
        ref = list(csv.DictReader(stream))
    labels, y = [], []
    for i in indices:
        mu = D(rows[i]["CEPH_DIST"])
        matches = {r["host"] for r in ref if abs(D(r["mu_no_sn"]) - mu) <= D(".002")}
        (h,) = matches
        labels.append({"N0105": "N105A", "N0976": "N976A"}.get(h, h))
        y.append(float(D(rows[i]["m_b_corr"]) - mu))
    flat = np.loadtxt(directory / "Pantheon+SH0ES_STAT+SYS.cov", skiprows=1)
    return indices, labels, np.array(y), flat.reshape(len(rows), len(rows))


def masks(names):
    all_hosts = set(names)
    return {
        "unshifted": set(),
        "uniform": all_hosts,
        "sharp": all_hosts - {"N1365", "N3972", "N4424", "N4639", "N7329"},
        "weak": {"N0691", "N1015", "N1309", "N1448", "N2608", "N3147", "N7541"},
        "first": {
            "N0691",
            "N1015",
            "N2608",
            "N3583",
            "N5468",
            "N5643",
            "N7541",
            "N7678",
        },
        "wide": {
            "N0691",
            "N1015",
            "N2608",
            "N3583",
            "N5468",
            "N7541",
            "N7678",
            "N976A",
            "U9391",
        },
    }


def by_first_screened(data, hosts, width, off):
    """Independently partition by smallest inactive upper edge, breaking ties by ID."""
    from catalogue import ANCHORS

    forced = off | set(ANCHORS)
    for field, values in data.fields.items():
        edges = {}
        for h in set(hosts) | forced:
            a, b, c = values[h]
            edges[h] = b + width * (a - b), b + width * (c - b)
        upper = {h: (hi, h) for h, (_, hi) in edges.items()}
        for edge, h in sorted(upper.values()):
            if (edge, h) > min(upper[g] for g in forced):
                break
            fixed = [i for i, g in enumerate(hosts) if upper[g] < (edge, h)]
            free = [
                i
                for i, g in enumerate(hosts)
                if g not in forced and upper[g] > (edge, h) and edges[g][0] < edge
            ]
            for start in range(int(not fixed), 1 << len(free), 8192):
                k = np.arange(start, min(start + 8192, 1 << len(free)))
                design = np.zeros((len(k), len(hosts)))
                design[:, fixed] = 1
                design[:, free] = (k[:, None] >> np.arange(len(free))) & 1
                yield field, design


class Algebra(unittest.TestCase):
    def test_exact_intercept_and_fixed_penalty(self):
        m = Metric([[4, 1], [1, 2]])
        r = m.response([1, 2], [1, 0])
        self.assertEqual((r.mean, r.variance, r.weight), (F(7, 4), F(7, 4), F(1, 4)))
        a = F(1, 2)
        q = r.scores((a, a))
        self.assertEqual(q.profile, (F(9, 16),) * 2)
        self.assertEqual(q.fixed[0], F(9, 16) + (F(13, 8) + F("19.408")) ** 2 / F(7, 4))
        self.assertEqual(m.response([1, 2], [1, 1]).change((0, F(".5"))), (0, 0))

    def test_reject_bad_covariances_and_inward_bounds(self):
        for bad in ([[1, 1], [1, 1]], [[1, 2], [2, 1]], [[1, 1], [0, 2]], []):
            with self.assertRaises(ValueError):
                Metric(bad)
        with self.assertRaises(ValueError):
            enclosed({"lo": "1", "hi": "1"}, (F(1), F(1) + F("1e-50")))
        with self.assertRaises(ValueError):
            brightening("0.151")

    def test_log_brackets(self):
        with localcontext() as ctx:
            ctx.prec = 100
            for x in (*STEPS.values(), "0.15"):
                value = F(D("11.25") * (1 + D(x)).ln() / D(10).ln())
                lo, hi = brightening(x)
                self.assertLessEqual(lo, value)
                self.assertGreaterEqual(hi, value)

    def test_wrong_target_or_audit_case(self):
        with tempfile.TemporaryDirectory() as tmp, patch("residuals.execute"):
            work = Path(tmp)
            out = work / "runs/example"
            out.mkdir(parents=True)
            item = {
                "envelope": {"target": "models.plumb"},
                "body": {"audit_summary": {"experiment": {"name": "nominal_primary"}}},
            }
            (out / "receipt.json").write_text(json.dumps(item))
            with self.assertRaisesRegex(ValueError, "target"):
                record("", work, True, "example", "examples.plumb", "weak_primary")
            with self.assertRaisesRegex(ValueError, "experiment"):
                record("", work, True, "example", "models.plumb", "matched_primary")


class Calibrators(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        inputs = Path(os.environ["PP_INPUTS"])
        source = Path(os.environ.get("PLUMB_SOURCE", DEFAULT_SOURCE))
        cls.data = load(inputs, source)
        cls.orders = analyze(inputs, cls.data)
        cls.minima, cls.limits = minimax_results(cls.data, cls.orders)
        cls.results = cls.orders["positional"].full
        cls.indices, cls.labels, cls.y, release = raw(inputs)
        cls.release = release
        block = release[np.ix_(cls.indices, cls.indices)]
        cls.cov = (block + block.T) * 0.5

    def test_rows_and_response_sets(self):
        self.assertEqual((len(self.indices), len(set(self.labels))), (77, 37))
        self.assertEqual(self.data.indices, self.indices)
        self.assertEqual(self.data.names, self.labels)
        self.assertEqual(self.data.active, masks(self.labels))
        self.assertEqual(
            [i for i, h in zip(self.indices, self.labels) if h == "N7250"], [17, 18]
        )
        self.assertEqual(
            [i for i, h in zip(self.indices, self.labels) if h == "N5643"], [6, 7, 8, 9]
        )
        np.testing.assert_array_equal(self.data.cov, self.cov)
        np.testing.assert_array_equal(np.array(self.data.y, float), self.y)

    def test_each_curve_and_joint_scores(self):
        table = io.StringIO()
        profile_table(self.data, self.results, table)
        self.assertEqual(table.getvalue(), (HERE / "profiles.csv").read_text())
        rows = list(csv.DictReader(io.StringIO(residuals(self.data, self.results))))
        self.assertEqual(len(rows), 77 * 6)
        for tag, active in masks(self.labels).items():
            with self.subTest(case=tag):
                mask = np.array([h in active for h in self.labels])
                a = (
                    2.5
                    * (1.3 + 2 * 3.85)
                    / 2
                    * np.log1p(float(STEPS[tag]))
                    / np.log(10.0)
                )
                z = self.y - a * mask
                mean, var, profile, fixed = whiten(z, self.cov)
                r = self.results[tag]
                q = r.scores(brightening(STEPS[tag]))
                self.assertAlmostEqual(float(r.variance), var, places=14)
                self.assertAlmostEqual(float(q.mean[0]), mean, places=12)
                self.assertAlmostEqual(float(q.profile[0]), profile, places=9)
                self.assertAlmostEqual(float(q.fixed[0]), fixed, places=9)
                output = [row for row in rows if row["case"] == tag]
                self.assertEqual([int(row["index"]) for row in output], self.indices)
                for key, target in [
                    ("profile_residual_mag", z - mean),
                    ("fixed_residual_mag", z + 19.408),
                ]:
                    np.testing.assert_allclose(
                        [float(r[key]) for r in output], target, atol=6e-13, rtol=0
                    )
        self.assertEqual(self.results["uniform"].null, self.results["unshifted"].null)
        self.assertEqual(self.results["uniform"].curvature, 0)
        self.assertEqual(self.results["uniform"].weight, 1)

    def test_allowed_ties(self):
        from itertools import islice, permutations, product
        from collections import defaultdict
        from math import prod

        directory = Path(os.environ["PP_INPUTS"])
        with (directory / "Pantheon+SH0ES.dat").open() as stream:
            rows = list(csv.DictReader(stream, delimiter=" ", skipinitialspace=True))
        n = len(rows)
        groups = defaultdict(list)
        for i, row in enumerate(rows):
            groups[D(row["zHD"])].append(i)

        def diagonal(name):
            with (directory / f"Pantheon+SH0ES_{name}.cov").open() as stream:
                self.assertEqual(int(next(stream)), n)
                return [D(line.strip()) for line in islice(stream, 0, None, n + 1)]

        total, stat = diagonal("STAT+SYS"), diagonal("STATONLY")
        with (SCREEN.parent / "pantheon_axes/candidate-order.csv").open() as stream:
            q = [int(row["covariance_index"]) for row in csv.DictReader(stream)]

        def bounds(column):
            x = D(column)
            half = D(5) * D(10) ** (x.adjusted() - 6)
            return (x - half) ** 2, (x + half) ** 2

        def possible(i, j):
            a, b = bounds(rows[i]["m_b_corr_err_DIAG"])
            c, d = bounds(rows[i]["MU_SH0ES_ERR_DIAG"])
            lo = max(a, c - D(".027") ** 2) - total[j]
            hi = min(b, d - D(".027") ** 2) - total[j]
            return hi >= max(lo, 0) if i in self.indices else lo <= stat[j] <= hi

        counts = []
        represented = set()
        for g in groups.values():
            valid = [
                p for p in permutations(g) if all(possible(i, j) for i, j in zip(g, p))
            ]
            self.assertIn(tuple(q[i] for i in g), valid)
            cal = [i for i in g if i in self.indices]
            expected = {p for p in permutations([q[i] for i in cal])}
            self.assertEqual(
                {tuple(j for i, j in zip(g, p) if i in cal) for p in valid}, expected
            )
            self.assertEqual(len(valid), len(expected))
            self.assertTrue(
                all(i in cal or q[i] == j for p in valid for i, j in zip(g, p))
            )
            if cal:
                represented.add(tuple(self.indices.index(i) for i in cal))
            counts.append(len(valid))
        self.assertEqual(prod(counts), 507227047723008)
        base = np.array([q[i] for i in self.indices])
        for bits in product((0, 1), repeat=2):
            order = self.orders["q" + "".join(map(str, bits))]
            p = base.copy()
            ties = set(map(tuple, order.groups))
            for bit, i in zip(bits, (11, 84)):
                a, b = map(self.indices.index, (i, i + 1))
                ties.add((a, b))
                if bit:
                    p[a], p[b] = p[b], p[a]
            self.assertEqual(ties, represented)
            block = self.release[np.ix_(p, p)]
            np.testing.assert_array_equal(order.cov, (block + block.T) / 2)

    def test_attained_changes_over_all_maps(self):
        from itertools import permutations

        table = change_table(self.data, self.orders)
        self.assertEqual(table, (HERE / "changes.csv").read_text())
        goals = targets(self.orders["positional"])
        for row in csv.DictReader(io.StringIO(table)):
            order, case = self.orders[row["order"]], row["case"]
            d = np.isin(self.labels, list(masks(self.labels)[case])).astype(float)
            wd = np.linalg.solve(order.cov, d)
            w = np.linalg.solve(order.cov, np.ones(77))
            p = wd - w * (wd.sum() / w.sum())
            maps = extrema(order, self.y, d.astype(int).tolist())
            for perm, select, suffix in zip(maps, [max, min], ["min", "max"]):
                new = self.y[perm]
                np.testing.assert_array_equal(np.sort(perm), np.arange(len(perm)))
                np.testing.assert_array_equal(d, d[perm])
                for group in order.groups:
                    self.assertEqual(set(perm[group]), set(group))
                    best = select(p[group] @ v for v in permutations(self.y[group]))
                    self.assertAlmostEqual(new[group] @ p[group], best, places=10)
                baseline = whiten(new, order.cov)[2]
                for kind, step in [
                    ("fixed", 11.25 * np.log10(1 + float(STEPS[case]))),
                    ("rematched", float(goals[case][0]) * w.sum() / wd.sum()),
                ]:
                    if step > 11.25 * np.log10(1.15):
                        self.assertEqual(row["rematched_min"], "above_cap")
                        continue
                    actual = whiten(new - step * d, order.cov)[2] - baseline
                    self.assertAlmostEqual(
                        actual, float(row[kind + "_" + suffix]), delta=1.01e-8
                    )

    def test_host_projection_and_rematching(self):
        self.assertEqual(order_table(self.orders), (HERE / "orders.csv").read_text())
        self.assertEqual(
            contrast_table(self.data, self.orders), (HERE / "contrast.csv").read_text()
        )
        labels = sorted(set(self.labels))
        H = np.array(
            [
                [float(h == k) / self.labels.count(h) for h in self.labels]
                for k in labels
            ]
        )
        expected = masks(self.labels)
        goals = targets(self.orders["positional"])
        for tag, order in self.orders.items():
            k = H @ order.cov @ H.T
            np.testing.assert_allclose(
                np.array(order.projection.cov, float), k, rtol=0, atol=2e-15
            )
            w = np.linalg.solve(order.cov, np.ones(77))
            w /= w.sum()
            self.assertTrue(np.all(H @ w > 0))
            for case, active in expected.items():
                with self.subTest(order=tag, case=case):
                    d = np.isin(self.labels, list(active))
                    step = 11.25 * np.log10(1 + float(STEPS[case]))
                    amplitudes = [step]
                    if case in goals:
                        optimum = rematch(goals[case], order.full[case].weight)
                        required = float(goals[case][0]) / (w @ d)
                        self.assertEqual(
                            optimum is None, case == "first" and tag != "positional"
                        )
                        self.assertEqual(
                            optimum is None, required > 11.25 * np.log10(1.15)
                        )
                        if optimum:
                            self.assertAlmostEqual(
                                float(optimum[0]), required, places=13
                            )
                            amplitudes.append(required)
                    for a in amplitudes:
                        corrected = self.y - d * a
                        fit = whiten(corrected, order.cov)
                        host = whiten(H @ corrected, k)
                        for est, ref in [
                            (order.full[case], fit),
                            (order.means[case], host),
                        ]:
                            scores = est.scores((F(float(a)),) * 2)
                            np.testing.assert_allclose(
                                [
                                    float(scores.mean[0]),
                                    float(est.variance),
                                    float(scores.profile[0]),
                                    float(scores.fixed[0]),
                                ],
                                ref,
                                atol=1e-9,
                                rtol=0,
                            )
                        self.assertLessEqual(host[2], fit[2])
            for group in order.groups:
                self.assertTrue(
                    all(np.array_equal(H[:, i], H[:, group[0]]) for i in group)
                )
            z = order.projection.witness(self.labels, expected["wide"], F(".65"))
            self.assertEqual(sum(z), 0)
            for group in order.groups:
                self.assertEqual(len({z[i] for i in group}), 1)
            # Contrast uses one mean per host, irrespective of how many curves it has.
            direction = (
                np.array([1 / 9 if h in expected["wide"] else -1 / 28 for h in labels])
                @ H
            )
            obs, var = order.projection.contrast(expected["wide"])
            self.assertAlmostEqual(float(obs), direction @ self.y, places=13)
            self.assertAlmostEqual(
                float(var), direction @ order.cov @ direction, places=14
            )
            self.assertAlmostEqual(float(obs), 0.060382612433862434, places=14)

    def test_best_patterns_by_independent_cut_and_whitening(self):
        from patterns import pattern_table

        table = pattern_table(self.data, self.orders)
        self.assertEqual(table, (HERE / "patterns.csv").read_text())
        rows = list(csv.DictReader(io.StringIO(table)))
        hosts = sorted(set(self.labels))
        design = np.equal.outer(self.labels, hosts).astype(float)
        projections = {}
        for tag, order in self.orders.items():
            z = solve_triangular(
                cholesky(order.cov, lower=True),
                np.column_stack((np.ones(77), self.y, design)),
                lower=True,
            )
            u = z[:, 0]
            w = u @ z / (u @ u)
            centered = z - u[:, None] * w
            r, b = centered[:, 1], centered[:, 2:]
            projections[tag] = (w[2:], r @ r, r @ b, b.T @ b)
        sharp = np.isin(hosts, list(masks(self.labels)["sharp"]))
        goals = {
            "benchmark": 11.25 * np.log10(1.032),
            "weak": 11.25 * np.log10(1.016) * (projections["positional"][0] @ sharp),
        }
        for width, protect in [("1", "no"), ("1", "yes"), ("1.144", "yes")]:
            cases = {
                (r["order"], r["target"]): r
                for r in rows
                if r["width"] == width and r["require_pairs_screened"] == protect
            }
            counts = dict.fromkeys(cases, 0)
            winners = {}
            n = 0
            off = set(self.data.pairs) if protect == "yes" else set()
            for field, m in by_first_screened(self.data, hosts, F(width), off):
                n += len(m)
                for tag, (w, baseline, p, a) in projections.items():
                    weight = m @ w
                    beta = m @ p
                    norm = np.sum((m @ a) * m, axis=1)
                    for key, c in goals.items():
                        k = (tag, key)
                        if k not in cases:
                            continue
                        x = c / weight
                        possible = x <= 11.25 * np.log10(1.15)
                        counts[k] += int(possible.sum())
                        if possible.any():
                            scores = np.where(
                                possible, baseline - 2 * x * beta + x * x * norm, np.inf
                            )
                            j = scores.argmin()
                            if k not in winners or scores[j] < winners[k][0]:
                                winners[k] = (scores[j], field, m[j].copy())
            for k, row in cases.items():
                with self.subTest(case=k, width=width, protect=protect):
                    self.assertEqual(n, int(row["field_masks"]))
                    self.assertEqual(counts[k], int(row["within_cap"]))
                    if not counts[k]:
                        self.assertEqual(row["active_hosts"], "")
                        continue
                    score, field, m = winners[k]
                    self.assertIn(field, row["field"].split())
                    self.assertEqual(
                        list(np.asarray(hosts)[m.astype(bool)]),
                        row["active_hosts"].split(),
                    )
                    self.assertAlmostEqual(
                        score, float(row["profile_chi2"]), delta=6e-10
                    )
                    d = design @ m
                    check = whiten(
                        self.y - float(row["step_mag"]) * d, self.orders[k[0]].cov
                    )
                    self.assertAlmostEqual(check[2], score, delta=1e-8)

    def test_minimax_by_independent_permutation_scoring(self):
        from itertools import permutations

        table = self.minima
        self.assertEqual(table, (HERE / "minimax.csv").read_text())
        hosts = sorted(set(self.labels))
        h = np.equal.outer(self.labels, hosts).astype(float)
        goal = targets(self.orders["positional"])
        for row in csv.DictReader(io.StringIO(table)):
            c = float(goal["weak" if row["target"] == "weak" else "sharp"][0])
            protected = (
                set(self.data.pairs)
                if row["require_pairs_screened"] == "yes"
                else set()
            )
            chosen = np.isin(hosts, row["active_hosts"].split()).astype(float)
            critical = row["critical"]
            limit = float(row[critical])
            for tag, order in self.orders.items():
                inverse = np.linalg.solve(order.cov, np.eye(77))
                u = inverse @ np.ones(77)
                w = u / u.sum()
                p = h.T @ (inverse - np.outer(u, w))
                a = c / (w @ h @ chosen)
                self.assertLessEqual(a, 11.25 * np.log10(1.15))
                local = [
                    (g, np.array(list(permutations(self.y[g]))).T)
                    for g in order.groups
                    if len(g) > 1
                ]

                def maximum(m):
                    step = c / (m @ (h.T @ w))
                    z = m @ p
                    b = z @ self.y
                    for g, candidates in local:
                        b += (z[:, g] @ candidates).min(axis=1) - z[:, g] @ self.y[g]
                    return step**2 * np.sum((z @ h) * m, axis=1) - 2 * step * b

                here = maximum(chosen[None, :])[0]
                self.assertAlmostEqual(here, float(row[tag]), delta=6e-10)
                self.assertLessEqual(here, limit + 6e-10)
                if tag != critical:
                    continue
                # A representative score already worse than the witness cannot win.
                best = np.inf
                for field, m in by_first_screened(self.data, hosts, F(1), protected):
                    step = c / (m @ (h.T @ w))
                    delta = step**2 * np.sum((m @ (p @ h)) * m, axis=1) - 2 * step * (
                        m @ (p @ self.y)
                    )
                    keep = (step <= 11.25 * np.log10(1.15)) & (delta <= limit + 1e-8)
                    if keep.any():
                        s = maximum(m[keep])
                        i = s.argmin()
                        if s[i] < best:
                            best, mask, key = s[i], m[keep][i], field
                self.assertAlmostEqual(best, limit, delta=6e-10)
                self.assertIn(key, row["field"].split())
                np.testing.assert_array_equal(mask, chosen)

    def test_selected_axes_and_scores_from_the_release(self):
        text = attachment_table(self.data, self.orders, self.limits)
        self.assertEqual(text, (HERE / "attachments.csv").read_text())
        rows = list(csv.DictReader(io.StringIO(text)))
        self.assertEqual([int(r["index"]) for r in rows], self.indices)
        self.assertEqual([r["host"] for r in rows], self.labels)
        for tag, order in self.orders.items():
            np.testing.assert_array_equal(order.slots, [int(r[tag]) for r in rows])
        for (name, fit), row in zip(
            self.limits.items(), csv.DictReader(io.StringIO(self.minima)), strict=True
        ):
            slots = np.array([int(r[name]) for r in rows])
            original = self.orders[row["critical"]]
            groups = original.groups
            for i, index in enumerate(slots):
                if index != original.slots[i]:
                    self.assertTrue(
                        any(i in g and index in original.slots[g] for g in groups)
                    )
            np.testing.assert_array_equal(np.sort(slots), np.sort(original.slots))
            block = self.release[np.ix_(slots, slots)]
            v = (block + block.T) * 0.5
            np.testing.assert_array_equal(v, fit.covariance)
            mask = np.isin(self.labels, row["active_hosts"].split())
            np.testing.assert_array_equal(
                mask, [fit.places[h] < F(row["cut_dex"]) for h in self.labels]
            )
            a = float(fit.factor) * 11.25 * np.log10(1 + float(fit.base_x))
            self.assertAlmostEqual(a, float(row["critical_step_mag"]), delta=6e-13)
            for column, vector in [
                ("critical_null_chi2", self.y),
                ("critical_selected_chi2", self.y - a * mask),
            ]:
                self.assertAlmostEqual(
                    whiten(vector, v)[2], float(row[column]), delta=6e-10
                )

    def test_replay_checks_fresh_values_and_lock(self):
        with tempfile.TemporaryDirectory() as d:
            work = Path(d) / "study"
            limits = self.limits
            stage(work, self.data, self.orders, limits)
            np.testing.assert_array_equal(
                fits.getdata(work / "data/positional.fits"), self.cov
            )
            lock = work / "plumb.lock"
            lock.write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError, "plumb.lock"):
                verify_workspace("", work, self.data, self.orders, limits, True)
            lock.write_bytes((HERE / "reviewed.lock").read_bytes())
            with (work / "data/values.csv").open("a") as f:
                f.write("\n")
            with self.assertRaisesRegex(ValueError, "values.csv"):
                verify_workspace("", work, self.data, self.orders, limits, True)


if __name__ == "__main__":
    unittest.main()
