"""Direct and inverse rates, simultaneous coverage, primal and dual witnesses."""

import unittest
from collections import defaultdict
from itertools import pairwise
from math import exp, fsum

import numpy as np
from scipy.stats import norm

from radial_network import (
    FIDS,
    RANGES,
    SPEED,
    TARGET,
    Graph,
    Value,
    inputs,
    links,
    panels,
    upper,
)
from test_study import OUT, item, table


class Coverage(unittest.TestCase):
    def test_anchored_and_scale_free_ranges(self):
        data, c = inputs(OUT)
        self.assertEqual(len(data), 20)
        sets = dict(panels(data))
        for mode, n, l, h, rm in [
            ("free", 136, 0.55762469, 0.78798562, (0.49408470, 0.88319744)),
            ("contrasts", 495, 0.57619390, 0.76156148, (0.50865746, 0.86415012)),
        ]:
            for team, bounds in [("all", (l, h)), ("remove_neighbourhood", rm)]:
                r = item(
                    "radial_network",
                    panels=team,
                    scale=mode,
                    slope="bounded",
                    band="union95",
                )
                if team == "all":
                    self.assertEqual(int(r["n"]), n)
                value = norm.isf(0.025 / int(r["n"]))
                self.assertAlmostEqual(value, float(r["width"]), places=8)
                g = Graph(*links(sets[team], c, mode, value, RANGES["bounded"]))
                np.testing.assert_allclose(
                    g.interval(TARGET), bounds, atol=1e-8, rtol=0
                )
                g.dual_check(TARGET)
            fixed = item(
                "radial_network",
                panels="bc03",
                scale=mode,
                slope="bounded",
                band="union95",
            )
            self.assertEqual([float(fixed[k]) for k in ("low", "high")], [0.4624, 1])
            r = item(
                "radial_network",
                panels="all",
                scale=mode,
                slope="unrestricted",
                band="union95",
            )
            self.assertEqual(float(r["low"]), 0.0)
            self.assertTrue(np.isinf(float(r["high"])))
        self.assertEqual(len(table("radial_network_checks")), 5163)

    def test_rate_denominator_and_covariance(self):
        x = Value("p.0", "p", 0, False, 0.5, 10, 0.8)
        y = Value("p.1", "p", 1, False, 1.4, 4, 1.2)
        for t in (0.0, 1.0, 2.0, 3.2):
            for rho in (-0.98, 0.0, 0.83):
                c = rho * x.sd * y.sd
                u = exp(upper(x, y, t, c))
                self.assertAlmostEqual(
                    (x.value - u * y.value) ** 2,
                    t**2 * (x.sd**2 + (u * y.sd) ** 2 - 2 * u * c),
                    places=8,
                )
                self.assertGreaterEqual(u, x.value / y.value - 1.0e-14)
        self.assertIsNone(upper(x, y, 4.0, 0.0))

    def test_common_scale_break_before_shape(self):
        data, c = inputs(OUT)
        a = data["boss_plus"][1]
        b = data["dr1"][0]
        self.assertTrue(a.direct and not b.direct)
        self.assertEqual(a.z, b.z)
        q = float(
            item("radial_breaks", panels="all", scale="common", slope="bounded")[
                "minimum"
            ]
        )
        self.assertAlmostEqual(q, 1.339983066, places=8)
        self.assertAlmostEqual(
            (a.value + q * a.sd) * (b.value + q * b.sd) * FIDS / SPEED, 1.0, places=9
        )
        X = dict(panels(data))["all"]
        for e in (-1.0e-5, 1.0e-5):
            g = Graph(*links(X, c, "common", q + e, (0.0, 2.0)))
            self.assertEqual(g.d is not None, e > 0)

    def test_replay_every_archived_path_and_cycle(self):
        def key(r):
            return tuple(r[k] for k in ("panels", "scale", "slope", "band"))

        def grouped(name, fields):
            g = defaultdict(list)
            for r in table(name):
                g[tuple(r[k] for k in fields)].append(r)
            return g

        fields = ("panels", "scale", "slope")
        for path in grouped("radial_cycles", fields).values():
            self.assertLess(fsum(float(r["weight"]) for r in path), 0.0)
            self.assertTrue(
                all(l["head"] == r["tail"] for l, r in pairwise(path + [path[0]]))
            )
        conditions = {
            key(r): r for r in table("radial_network") if r["result"] == "within"
        }
        fields = (*fields, "band", "end")
        points = grouped("radial_reach", fields)
        paths = grouped("radial_paths", fields)
        self.assertEqual(set(points), set(paths))
        data, c = inputs(OUT)
        X = dict(panels(data))
        for q, path in paths.items():
            team, mode, slope, _, side = q
            limit = conditions[q[:-1]]
            v = {r["vertex"]: float(r["log_value"]) for r in points[q]}
            value = float(limit[side])
            self.assertAlmostEqual(exp(v["h0.7"] - v["h1.5"]), value, places=8)
            self.assertAlmostEqual(
                exp(
                    fsum(float(r["weight"]) for r in path)
                    * (1 if side == "high" else -1)
                ),
                value,
                places=8,
            )
            _, edges = links(X[team], c, mode, float(limit["width"]), RANGES[slope])
            self.assertLessEqual(
                max(v[e.head] - v[e.tail] - e.length for e in edges), 1.0e-8
            )


if __name__ == "__main__":
    unittest.main()
