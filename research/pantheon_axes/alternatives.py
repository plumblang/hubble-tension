"""Identify the assumptions needed to map the plotting errors to covariance positions."""

import argparse
from decimal import Decimal as D
from itertools import combinations, permutations
from math import isqrt, prod
from pathlib import Path

import numpy as np

from order import UNIT, candidate, load, rounding


def bounds(row):
    lo, hi = rounding(row)
    other = rounding({"m_b_corr_err_DIAG": row["MU_SH0ES_ERR_DIAG"]})
    offset = UNIT * 270**2
    return max(lo, other[0] - offset), min(hi, other[1] - offset)


def allowed(data, i, j, step):
    lo, hi = bounds(data.rows[i])
    lo -= UNIT * data.total[j]
    hi -= UNIT * data.total[j]
    if data.rows[i]["IS_CALIBRATOR"] == "0":
        return lo <= UNIT * data.stat[j] <= hi
    if step == 0:
        return hi >= max(0, lo)
    if step not in (100, 10):
        raise ValueError("use a 100 or 10 micromagnitude step, or zero for continuous")
    scale = 4 * step * step
    k = isqrt((lo - 1) // scale) + 1 if lo > 0 else 0
    return lo <= scale * k * k <= hi


def alternatives(data, q, step):
    total = []
    movable = set()
    for group in data.groups():
        options = {i: {j for j in group if allowed(data, i, j, step)} for i in group}
        valid = [
            p
            for p in permutations(group)
            if all(j in options[i] for i, j in zip(group, p, strict=True))
        ]
        if tuple(q[i] for i in group) not in valid:
            raise ValueError(f"candidate infeasible at {group}")
        total.append(len(valid))
        for p in valid:
            movable.update(i for i, j in zip(group, p, strict=True) if j != q[i])
    return prod(total), movable


def proxy(row, side):
    shift = D("0.00005") * side
    raw = D(row["m_b_corr_err_RAW"]) + shift
    vpec = D(row["m_b_corr_err_VPEC"]) + shift
    scale = D(row["biasCor_m_b_COVSCALE"]) + 10 * shift
    add = D(row["biasCor_m_b_COVADD"]) + 10 * shift
    if min(raw, vpec, scale) < 0:
        raise ValueError("variance proxy is not monotone on this box")
    return scale * raw**2 + vpec**2 + add


def rank_check(data):
    # No plotting errors or total covariance in this calculation.
    dense = data.support.sum(axis=1) == 77
    selected = {}
    pairs = []
    for group in data.groups():
        subset = [i for i in group if data.rows[i]["IS_CALIBRATOR"] == "0"]
        dest = [j for j in group if not dense[j]]
        if len(subset) < 2:
            continue
        ranked = sorted(subset, key=lambda i: proxy(data.rows[i], 0))
        selected.update(
            zip(ranked, sorted(dest, key=data.stat.__getitem__), strict=True)
        )
        for i, j in combinations(ranked, 2):
            if proxy(data.rows[i], 1) < proxy(data.rows[j], -1):
                pairs.append((i, j))
    return selected, pairs


def verify(data):
    q = candidate()
    for step, count, free in [(100, 1, 0), (10, 4, 4), (0, 507227047723008, 67)]:
        n, flex = alternatives(data, q, step)
        if (n, len(flex)) != (count, free):
            raise ValueError("different mapping multiplicity")
        print(
            step,
            "micromag step",
            n,
            "maps,",
            len(flex),
            "changeable rows,",
            sum(i != q[i] for i in flex),
            "displaced by candidate",
        )
    for i, uncertainty in [(52, D("0.2928546")), (53, D("0.2972417"))]:
        lo, hi = bounds(data.rows[i])
        if not lo <= UNIT * data.total[i] + 4 * 10**12 * uncertainty**2 <= hi:
            raise ValueError("invalid positional counterexample")
    selected, pairs = rank_check(data)
    failed = [i for i, j in selected.items() if q[i] != j]
    changed = [i for i in selected if q[i] != i]
    if (len(selected), len(failed), len(changed), len(pairs)) != (
        343,
        12,
        65,
        205,
    ) or set(changed) & set(failed):
        raise ValueError("unexpected rank comparison")
    if any(data.stat[q[i]] >= data.stat[q[j]] for i, j in pairs):
        raise ValueError("rank mismatch at separated intervals")
    flags = np.array([r["IS_CALIBRATOR"] == "1" for r in data.rows])
    crossed = int(data.support[np.ix_(flags, ~flags)].sum())
    if crossed != 151:
        raise ValueError("unexpected cross links")
    print(
        "Non-calibrator ranks",
        len(selected) - len(failed),
        "of",
        len(selected),
        "mismatches",
        failed,
    )
    print("Separated proxy pairs", len(pairs), "positional cross links", crossed)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path)
    verify(load(p.parse_args().inputs))
