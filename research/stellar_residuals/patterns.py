"""Find the best binary host patterns at a prescribed mean shift, retrospectively."""

import csv
from dataclasses import dataclass
from fractions import Fraction as F
import io
from math import ceil, floor

import numpy as np

from catalogue import ANCHORS, decimal, interval
from metric import brightening, integers
from orders import extrema, rematch, targets

SCALE = 10**12
RESOLUTION = 1000


@dataclass(frozen=True)
class Family:
    field: str
    required: list
    optional: list

    def members(self, code):
        return self.required + [
            j for i, j in enumerate(self.optional) if code & (1 << i)
        ]

    def quadratic(self, a):
        """Populate m' A m for every subset by adding one optional host at a time."""
        values = np.empty(1 << len(self.optional), dtype=np.int64)
        values[0] = a[np.ix_(self.required, self.required)].sum()
        for i, j in enumerate(self.optional):
            n = 1 << i
            cost = values[n : 2 * n]
            cost[0] = a[j, j] + 2 * a[j, self.required].sum()
            for k, h in enumerate(self.optional[:i]):
                size = 1 << k
                cost[size : 2 * size] = cost[:size] + 2 * a[j, h]
            cost += values[:n]
        return values


def families(fields, hosts, width, screened):
    off = set(ANCHORS) | screened
    for name, f in fields.items():
        edges = {h: interval(f[h], width) for h in set(hosts) | off}
        if len({edges[h][0] for h in hosts}) != len(hosts):
            raise ValueError("the enumeration needs distinct host lower edges")
        ceiling = min(edges[a][1] for a in off)
        for h in hosts:
            # h is the unique responder with the greatest lower edge.
            low = edges[h][0]
            if h in off or low >= ceiling:
                continue
            fixed = [i for i, g in enumerate(hosts) if g == h or edges[g][1] <= low]
            options = [
                i
                for i, g in enumerate(hosts)
                if g not in off and edges[g][0] < low < edges[g][1]
            ]
            yield Family(name, fixed, options)


def rounded(low, high, den):
    """Enclose every coefficient in [n, n+2]/SCALE. Bound all intermediate sums."""
    n = low * SCALE // den
    if np.any(low > high) or np.any(high * SCALE > (n + 2) * den):
        raise ValueError("insufficient precision for a coefficient")
    if (np.abs(n).sum() + 2 * n.size) * RESOLUTION >= 2**63:
        raise ValueError("unsafe integer dimensions")
    if not np.array_equal(n, n.T):
        raise ValueError("asymmetric quadratic")
    return n.astype(np.int64)


def coefficients(data, order, hosts, goal, permutation=None):
    """Return lower integer matrices for W² and W² times the change in Q."""
    metric = order.metric
    h = np.array([[int(g == k) for k in hosts] for g in data.names], dtype=object)
    v, s = integers(data.y)
    if permutation is not None:
        v = v[permutation]
    p = h.T @ metric.projected
    w = h.T @ metric.numerator
    if min(w) <= 0 or sum(w) != metric.total:
        raise ValueError("expected strictly positive host weights")
    weight = np.outer(w, w)
    # Work with one denominator for the two terms C² d' P d and -2 C W d' P y.
    k = 10**17
    lo, hi = floor(goal[0] * k), ceil(goal[1] * k)
    quadratic = (p @ h) * (metric.total * s)
    cross = np.outer(w, p @ v)
    linear = -(cross + cross.T) * k
    den = metric.total**2 * s * k**2
    bounds = [
        metric.scale
        * (f(quadratic * lo**2, quadratic * hi**2) + f(linear * lo, linear * hi))
        for f in (np.minimum, np.maximum)
    ]
    return rounded(weight, weight, metric.total**2), rounded(*bounds, den)


def score_bounds(family, matrices, goal):
    """Enclose the change on every cap-feasible mask in units of 1/RESOLUTION."""
    w, q = matrices
    error = 2 * w.size
    cap = brightening("0.15")
    need_lo = floor(SCALE * (goal[0] / cap[1]) ** 2)
    need_hi = ceil(SCALE * (goal[1] / cap[0]) ** 2)
    den = family.quadratic(w)
    ok = den >= need_hi
    if np.any(~ok & (den + error >= need_lo)):
        raise ValueError("ambiguous response cap")
    indices = np.flatnonzero(ok)
    if not len(indices):
        return indices, indices, indices
    d = den[indices]
    n = family.quadratic(q)[indices]
    lower = RESOLUTION * n // np.where(n < 0, d, d + error)
    upper = RESOLUTION * (n + error) // np.where(n + error < 0, d + error, d) + 1
    return indices, lower, upper


def search(families, matrices, goal):
    """Compare every possible mask, retaining all intervals overlapping the best."""
    total = available = 0
    best, possible = None, []
    for family in families:
        total += 1 << len(family.optional)
        indices, lower, upper = score_bounds(family, matrices, goal)
        if not len(indices):
            continue
        available += len(indices)
        limit = int(upper.min())
        if best is None or limit < best:
            best = limit
            possible = [p for p in possible if p[0] <= best]
        for j in np.flatnonzero(lower <= best):
            members = tuple(sorted(family.members(int(indices[j]))))
            possible.append((int(lower[j]), members, family.field))
    if not possible:
        return total, available, None
    if len({p[1] for p in possible}) != 1:
        raise ValueError("integer bounds do not isolate a unique best pattern")
    return total, available, (possible[0][1], sorted(p[2] for p in possible))


def pattern_table(data, orders):
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(
        [
            "order",
            "target",
            "width",
            "require_pairs_screened",
            "field_masks",
            "within_cap",
            "field",
            "responders",
            "weight",
            "step_mag",
            "profile_chi2",
            "change_min",
            "change_max",
            "active_hosts",
        ]
    )
    hosts = sorted(set(data.names))
    goals = targets(orders["positional"])
    scenarios = [
        ("1", False, ["benchmark", "weak"]),
        ("1", True, ["benchmark", "weak"]),
        ("1.144", True, ["benchmark"]),
    ]
    for tag, order in orders.items():
        modes = {"benchmark": goals["sharp"], "weak": goals["weak"]}
        matrices = {
            key: coefficients(data, order, hosts, c) for key, c in modes.items()
        }
        for width, protect, keys in scenarios:
            screened = set(data.pairs) if protect else set()
            choices = list(families(data.fields, hosts, F(width), screened))
            for key in keys:
                goal = modes[key]
                count, n, winner = search(choices, matrices[key], goal)
                row = [tag, key, width, "yes" if protect else "no", count, n]
                if winner is None:
                    out.writerow(row + [""] * 8)
                    continue
                members, fields = winner
                active = [hosts[i] for i in members]
                d = [int(g in active) for g in data.names]
                fit = order.metric.response(data.y, d)
                step = rematch(goal, fit.weight)
                if step is None:
                    raise ValueError("pattern exceeds the cap")
                y = np.array(data.y, dtype=object)
                low, high = (
                    order.metric.response(y[p], d) for p in extrema(order, y, d)
                )
                row.extend(
                    [
                        " ".join(fields),
                        len(active),
                        decimal(fit.weight, 12),
                        decimal(step, 12),
                        decimal(fit.scores(step).profile, 9),
                        decimal(low.change(step), 9),
                        decimal(high.change(step), 9),
                        " ".join(active),
                    ]
                )
                out.writerow(row)
    return text.getvalue()
