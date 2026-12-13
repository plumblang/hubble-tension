"""Bounds on the full residual over every allowed within-host assignment."""

from collections import Counter
import csv
from dataclasses import dataclass
from fractions import Fraction as F
import io
from itertools import product
from math import factorial, isqrt, prod
from string import Template

import numpy as np

from catalogue import FIELDS, HERE, STEPS, decimal, exact, order as axis_order
from metric import Metric, brightening, integers
from assignment import partitions

MAPS = 507_227_047_723_008
CLAIMS = {"step_bounds", "fixed_contrast", "rematched_contrast"}


def assignments(directory, data):
    release = axis_order.load(directory)
    q, ambiguous = axis_order.recover(release)
    if ambiguous or q != axis_order.candidate():
        raise ValueError("unverified reference map")
    simple, mixed = partitions(release, data.indices, np.array(data.names))
    groups = simple + mixed
    if (
        [[data.indices[i] for i in g] for g in mixed] != [[11, 12], [84, 85]]
        or Counter(map(len, groups)) != {1: 10, 2: 17, 3: 7, 4: 3}
        or prod(factorial(len(g)) for g in groups) != MAPS
        or sorted(i for g in groups for i in g) != list(range(77))
    ):
        raise ValueError("unverified assignment classes")

    yield "positional", data.cov, Metric(exact(data.cov)), [], np.array(data.indices)
    indices = [q[i] for i in data.indices]
    raw = axis_order.payload(directory, "Pantheon+SH0ES_STAT+SYS.cov")
    n = len(release.rows)
    rows = np.fromstring(raw, sep=" ", count=1 + (max(indices) + 1) * n)[1:].reshape(
        -1, n
    )
    block = rows[np.ix_(indices, indices)]
    cov = (block + block.T) / 2
    metric = Metric(exact(cov))
    for bits in product((0, 1), repeat=2):
        p = np.arange(77)
        for flip, group in zip(bits, mixed, strict=True):
            if flip:
                p[group] = group[::-1]
        yield (
            "q" + "".join(map(str, bits)),
            cov[np.ix_(p, p)],
            metric.permuted(p),
            simple,
            np.array(indices)[p],
        )


@dataclass
class Projection:
    hosts: list
    counts: dict
    y: list
    cov: np.ndarray
    metric: Metric

    @classmethod
    def from_rows(cls, data, metric):
        counts = Counter(data.names)
        hosts = sorted(counts)
        membership = np.array(
            [[int(h == g) for g in data.names] for h in hosts], dtype=object
        )
        sums = membership @ metric.matrix @ membership.T
        cov = np.array(
            [
                [
                    F(sums[i, j], metric.scale * counts[h] * counts[g])
                    for j, g in enumerate(hosts)
                ]
                for i, h in enumerate(hosts)
            ],
            dtype=object,
        )
        y = [(s / counts[h]) for h, s in zip(hosts, membership @ data.y, strict=True)]
        return cls(hosts, counts, y, cov, Metric(cov))

    def mask(self, active):
        return [int(h in active) for h in self.hosts]

    def contrast(self, active):
        n = len(active)
        g = np.array(
            [
                F(1, n) if h in active else -F(1, len(self.hosts) - n)
                for h in self.hosts
            ],
            dtype=object,
        )
        if sum(g) or g @ self.mask(active) != 1:
            raise ValueError("invalid host contrast")
        return g @ self.y, g @ self.cov @ g

    def witness(self, names, active, a):
        # Lift the optimal host contrast, round it and restore exact centering.
        shifted = [y - a * d for y, d in zip(self.y, self.mask(active), strict=True)]
        v, scale = integers(shifted)
        z = self.metric.projected @ v
        coeff = {
            h: round(
                F(
                    10**7 * self.metric.scale * t,
                    scale * self.metric.total * self.counts[h],
                )
            )
            for h, t in zip(self.hosts, z, strict=True)
        }
        total = sum(coeff[h] for h in names)
        return [len(names) * coeff[h] - total for h in names]


@dataclass
class Alignment:
    tag: str
    cov: np.ndarray
    metric: Metric
    groups: list
    slots: np.ndarray
    projection: Projection
    full: dict
    means: dict


def analyze(directory, data):
    result = {}
    for tag, cov, metric, groups, slots in assignments(directory, data):
        host = Projection.from_rows(data, metric)
        full = {k: metric.response(data.y, data.mask(k)) for k in STEPS}
        means = {
            k: host.metric.response(host.y, host.mask(data.active[k])) for k in STEPS
        }
        result[tag] = Alignment(tag, cov, metric, groups, slots, host, full, means)
    return result


def targets(reference):
    benchmark = brightening("0.032")
    weak = tuple(reference.full["sharp"].weight * a for a in brightening("0.016"))
    return {k: weak if k == "weak" else benchmark for k in FIELDS}


def rematch(goal, weight):
    if weight <= 0:
        raise ValueError("expected positive response weight")
    step = tuple(g / weight for g in goal)
    cap = brightening("0.15")
    if step[0] > cap[1]:
        return None
    if step[1] > cap[0]:
        raise ValueError("ambiguous response cap")
    return step


def down(value, digits):
    return decimal(F(value * 10**digits // 1, 10**digits), digits)


def stddev(v):
    n = isqrt(v * 10**24 // 1)
    return decimal((F(n, 10**12), F(n + 1, 10**12)), 10)


def order_table(orders):
    goals = targets(orders["positional"])
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(
        [
            "order",
            "case",
            "fixed_shift_mag",
            "fixed_example_chi2",
            "fixed_host_floor",
            "rematched_step_mag",
            "rematched_example_chi2",
            "rematched_host_floor",
        ]
    )
    for order in orders.values():
        for key, fit in order.full.items():
            step = brightening(STEPS[key])
            row = [order.tag, key, decimal(tuple(fit.weight * a for a in step), 10)]
            for a in [step, rematch(goals[key], fit.weight) if key in goals else None]:
                if a is None:
                    row.extend(["above_cap" if key in goals else "", "", ""])
                    continue
                q = fit.scores(a).profile
                lower = order.means[key].scores(a).profile
                if lower[1] > q[0]:
                    raise ValueError("host projection exceeds full residual")
                if len(row) > 3:
                    row.append(decimal(a, 10))
                row.extend([decimal(q, 9), down(lower[0], 8)])
            out.writerow(row)
    return text.getvalue()


def wide_bounds(data, order, folder):
    fit = order.full["wide"]
    goal = brightening("0.032")
    matched = rematch(goal, fit.weight)
    if matched is None:
        raise ValueError("wide step no longer feasible")
    host = order.projection
    active = data.active["wide"]
    delta, variance = host.contrast(active)
    scaled = [(y + 19) * 100000 for y in data.y]
    if any(v.denominator != 1 for v in scaled):
        raise ValueError("inexact transcription of the magnitudes")
    d = data.mask("wide")
    vectors = [[1] * 77, list(map(int, scaled)), d]
    params = {"order": order.tag}
    for key, step in [("fixed", brightening(STEPS["wide"])), ("matched", matched)]:
        a = F(down(step[0], 12))
        z = host.witness(data.names, active, a)
        if not (
            sum(z) == 0
            and len(set(zip(data.names, z, strict=True))) == 37
            and all(abs(v) < 2**53 for v in z)
        ):
            raise ValueError("invalid within-host coefficients")
        gap = sum(c * (y - a * j) for c, y, j in zip(z, data.y, d, strict=True))
        den = F(z @ order.metric.matrix @ z, order.metric.scale)
        floor = down(order.means["wide"].scores(step).profile[0], 6)
        if not (
            gap > 0
            and sum(x * y for x, y in zip(z, d, strict=True)) < 0
            and den > 0
            and gap**2 > F(floor) * den
        ):
            raise ValueError("unverified dual lower bound")
        if not (a > delta and (a - delta) ** 2 / variance < F(floor)):
            raise ValueError("invalid single contrast")
        params[key + "_step"] = decimal(a, 12)
        params[key + "_lower"] = floor
        vectors.append(z)
    with (folder / f"{order.tag}_vectors.csv").open("x", newline="") as stream:
        csv.writer(stream, lineterminator="\n").writerows(vectors)
    params["w_lo"] = down(fit.weight, 14)
    params["w_hi"] = decimal(F(params["w_lo"]) + F("1e-14"), 14)
    return Template((HERE / "bounds.plumb.in").read_text()).substitute(params)


def contrast_table(data, orders):
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(
        ["order", "wide_difference_mag", "sd_mag", "fixed_floor", "rematched_floor"]
    )
    for tag, order in orders.items():
        delta, var = order.projection.contrast(data.active["wide"])
        steps = [
            brightening(STEPS["wide"]),
            rematch(brightening("0.032"), order.full["wide"].weight),
        ]
        out.writerow(
            [
                tag,
                decimal(delta, 10),
                stddev(var),
                *(down((step[0] - delta) ** 2 / var, 8) for step in steps),
            ]
        )
    return text.getvalue()


def extrema(order, y, d):
    """Permute the magnitudes within ties at fixed V. Return both attainable maps."""
    p = order.metric.projected @ np.asarray(d, dtype=object)
    low = np.arange(len(y))
    high = low.copy()
    for group in order.groups:
        if len({d[i] for i in group}) != 1:
            raise ValueError("the response must be constant within each tie")
        indices = sorted(group, key=p.__getitem__)
        values = sorted(group, key=y.__getitem__)
        low[indices] = values
        high[indices] = values[::-1]
    return low, high


def change_table(data, orders):
    goals = targets(orders["positional"])
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(
        ["order", "case", "fixed_min", "fixed_max", "rematched_min", "rematched_max"]
    )
    y = np.array(data.y, dtype=object)
    for order in orders.values():
        for key in FIELDS:
            row = [order.tag, key]
            d = data.mask(key)
            low, high = (order.metric.response(y[p], d) for p in extrema(order, y, d))
            matched = rematch(goals[key], low.weight)
            for a in [brightening(STEPS[key]), matched]:
                if a is None:
                    row.extend(["above_cap", ""])
                    continue
                left, right = low.change(a), high.change(a)
                lo = down(left[0], 8)
                hi = decimal(-F(down(-right[1], 8)), 8)
                if not (
                    left[0] <= right[0]
                    and left[1] - F(lo) < F("1e-8")
                    and F(hi) - right[0] < F("1e-8")
                ):
                    raise ValueError("unverified extrema")
                row.extend([lo, hi])
            out.writerow(row)
    return text.getvalue()


def attachment_table(data, orders, limits):
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    fits = orders | limits
    out.writerow(["index", "host", *fits])
    out.writerows(
        zip(
            data.indices, data.names, *(fit.slots for fit in fits.values()), strict=True
        )
    )
    return text.getvalue()
