"""Can a bounded function of assigned abundance hide a full stellar vector?"""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
import itertools
import math
from pathlib import Path
import shutil

import numpy as np
from scipy import linalg
from scipy.optimize import linprog

from anchors import ALL, ANCHORS as EXTRA, load
from balance import HERE, exact_solve, require
from influence import (
    GRID,
    NAMES,
    STARS,
    axis,
    certified,
    directions,
    integral,
    stage_operator,
    system,
    verify_projection,
    verify_run,
)
from geometric import ANCHORS, DEFAULT_SOURCE, PANEL, WIDTH, interval, read_fields
from colour import packed


LOW, HIGH = F("4.11"), F("5.17")
BITS = 37
BIAS = F("0.003")
ERROR = F(2, 10**12)
BOTH = (1027, 2662)
RANK = ((2225, 2380), (2352, 2374))
# Lower bounds in 10^-8 mag. The last column names a field for the upper
# witness. An empty field denotes a one-sided bound on a necessary shift.
CASES = (
    ("pub_floor", "0.0427", ("positional",), WIDTH, (1272492, 7113971), ()),
    ("map_floor", "0.01424", NAMES[1:], WIDTH, (35080, 118739), ()),
    (
        "pub_printed",
        "0.048",
        ("positional",),
        F(1),
        (1511906, 9571389),
        ("acceleration_0_4", "acceleration_1_4"),
    ),
    (
        "pub_wide",
        "0.048",
        ("positional",),
        WIDTH,
        (1506212, 8376750),
        ("potential_0_4", "acceleration_0_4"),
    ),
    (
        "q00_printed",
        "0.0146",
        ("q00",),
        F(1),
        (61171, 239569),
        ("potential_0_4", "potential_0_4"),
    ),
    (
        "q00_wide",
        "0.0146",
        ("q00",),
        WIDTH,
        (51634, 239569),
        ("potential_0_4", "potential_0_4"),
    ),
)
SCALE = 10**8


@dataclass(frozen=True)
class Design:
    names: tuple
    extrema: dict
    pairs: tuple
    rows: dict
    size: int


def catalogue(r22, size):
    host, note, values = load(r22)
    require(size in BOTH, "wrong sample size")
    names = tuple(sorted(set(map(str, host[:STARS])))) + EXTRA
    take = np.isin(host, ALL if size == BOTH[0] else names) & (note != "GRND")
    p, z = (integral(values[:, j][take], BITS) for j in (0, 2))
    k = np.rint(values[take, 1] * 100).astype(int)
    np.testing.assert_array_equal(k / 100, values[take, 1])
    rows = {
        int(i): (str(host[i]), int(u), int(v), int(w))
        for i, u, v, w in zip(np.flatnonzero(take), p, k, z, strict=True)
    }
    by_host, by_z = defaultdict(set), defaultdict(set)
    for h, _, _, metal in rows.values():
        by_z[metal].add(h)
        by_host[h].add(F(metal, 1 << BITS))
    pairs = sorted(
        {
            pair
            for group in by_z.values()
            for pair in itertools.combinations(sorted(group), 2)
        }
    )
    expected = (948, 4) if size == BOTH[0] else (2534, 38)
    require(
        len(rows) == size and (len(by_z), len(pairs)) == expected,
        "catalogue support changed",
    )
    diffs = []
    for i, j in RANK:
        a, b = rows[i], rows[j]
        require(a[0] == b[0] == "N4258" and a[3] == b[3], "lost anchor pair")
        diffs.append((a[1] - b[1], a[2] - b[2]))
    (a, b), (c, d) = diffs
    require(a * d != b * c, "anchor rank loss")
    require(
        rows[1173][0] == "N3583"
        and rows[2471][0] == "N4258"
        and rows[1173][3] == rows[2471][3],
        "missing cross-host metallicity tie",
    )
    require(
        max(abs(z) for values in by_host.values() for z in values) < F("0.4"),
        "abundance range",
    )
    return Design(
        names,
        {h: (min(v), max(v)) for h, v in sorted(by_host.items())},
        tuple(pairs),
        rows,
        size,
    )


def weights(names, rows, vectors):
    require(
        len(vectors) == 1 + len(NAMES) and len(rows) == 2662, "wrong influence count"
    )
    require(F(1, 10**12) + F(517 * STARS, 200 * GRID) < ERROR, "rounding allowance")
    result = {}
    for key, vec in zip(NAMES, vectors[1:], strict=True):
        require(
            len(vec) == STARS and sum(map(abs, vec)) < 3 * GRID, "wrong influence rows"
        )
        tot = defaultdict(int)
        for i, v in enumerate(vec):
            tot[rows[i][0]] += v * (517 if v >= 0 else 411)
        require(
            set(tot) == set(names[:-2]) and min(tot.values()) > 0,
            "wrong calibration support",
        )
        result[key] = {h: F(v, 100 * GRID) for h, v in tot.items()}
    return result


def field_order(names, data, width):
    edges = {h: interval(data[h], width) for h in set(names) | set(ANCHORS)}
    cap = min(edges[a][1] for a in ANCHORS)
    off = {h for h in names if edges[h][0] >= cap} | set(EXTRA)
    # g_i <= g_j is necessary even when the two endpoints touch.
    order = [
        (i, j)
        for i in names
        if i not in off
        for j in names
        if i != j and edges[i][0] >= edges[j][1]
    ]
    return edges, off, order


@dataclass
class Program:
    names: tuple
    limits: tuple
    rows: list
    bounds: list
    height: F

    def solve(self, objective, witness=False):
        cap = F(3, 20) if witness else F(1)
        limits = [
            (lo, min(cap, hi) if name.startswith("g_") else hi)
            for name, (lo, hi) in zip(self.names, self.limits, strict=True)
        ]
        m = np.zeros((len(self.rows), len(self.names)))
        for i, row in enumerate(self.rows):
            for j, v in row.items():
                m[i, j] = float(v)
        c = [objective.get(k[2:], 0) if k.startswith("g_") else 0 for k in self.names]
        res = linprog(
            -np.array(c, float),
            A_ub=m,
            b_ub=np.asarray(self.bounds, float),
            bounds=np.array(limits, float),
            method="highs-ds",
            options={
                "primal_feasibility_tolerance": 1e-10,
                "dual_feasibility_tolerance": 1e-10,
            },
        )
        require(res.success, res.message)
        return res, c, m, limits

    def upper(self, objective):
        """Price the inequalities, then pay every dual residual at its worst box endpoint."""
        res, c, _, limits = self.solve(objective)
        total = F(0)
        for raw, row, b in zip(
            res.ineqlin.marginals, self.rows, self.bounds, strict=True
        ):
            if raw < 0:
                price = F(-float(raw))
                total += price * b
                for j, v in row.items():
                    c[j] -= price * v
        return (
            ERROR
            + total
            + sum(max(v * lo, v * hi) for v, (lo, hi) in zip(c, limits, strict=True))
        )

    def point(self, objective):
        """Recover one feasible rational vertex. Optimality is unnecessary."""
        res, c, _, limits = self.solve(objective, True)
        rows = [self.rows[i] for i in np.flatnonzero(res.ineqlin.residual < 1e-9)]
        rhs = [self.bounds[i] for i in np.flatnonzero(res.ineqlin.residual < 1e-9)]
        for j, (v, ends) in enumerate(zip(res.x, limits, strict=True)):
            for e in set(ends):
                if abs(v - float(e)) < 1e-9:
                    rows.append({j: F(1)})
                    rhs.append(e)
        matrix = np.array([[r.get(j, 0) for j in range(len(c))] for r in rows], float)
        _, _, perm = linalg.qr(matrix.T, pivoting=True, mode="economic")
        chosen = perm[: len(c)]
        scale = (1 << BITS) * 100
        x = exact_solve(
            [[rows[i].get(j, 0) * scale for j in range(len(c))] for i in chosen],
            [rhs[i] * scale for i in chosen],
        )
        require(
            all(lo <= v <= hi for v, (lo, hi) in zip(x, limits, strict=True)),
            "vertex outside box",
        )
        require(
            all(
                sum(a * x[j] for j, a in r.items()) <= b
                for r, b in zip(self.rows, self.bounds, strict=True)
            ),
            "vertex violates response inequality",
        )
        return dict(zip(self.names, x, strict=True)), sum(
            a * v for a, v in zip(c, x, strict=True)
        ) - ERROR


def program(design, data, width, height):
    require(0 <= height <= F("0.2"), "height beyond proved range")
    names = (
        tuple("g_" + h for h in design.names)
        + tuple("d_" + h for h in design.extrema)
        + ("a", "b")
    )
    loc = {n: j for j, n in enumerate(names)}
    _, off, order = field_order(design.names, data, width)
    low, high = design.extrema["N4258"]
    require(abs(high) < F("0.02") and high - low > F("0.20"), "need anchor span")
    # A missing host cannot carry a larger response than every measured one.
    require(
        set(PANEL) <= set(design.extrema)
        and all(
            h in off
            or h in design.extrema
            or any(i == h and j in PANEL for i, j in order)
            for h in design.names
        ),
        "uncapped unmeasured host",
    )
    limits = tuple((F(0), F(int(h not in off))) for h in design.names)
    limits += ((-2 * BIAS, 2 * BIAS),) * len(design.extrema) + (
        (F(-1), F(1)),
        (F(-4), F(4)),
    )
    rows, bounds = [], []

    def add(terms, bound=F(0)):
        rows.append({loc[k]: F(v) for k, v in terms.items()})
        bounds.append(bound)

    for i, j in order:
        add({"g_" + i: 1, "g_" + j: -1})
    for h, ext in design.extrema.items():
        for z in ext:
            add({"g_" + h: LOW, "d_" + h: 1, "a": -1, "b": -z}, 2 * height)
            add({"g_" + h: -HIGH, "d_" + h: -1, "a": 1, "b": z}, 2 * height)
    for i, j in design.pairs:
        for u, v in ((i, j), (j, i)):
            add({"g_" + u: LOW, "d_" + u: 1, "g_" + v: -HIGH, "d_" + v: -1})
    return Program(names, limits, rows, bounds, height)


def realize(design, data, width, height, point):
    """Exhibit each field value and each common abundance correction."""
    edges, _, _ = field_order(design.names, data, width)
    g = {h: point.get("g_" + h, F(0)) for h in edges}
    # All higher-response objects must lie strictly below the current one.
    breaks = sorted({t for pair in edges.values() for t in pair})
    eps = min(v - u for u, v in itertools.pairwise(breaks)) / (len(g) + 1)
    last = min(breaks) - eps
    chosen = {}
    for value in sorted(set(g.values()), reverse=True):
        group = [h for h in g if g[h] == value]
        peak = last + eps
        for h in group:
            u, v = edges[h]
            chosen[h] = max(u, last + eps)
            require(chosen[h] <= v, "infeasible sequence of field levels")
            peak = max(peak, chosen[h])
        last = peak
    require(
        all(g[h] == 0 for h in ANCHORS)
        and not any(g[i] < g[j] and chosen[i] <= chosen[j] for i in g for j in g),
        "not a single monotone response",
    )
    require(
        min(g.values()) >= 0
        and max(g.values()) <= F(3, 20)
        and F(115, 100) ** 50 > 10**3,
        "enhancement outside stellar grid",
    )
    displacements = {}
    for host, _, _, m in design.rows.values():
        shift = point["d_" + host]
        require(abs(shift) <= 2 * BIAS, "excess host bias")
        centre = point["a"] + point["b"] * F(m, 1 << BITS)
        lo, hi = displacements.get(m, (centre - 2 * height, centre + 2 * height))
        displacements[m] = (
            max(lo, LOW * g[host] + shift),
            min(hi, HIGH * g[host] + shift),
        )
    require(
        all(lo <= hi for lo, hi in displacements.values()), "empty stellar intersection"
    )
    values = {z: lo for z, (lo, _) in displacements.items()}
    for h, _, _, m in design.rows.values():
        shift = values[m] - point["d_" + h]
        require(
            LOW * g[h] <= shift <= HIGH * g[h]
            and abs(values[m] - point["a"] - point["b"] * F(m, 1 << BITS))
            <= 2 * height,
            "invalid stellar coefficient or calibration",
        )
    return chosen, values


def summaries(catalogues, fields, coefficients):
    require(len(fields) == 15 and tuple(coefficients) == NAMES, "incomplete family")
    margin = F(1, 10**10)
    table, checks = [], []
    for n, size in enumerate(BOTH):
        design = catalogues[size]
        require(design.size == size, "wrong stellar design")
        for case, value, keys, width, lo, wit in CASES:
            tag = f"{case}_{size}"
            c, height = F(value), F(lo[n], SCALE)
            total = 0
            for field, data in fields.items():
                model = program(design, data, width, height)
                for key in keys:
                    upper = model.upper(coefficients[key])
                    require(
                        upper < c - margin, f"unproved lower limit {tag} {key} {field}"
                    )
                    tick = math.ceil(upper / margin)
                    require(0 < tick * margin < c, "invalid outward rounding")
                    checks.append(
                        [
                            f"{tag}_{key}_{field}",
                            size,
                            lo[n],
                            value,
                            f"0.{tick:010d}",
                        ]
                    )
                    total += 1
            if wit:
                upper_h = height + F(1, SCALE)
                model = program(design, fields[wit[n]], width, upper_h)
                point, lower = model.point(coefficients[keys[0]])
                require(lower > c + margin, "unproved upper witness " + tag)
                realize(design, fields[wit[n]], width, upper_h, point)
            table.append(
                [
                    tag,
                    size,
                    value,
                    total,
                    format(float(height), ".8f"),
                    format(float(upper_h), ".8f") if wit else "",
                    wit[n] if wit else "",
                ]
            )
    require(len(checks) == 270 and len(table) == 12, "wrong proof size")
    return packed("id stars C states lower_mag upper_mag witness_field", table), checks


def stage(work, design, checks, replay):
    folder = work / "data"
    template = (HERE / "coincidence.plumb.in").read_bytes()
    if not replay:
        folder.mkdir(parents=True)
        (work / "coincidence.plumb").write_bytes(template)
    require(
        (work / "coincidence.plumb").read_bytes() == template,
        "wrong coincidence template",
    )
    # Keep one row from each endpoint of the two rank pairs and a target/control tie.
    selected = [
        [f"r{i}", i, *design.rows[i][1:]]
        for i in [*itertools.chain.from_iterable(RANK), 1173, 2471]
    ]
    for stem, names, rows in [
        ("trials", "id stars tick need upper", checks),
        ("ties", "id row logp colour metal", selected),
    ]:
        path = folder / (stem + ".csv")
        content = packed(names, rows)
        if not replay:
            axis(
                folder,
                stem + "_axis",
                [r[0] for r in rows],
                "coincidence.design",
                "Dimensionless",
            )
            path.write_text(content)
        require(content == path.read_text(), "unreviewed " + stem)


def run(binary, root, r22, pp, work, replay):
    x, v, keep = system(r22)
    if not replay:
        stage_operator(work / "fit", x, v, keep)
    verify_projection(verify_run(work / "fit", binary, root, "projection", replay))
    hosts, dirs = directions(pp, root)
    panels = {s: catalogue(r22, s) for s in BOTH}
    full = panels[2662]
    require(
        tuple(hosts) == full.names[:-2]
        and all(full.rows[i] == row for i, row in panels[1027].rows.items()),
        "inconsistent calibration and design",
    )
    coefs = weights(full.names, full.rows, certified(x, v, dirs))
    summary, checks = summaries(panels, read_fields(pp), coefs)
    require(
        summary == (HERE / "coincidence.csv").read_text(), "wrong sensitivity summary"
    )
    stage(work / "bounds", full, checks, replay)
    results = verify_run(work / "bounds", binary, root, "coincidence", replay)
    require(len(results) == 8, "wrong number of native checks")
    print("Verified 270 upper bounds, eight full-vector witnesses and both designs.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
    p.add_argument("pp", type=Path)
    p.add_argument("work", type=Path)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    run(
        Path(binary).resolve(),
        args.source.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.work.resolve(),
        args.replay,
    )
