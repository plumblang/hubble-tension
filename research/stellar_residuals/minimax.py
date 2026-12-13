"""Certify a fixed set of responders minimizing its worst change over all orders."""

import csv
from dataclasses import dataclass
from fractions import Fraction as F
import io
from math import ceil

import numpy as np

from catalogue import ANCHORS, decimal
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


@dataclass
class LimitingFit:
    tag: str
    field: str
    places: dict
    cut: F
    slots: np.ndarray
    covariance: np.ndarray
    fits: dict
    base_x: str
    factor: F
    step: tuple


def limiting_fit(data, orders, active, field, tag, permutation, goal, key):
    # Keep the release table fixed. Undo the magnitude permutation on both axes.
    order = orders[tag]
    inverse = np.argsort(permutation)
    cov = order.cov[np.ix_(inverse, inverse)]
    metric = order.metric.permuted(inverse)
    mask = [int(g in active) for g in data.names]
    fits = {
        "unshifted": metric.response(data.y, [0] * len(mask)),
        "selected": metric.response(data.y, mask),
    }
    fit = fits["selected"]
    step = rematch(goal, fit.weight)
    high = (set(data.names) | set(ANCHORS)) - active
    places = {h: data.fields[field][h][2 if h in high else 0] for h in active | high}
    cut = min(places[h] for h in high)
    if {h for h, p in places.items() if p < cut} != active:
        raise ValueError("the realized threshold does not yield this mask")
    base_x = "0.032" if key == "benchmark" else "0.016"
    ref = F(1) if key == "benchmark" else orders["positional"].full["sharp"].weight
    return LimitingFit(
        tag,
        field,
        places,
        cut,
        order.slots[inverse],
        cov,
        fits,
        base_x,
        ref / fit.weight,
        step,
    )


def minimax_results(data, orders):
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
            "cut_dex",
            "critical_step_mag",
            "critical_null_chi2",
            "critical_selected_chi2",
            "active_hosts",
        ]
    )
    limits = {}
    goals = targets(orders["positional"])
    for key, protect, active in proposals(data):
        goal = goals["sharp" if key == "benchmark" else key]
        off = set(data.pairs) if protect else set()
        tag, changes, remaining = certify(data, orders, goal, off, active)
        (field,) = remaining[frozenset(active)]
        score, permutation = changes[tag]
        limit = limiting_fit(data, orders, active, field, tag, permutation, goal, key)
        if limit.fits["selected"].change(limit.step) != score:
            raise ValueError("inverted covariance order changes the score")
        name = "protected" if protect else key
        limits["limiting_" + name] = limit
        out.writerow(
            [
                key,
                "yes" if protect else "no",
                field,
                len(active),
                tag,
                len(remaining),
                *(decimal(change, 9) for change, _ in changes.values()),
                decimal(limit.cut, 8),
                decimal(limit.step, 12),
                decimal(limit.fits["unshifted"].null, 9),
                decimal(limit.fits["selected"].scores(limit.step).profile, 9),
                " ".join(sorted(active)),
            ]
        )
    return text.getvalue(), limits
