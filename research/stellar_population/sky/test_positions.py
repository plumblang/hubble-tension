"""Independent checks for the geometric obstruction."""

from fractions import Fraction as Q
import itertools
import math
import os
from pathlib import Path
import tempfile
import unittest

import positions as sky


class Coordinates(unittest.TestCase):
    def test_collinear_and_coincident(self):
        points = [((0, 0), 3), ((2, 0), 2), ((1, 0), -1)]
        self.assertEqual(sky.spread(points), 3)
        self.assertEqual(sky.spread([((1, 1), 2), ((1, 1), -2)]), 4)
        self.assertEqual(sky.spread([((1, 0), 2), ((2, 0), 1), ((3, 0), 0)]), 0)

    def test_small_grid_against_all_triangles(self):
        pts = [(0, 0), (3, 1), (2, 4), (-2, 2), (1, 1), (1, 2)]

        def inside(p, a, b, c):
            def area(x, y, z):
                return abs(
                    x[0] * (y[1] - z[1]) + y[0] * (z[1] - x[1]) + z[0] * (x[1] - y[1])
                )

            total = area(a, b, c)
            return total and area(a, b, p) + area(b, c, p) + area(c, a, p) == total

        tris = [
            (p, a, b, c)
            for p, a, b, c in itertools.permutations(range(6), 4)
            if a < b < c and inside(pts[p], pts[a], pts[b], pts[c])
        ]
        # A two-element level set can already contain a lower collinear point.
        for p, a, b in itertools.permutations(range(6), 3):
            u, v = pts[a], pts[b]
            x, y = pts[p]
            if u < (x, y) < v and (x - u[0]) * (v[1] - u[1]) == (y - u[1]) * (
                v[0] - u[0]
            ):
                tris.append((p, a, b, b))
        for z in itertools.product(range(3), repeat=6):
            expected = max([0] + [min(z[a], z[b], z[c]) - z[p] for p, a, b, c in tris])
            self.assertEqual(sky.spread(list(zip(pts, z, strict=True))), expected)

    def test_vertices_survive_sky_errors(self):
        # Orthogonal projection of all four unit rays, followed by perspective division.
        import csv

        with (sky.HERE / "data/positions.csv").open() as stream:
            for row, minimum in zip(
                csv.DictReader(stream),
                (1.36728, 6.06700, 10.78911, 10.69447),
                strict=True,
            ):
                a, d = map(lambda x: math.radians(float(row[x])), ("a0", "d0"))

                def ray(ra, dec):
                    return (
                        math.cos(ra) * math.cos(dec),
                        math.sin(ra) * math.cos(dec),
                        math.sin(dec),
                    )

                basis = (ray(a + math.pi / 2, 0), ray(a, d + math.pi / 2), ray(a, d))

                def project(letter):
                    p = ray(*(math.radians(float(row[k + letter])) for k in ("r", "d")))
                    east, north, depth = [
                        sum(x * y for x, y in zip(p, r, strict=True)) for r in basis
                    ]
                    self.assertGreater(depth, 0.99999)
                    return tuple(math.degrees(x / depth) * 3600 for x in (east, north))

                p, *vertices = map(project, "pabc")
                distances = [
                    sky.turn(x, y, p) / math.dist(x, y)
                    for x, y in zip(vertices, vertices[1:] + vertices[:1], strict=True)
                ]
                self.assertGreater(min(distances), minimum)
                self.assertLess(min(distances), minimum + 0.00001)
                sign = Q(row["s"])
                self.assertTrue(
                    all(
                        sign * (Q(row["z" + c]) - Q(row["zp"])) >= Q(".02")
                        for c in "abc"
                    )
                )

    @unittest.skipUnless(os.environ.get("R22_INPUTS"), "pinned Table 2 required")
    def test_release(self):
        table = sky.rows(Path(os.environ["R22_INPUTS"]) / "table2.tex")
        source = sky.HERE / "data/positions.csv"
        sky.bind(table, source)
        self.assertEqual(sky.screen(table), {"N4258": 2, "N7329": 2})
        for i, j in [(2447, 2429), (2004, 2020)]:
            bad = table.copy()
            bad[i], bad[j] = bad[j], bad[i]
            with self.assertRaises(ValueError):
                sky.bind(bad, source)
        with tempfile.TemporaryDirectory() as work:
            bad = Path(work) / "positions.csv"
            bad.write_text(source.read_text().replace("-0.04", "-0.03"))
            with self.assertRaises(ValueError):
                sky.bind(table, bad)


if __name__ == "__main__":
    unittest.main()
