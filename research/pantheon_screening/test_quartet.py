"""Check the threshold geometry independently of the ten counterexamples."""

import csv
from fractions import Fraction as F
import io
import itertools
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import quartet as q


class HostCoverage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = Path(os.environ["PP_INPUTS"])
        source = Path(os.environ.get("PLUMB_SOURCE", q.DEFAULT_SOURCE))
        cls.cases, _, _ = q.reductions(directory, source)
        cls.fields = q.read_fields(directory)
        cls.names = list(cls.cases["positional"])
        cls.weights = np.array(
            [[float(w[h]) for h in cls.names] for w in cls.cases.values()]
        )
        # Exact printed units, independently of interval scaling.
        cls.low, cls.high = (
            np.array(
                [
                    [int(f[h][j] * 100000) for h in cls.names]
                    for f in cls.fields.values()
                ]
            )
            for j in (0, 2)
        )
        cls.anchors = np.array(
            [int(min(f[a][2] for a in q.ANCHORS) * 100000) for f in cls.fields.values()]
        )
        cls.cap = 11.25 * np.log10(1.15)

    def test_all_66045_choices(self):
        subsets = np.array(list(itertools.combinations(range(37), 4)))
        self.assertEqual(len(subsets), 66045)

        def block(ix):
            cut = np.minimum(self.anchors[:, None], self.high[:, ix].min(axis=2))
            can = self.low[:, None, :] < cut[:, :, None]
            can[:, np.arange(len(ix))[:, None], ix] = False
            return np.max(can @ self.weights.T, axis=0) * self.cap

        hidden = np.vstack([block(i) for i in np.array_split(subsets, 64)])
        candidates = np.where(hidden[:, 0] < float(q.POSSIBLE))[0]
        self.assertEqual(len(candidates), 1)
        only = int(candidates[0])
        self.assertEqual(set(np.array(self.names)[subsets[only]]), q.PANEL)
        self.assertAlmostEqual(max(hidden[only]), 0.04020714510535, places=12)
        self.assertAlmostEqual(np.sort(hidden[:, 0])[1], 0.0505611114, places=9)
        self.assertTrue(np.all(hidden[only] < float(q.FLOOR)))

    def test_monotone_headroom(self):
        ix = [self.names.index(h) for h in q.PANEL]
        u = (self.low < self.anchors[:, None]) @ self.weights.T
        low = self.low < np.minimum(self.high[:, ix].min(axis=1), self.anchors)[:, None]
        low[:, ix] = False
        h = low @ self.weights.T
        response = (float(q.FLOOR) - self.cap * h) / (u - h)
        self.assertAlmostEqual(response.min(), 0.00327718070329, places=12)
        self.assertGreater(float(q.FLOOR) / u.max(), 0.04736)
        for correction, threshold in (
            (q.FLOOR, 0.1600083741196),
            (q.POSSIBLE, 0.1815773408729),
        ):
            self.assertAlmostEqual(
                10 ** (float(correction) / (11.25 * h.max())) - 1, threshold, places=12
            )
        self.assertEqual(
            set(np.array(self.names)[low[np.argmax(h[:, 0])]]),
            {"N0691", "N2608", "N3583"},
        )

    def test_first_width(self):
        crossings = []
        w = self.cases["positional"]
        for rule, f in self.fields.items():
            events = []
            for host in set(self.names) - q.PANEL:
                lo, center, _ = f[host]
                width = max(
                    (center - f[a][1]) / (center - lo + f[a][2] - f[a][1])
                    for a in set(q.ANCHORS) | q.PANEL
                )
                events.append((width, host))
            total = F()
            for width, h in sorted(events):
                total += w[h]
                if total * q.MAXIMUM[1] > q.FLOOR:
                    crossings.append((width, h, rule))
                    break
        self.assertEqual(min(crossings), (q.BREAK, "N1015", "curvature_1_4"))
        f = self.fields["curvature_1_4"]
        self.assertEqual(q.responders(f, w, q.PANEL, q.BREAK), {"N3583"})
        self.assertEqual(
            q.responders(f, w, q.PANEL, q.BREAK + F(1, 10**18)), {"N3583", "N1015"}
        )

    def test_each_example(self):
        w = self.cases["positional"]
        rows = list(csv.DictReader(io.StringIO(q.certificate(self.fields, w))))
        self.assertEqual(len(rows), 11)
        for i, row in enumerate(rows):
            key, *names = row["id"].split("_")
            rule = "_".join([key, *names[:2]])
            active = set(names[2:])
            threshold = F(row["screened_high_min"]) / 4000000
            c = F("1.025") if i == 10 else F(1)
            f = self.fields[rule]
            for h in set(w) | set(q.ANCHORS):
                lo, m, hi = f[h]
                possible = m + c * ((lo if h in active else hi) - m)
                self.assertEqual(possible < threshold, h in active)
            weight = sum(w[h] for h in active)
            x = 10 ** (float(q.POSSIBLE / weight) / 11.25) - 1
            self.assertTrue(0 < x < 0.15)
            self.assertAlmostEqual(
                float(weight) * 11.25 * np.log10(1 + x), 0.048, places=14
            )
        self.assertGreater(len(q.sufficient_cases(set(w), q.EXAMPLES[:-1])), 1)

    def test_lock_inputs(self):
        data = {
            "limits": q.bounds(self.fields, self.cases),
            "masks": q.certificate(self.fields, self.cases["positional"]),
        }
        self.assertEqual(data["limits"], (q.HERE / "quartet.csv").read_text())
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "study"
            q.stage(root, data)
            q.stage(root, data, True)
            path = root / "aggregate.plumb"
            path.write_text(path.read_text().replace("0.048 mag", "0.049 mag"))
            with self.assertRaisesRegex(ValueError, "equations"):
                q.stage(root, data, True)


if __name__ == "__main__":
    unittest.main()
