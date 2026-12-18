"""Test a common radial and transverse scale in the measured DR1 multipoles."""

import csv
from dataclasses import dataclass
from itertools import pairwise

import h5py
import numpy as np

from checks import points
from cluster_peaks import CATALOGS, SETS, baseline
from cross_survey import intersect, join_intervals
from joint import MAIN, ratio
from peaks import Q
from releases import CHECKSUM, DR1_BASE, MODELS, PREFIX, SUMS, need, options, write
from reserve import NONE


def table(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def convention(args):
    # Convert the dimensionless trial amplitude to the coordinates of the DR1
    # likelihood. No absolute sound horizon for candidate histories is supplied.
    lines = need(args, DR1_BASE, SUMS, CHECKSUM).read_text().splitlines()
    rows = []
    for line in lines:
        digest, path = line.split()
        if not path.startswith(PREFIX):
            continue
        with h5py.File(need(args, DR1_BASE, path, digest)) as f:
            g = f["observable/shapefit"]
            z = g.attrs["zeff"]
            v = g["qiso"].attrs["DV_over_rd_fid"]
        r, d = baseline(z)
        rows.append([z, v, (v / np.cbrt(z * r * d * d)).item()])
    rows.sort()
    if (
        len(rows) != 6
        or abs(rows[2][0] - 0.706) > 0.001
        or np.ptp([v[2] for v in rows]) > 0.006
    ):
        raise ValueError("DR1 dilation")
    return rows


def linear(z):
    if np.min(z) < Q[0] - 1.0e-11 or np.max(z) > Q[-1] + 1.0e-11:
        raise ValueError("outside response grid")
    i = np.clip(np.searchsorted(Q, z, side="right") - 1, 0, len(Q) - 2)
    f = (z - Q[i]) / (Q[i + 1] - Q[i])
    return i, np.clip(f, 0, 1)


def bilinear(grid, a, b):
    i, r = linear(a)
    j, s = linear(b)
    return (1 - r) * ((1 - s) * grid[i, j] + s * grid[i, j + 1]) + r * (
        (1 - s) * grid[i + 1, j] + s * grid[i + 1, j + 1]
    )


def segments(knots, left, mid, right):
    # On each continuous ray piece the bilinear surface is quadratic.
    A = 2 * (left + right - 2 * mid)
    B = right - left - A
    whole = (np.maximum(left, right) <= 0) & (A >= 0)
    empty = (np.minimum(left, right) > 0) & (A <= 0)
    vertex = -B / np.where(abs(A) > 1.0e-14, 2 * A, 1)
    outer = (vertex <= 0) | (vertex >= 1) | (abs(A) <= 1e-14)
    empty |= (np.minimum(left, right) > 1e-12) & outer
    whole |= (np.maximum(left, right) < -1e-12) & outer
    good = np.flatnonzero(whole)
    pieces = []
    for run in np.split(good, np.flatnonzero(np.diff(good) > 1) + 1):
        if len(run):
            pieces.append((knots[run[0]], knots[run[-1] + 1]))
    for j in np.flatnonzero(~(whole | empty)):
        a, b, c = A[j], B[j], left[j]
        d = b * b - 4 * a * c
        if abs(a) < 1.0e-14:
            roots = [] if abs(b) < 1.0e-14 else [-c / b]
        elif d < 0:
            roots = []
        else:
            w = -0.5 * (b + np.copysign(np.sqrt(d), b))
            roots = [w / a, c / w] if w else [0.0]
        x0, x1 = knots[j : j + 2]
        cuts = sorted([0.0, *[p for p in roots if 0 < p < 1], 1.0])
        for lo, hi in pairwise(cuts):
            t = 0.5 * (hi + lo)
            if (a * t + b) * t + c <= 0:
                pieces.append((x0 + lo * (x1 - x0), x0 + hi * (x1 - x0)))
        for p in cuts:
            if abs((a * p + b) * p + c) < 1e-11:
                pt = x0 + p * (x1 - x0)
                pieces.append((pt, pt))
    return join_intervals(pieces)


@dataclass
class Surface:
    tag: str
    z: float
    grid: np.ndarray
    cuts: dict

    def domain(self, p, q):
        return Q[0] / min(p, q), Q[-1] / max(p, q)

    def allowed(self, p, q, n):
        lo, hi = self.domain(p, q)
        if hi < lo:
            return []
        if hi == lo:
            return (
                [(lo, hi)]
                if bilinear(self.grid, p * lo, q * lo) <= self.cuts[n]
                else []
            )
        x = np.unique(np.clip(np.r_[Q / p, Q / q], lo, hi))
        t = np.r_[x, (x[1:] + x[:-1]) / 2]
        val = bilinear(self.grid, t * p, t * q) - self.cuts[n]
        return segments(x, val[: len(x) - 1], val[len(x) :], val[1 : len(x)])


def surfaces(out, variant="base"):
    peaks = table(out / "cluster_peaks.csv")
    tiles = table(out / "cluster_tiles.csv")
    info = {r["tracer"]: r for r in peaks if r["fit"] == variant}
    if set(info) != set(CATALOGS):
        raise ValueError("tracer inventory")
    for tag, d in info.items():
        cells = [r for r in tiles if r["tracer"] == tag and r["fit"] == variant]
        if not np.array_equal(Q, np.array([r["parallel"] for r in cells], float)):
            raise ValueError("coordinate order")
        values = np.array(
            [[r[f"perp_{j}"] for j in range(150, 251)] for r in cells], float
        )
        limits = {n: float(d[f"cut{n}"]) for n in (4, 6)}
        if (
            not np.isfinite(values).all()
            or values.min() != 0
            or not 0 < limits[4] <= limits[6]
        ):
            raise ValueError("loss or mock threshold")
        yield Surface(tag, float(d["z"]), values, limits)


def proposals(out, sample):
    for name, point in points(out, sample, NONE).items():
        yield "no_rulers", name, point.model, point.theta, None
    for row in table(out / "accommodation.csv"):
        if row["sample"] == sample and row["result"] == "witness":
            theta = np.array(
                [
                    float(row[k])
                    for k in ["h", *[f"p{i}" for i in range(1, 13)]]
                    if row[k]
                ]
            )
            k = row["model"]
            yield "constrained", k, MODELS[k], theta, float(row["amplitude"])


def evaluate(profiles, x, y, n):
    maxlo = 0
    minhi = np.inf
    valid = [(0.0, np.inf)]
    individual = []
    for g, p, q in zip(profiles, x, y, strict=True):
        lo, hi = g.domain(p, q)
        maxlo, minhi = max(lo, maxlo), min(hi, minhi)
        pieces = g.allowed(p, q, n)
        if not pieces:
            individual.append(g.tag)
        valid = intersect(valid, pieces)
    if not valid:
        return (
            "off_grid" if maxlo > minhi else "no_witness",
            0,
            "",
            "",
            "",
            "|".join(individual),
        )
    l, r = max(valid, key=lambda z: z[1] - z[0])
    B = (l + r) * 0.5
    if (
        max(
            bilinear(g.grid, B * p, B * q) - g.cuts[n]
            for g, p, q in zip(profiles, x, y, strict=True)
        )
        > 1.0e-8
    ):
        raise ValueError("scale witness")
    return "witness", len(valid), l, r, B, ""


def run(args):
    conv = convention(args)
    write(
        args.out / "cluster_convention.csv",
        "z DV_fid amplitude",
        [[format(x, ".17g") for x in r] for r in conv],
    )
    surf = {p.tag: p for p in surfaces(args.out)}
    reports, anchors = [], []
    for panel, keys in SETS.items():
        profiles = [surf[k] for k in keys]
        n = len(profiles)
        z = np.array([p.z for p in profiles])
        r0, I0 = baseline(z)
        for s in MAIN:
            for tag, k, m, t, A in proposals(args.out, s):
                r, I = m.evaluate(z, t)
                a, b = r / r0, I / I0
                status = evaluate(profiles, a, b, n)
                fixed = []
                if A is not None:
                    for d, p, q in zip(profiles, a, b, strict=True):
                        al = A * p / conv[2][2]
                        be = A * q / conv[2][2]
                        gridok = Q[0] <= min(al, be) <= max(al, be) <= Q[-1]
                        if gridok:
                            cost = bilinear(d.grid, al, be)
                            other = [
                                bilinear(d.grid, A * p / f, A * q / f)
                                if Q[0]
                                <= A * min(p, q) / f
                                <= A * max(p, q) / f
                                <= Q[-1]
                                else np.inf
                                for _, _, f in conv
                            ]
                            if not np.isfinite(other).all():
                                raise ValueError("sensitive to convention domain")
                            result = "within" if cost <= d.cuts[n] else "outside"
                            row = [cost, min(other), max(other)]
                        else:
                            result = "off_grid"
                            row = [""] * 3
                        if result != "within":
                            fixed.append(d.tag)
                        anchors.append(
                            [panel, s, k, d.tag, A, al, be, d.cuts[n], result, *row]
                        )
                reports.append(
                    [
                        panel,
                        s,
                        tag,
                        k,
                        ratio(m, t),
                        *status,
                        A if A is not None else "",
                        "|".join(fixed),
                    ]
                )
    write(
        args.out / "cluster_scales.csv",
        "panel sample training model R status pieces low high witness no_ray original_A failures",
        reports,
    )
    write(
        args.out / "cluster_anchors.csv",
        "panel sample model tracer A parallel transverse cut outcome loss min_loss max_loss",
        anchors,
    )


if __name__ == "__main__":
    run(options())
