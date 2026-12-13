"""Certify a fixed set of responders minimizing its worst change over all orders."""

import csv
from fractions import Fraction as F
import io
from math import ceil

import numpy as np

from catalogue import decimal
from orders import extrema, rematch, targets
from patterns import RESOLUTION, coefficients, families, score_bounds


def proposals(data):
    # These are witnesses to check, chosen after seeing the development sample.
    yield "benchmark", False, data.active["sharp"] - {"N3982"}
    yield (
        "weak",
        False,
        set(
            "N1015 N105A N1448 N2442 N2608 N3254 N3370 N3583 N4038 N4680 "
            "N5468 N5584 N5643 N7250 N7541 N7678 U9391".split()
        ),
    )
    yield "weak", True, set("N0691 N2608 N3583 N5468 N7541 N7678".split())


def worst(order, data, active, goal):
    d = [int(h in active) for h in data.names]
    y = np.array(data.y, dtype=object)
    permutation = extrema(order, y, d)[1]
    fit = order.metric.response(y[permutation], d)
    step = rematch(goal, fit.weight)
    if step is None:
        raise ValueError("witness does not meet the cap")
    return fit.change(step), permutation


def certify(data, orders, goal, off, active):
    hosts = sorted(set(data.names))
    changes = {tag: worst(o, data, active, goal) for tag, o in orders.items()}
    critical = max(changes, key=lambda tag: changes[tag][0][1])
    score, permutation = changes[critical]
    if any(v[0][1] >= score[0] for tag, v in changes.items() if tag != critical):
        raise ValueError("ambiguous worst orientation")
    # Any competitor must do at least as well at this one attainable map.
    order = orders[critical]
    matrices = coefficients(data, order, hosts, goal, permutation)
    remaining = {}
    for family in families(data.fields, hosts, F(1), off):
        indices, lower, _ = score_bounds(family, matrices, goal)
        for i in indices[lower <= ceil(score[1] * RESOLUTION)]:
            pattern = frozenset(hosts[j] for j in family.members(int(i)))
            remaining.setdefault(pattern, []).append(family.field)
    if frozenset(active) not in remaining:
        raise ValueError("witness is infeasible or lost by rounding")
    for pattern in remaining:
        if pattern != active:
            # One map per challenger suffices to rule it out.
            rival, _ = worst(order, data, pattern, goal)
            if rival[0] <= score[1]:
                raise ValueError("could not certify a unique minimax pattern")
    return critical, changes, remaining


def minimax_table(data, orders):
    text = io.StringIO()
    out = csv.writer(text, lineterminator="\n")
    out.writerow(
        [
            "target",
            "require_pairs_screened",
            "field",
            "responders",
            "critical",
            "shortlist",
            *orders.keys(),
            "active_hosts",
        ]
    )
    goals = targets(orders["positional"])
    for key, protect, active in proposals(data):
        goal = goals["sharp" if key == "benchmark" else key]
        off = set(data.pairs) if protect else set()
        tag, changes, remaining = certify(data, orders, goal, off, active)
        out.writerow(
            [
                key,
                "yes" if protect else "no",
                " ".join(remaining[frozenset(active)]),
                len(active),
                tag,
                len(remaining),
                *(decimal(change, 9) for change, _ in changes.values()),
                " ".join(sorted(active)),
            ]
        )
    return text.getvalue()
