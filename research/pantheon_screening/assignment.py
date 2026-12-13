"""Bound the Pantheon+ calibrator comparison over every continuous-error assignment."""

import argparse
import csv
from fractions import Fraction as F
import hashlib
import itertools
from math import factorial, prod
from pathlib import Path
import shutil

import numpy as np
from scipy.special import ndtri

from calibrators import HERE, inputs, fit, order
from alternatives import alternatives, allowed
from power_bounds import normal
from run import execute, receipt
from stage import axis, outward

DOMAINS = "3f7b870e42cbabe7cff132e57b7d1ef3259f0897fa35c7e5e9195188531a8d53"


def subdivide(groups, options):
    # Work in the reference q order. Equal allowable slot sets partition each
    # tie in these data. A general bipartite graph would need a matching solver.
    classes = {}
    for group in groups:
        for i in group:
            slots = tuple(j for j in group if j in options[i])
            classes.setdefault(slots, []).append(i)
    if not all(list(key) == rows for key, rows in classes.items()):
        raise ValueError("the restrictions are not disjoint complete subgroups")
    return list(classes.values())


def restrict(path, indices, names, groups):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != DOMAINS:
        raise ValueError("unreviewed survey constraints")
    rows = list(csv.DictReader(raw.decode().splitlines()))
    q = order.candidate()
    options = [
        set(map(int, row["possible_slots_given_CSP_and_ZSHIFT"].split()))
        for row in rows
    ]
    if len(options) != len(q) or not all(q[i] in options[i] for i in range(len(q))):
        raise ValueError("assignment outside survey constraints")
    available = {q[row]: i for i, row in enumerate(indices)}
    local = [{available[j] for j in options[row] if j in available} for row in indices]
    parts = subdivide(groups, local)
    count = prod(factorial(len(g)) for g in parts)
    if count != 73383542784:
        raise ValueError("unexpected survey count")
    simple = [g for g in parts if len(set(names[g])) == 1]
    split = [g for g in parts if len(set(names[g])) > 1]
    if len(split) != 1 or indices[split[0]].tolist() != [11, 12]:
        raise ValueError("unexpected mixed-host ties")
    print(count, "survey-compatible maps")
    return simple, split


def partitions(release, indices, names):
    q = order.candidate()
    count, _ = alternatives(release, q, 0)
    groups = [[i for i, j in enumerate(indices) if j in g] for g in release.groups()]
    groups = [g for g in groups if g]
    if prod(factorial(len(g)) for g in groups) != count:
        raise ValueError("not all permutations are allowed")
    for g in groups:
        if not all(
            allowed(release, indices[i], q[indices[j]], 0) for i in g for j in g
        ):
            raise ValueError("inadmissible within-tie assignment")
    simple = [g for g in groups if len(set(names[g])) == 1]
    split = [g for g in groups if len(set(names[g])) > 1]
    if list(map(len, split)) != [2, 2]:
        raise ValueError("unexpected mixed-host ties")
    return simple, split


def extrema(coeff, values, groups, assigned):
    # The coefficient vector is fixed in covariance order. Sort within
    # each single-host tie while holding the two mixed-host pairs fixed.
    low = assigned.copy()
    high = assigned.copy()
    for g in groups:
        slots = sorted(g, key=coeff.__getitem__)
        obs = sorted(g, key=values.__getitem__)
        for i, j, k in zip(slots, obs, reversed(obs), strict=True):
            high[i] = j
            low[i] = k

    def score(p):
        if sorted(p) != list(range(len(values))):
            raise ValueError("invalid permutation")
        return sum(c * values[j] for c, j in zip(coeff, p, strict=True))

    return score(low), score(high), high


def bounds(directory, domains=None):
    y, v, names, idx, controls, _, selected = inputs(directory, True)
    homogeneous, mixed = partitions(order.load(directory), idx, names)
    if domains:
        homogeneous, mixed = restrict(domains, idx, names, homogeneous + mixed)
    values = [F(float(r)) - 19 for r in y]
    full = fit(y, v, selected["full"])
    fits = {}
    records = []
    means = []
    for bits in itertools.product((0, 1), repeat=len(mixed)):
        assigned = np.arange(len(y))
        for bit, g in zip(bits, mixed, strict=True):
            if bit:
                assigned[g] = g[::-1]
        means.append(extrema(full.weight, values, homogeneous, assigned)[:2])
        for key, hosts in controls.items():
            if key == "common":
                continue
            keep = np.flatnonzero(np.isin(names[assigned], list(hosts)))
            token = tuple(keep)
            if token not in fits:
                fits[token] = fit(y, v, keep)
            subset = fits[token]
            contrast = [w - u for w, u in zip(full.weight, subset.weight, strict=True)]
            lo, hi, attaining = extrema(contrast, values, homogeneous, assigned)
            dv = subset.variance - full.variance
            if dv <= 0 or not np.array_equal(names[assigned], names[attaining]):
                raise ValueError("changed controls or invalid variance")
            t = np.array(contrast, dtype=float)
            np.testing.assert_allclose(t @ v @ t, float(dv), rtol=1e-12, atol=0)
            np.testing.assert_allclose(t @ y[attaining], float(hi), atol=1e-13, rtol=0)
            label = "".join(map(str, bits))
            records.append((f"{key}_{label}", lo, hi, dv))
    print(
        "full mean range",
        float(min(low for low, _ in means)),
        float(max(high for _, high in means)),
    )
    limits = [
        (".95", "1.644853", "1.644854", "0.165719", "0.165720"),
        (".99", "2.326347", "2.326348", "0.207066", "0.207067"),
    ]
    if domains:
        limits = [
            (".95", "1.644853", "1.644854", "0.147614", "0.147615"),
            (".99", "2.326347", "2.326348", "0.188961", "0.188962"),
        ]
    for p, zl, zh, lower, upper in limits:
        if not normal(F(zl))[1] < F(p) < normal(F(zh))[0]:
            raise ValueError("unverified quantile")
        if not all(
            hi < F(upper) and (F(upper) - hi) ** 2 > F(zh) ** 2 * var
            for _, _, hi, var in records
        ):
            raise ValueError("upper bound not verified")
        if not any(
            (F(lower) - hi) ** 2 < F(zl) ** 2 * var for _, _, hi, var in records
        ):
            raise ValueError("lower bound not attained")
        worst = max(
            (float(hi) + ndtri(float(p)) * np.sqrt(float(var)), key)
            for key, _, hi, var in records
        )
        print(p, worst)
    return [[key, *outward(hi), *outward(var)] for key, _, hi, var in records]


def encode(rows):
    lines = [["id", "d_low", "d_high", "v_low", "v_high"], *rows]
    return "".join(",".join(row) + "\n" for row in lines)


def prepare(work, rows, template="assignment"):
    work.mkdir(parents=True)
    (work / "data").mkdir()
    shutil.copyfile(HERE / f"{template}.plumb.in", work / "assignment.plumb")
    axis(
        work / "data", "maxima", [r[0] for r in rows], "assign.extreme", "Dimensionless"
    )
    (work / "data/maxima.csv").write_text(encode(rows))


def run(binary, directory, work, replay, domains=None):
    rows = bounds(directory, domains)
    template = "survey" if domains else "assignment"
    reviewed = HERE / f"{template}.lock"
    if not replay:
        prepare(work, rows, template)
        shutil.copyfile(reviewed, work / "plumb.lock")
    if (work / "plumb.lock").read_bytes() != reviewed.read_bytes() or (
        work / "data/maxima.csv"
    ).read_text() != encode(rows):
        raise ValueError("unreviewed assignment workspace")
    execute(binary, work, "lock", "--check", ".")
    execute(binary, work, "validate", ".")
    if replay:
        execute(
            binary, work, "replay", "runs/assignment", "--target", "assignment.plumb"
        )
    else:
        execute(
            binary,
            work,
            "check",
            "--locked",
            "assignment.plumb",
            "--out",
            "runs/assignment",
        )
    print(len(receipt(work, "assignment")), "assignment expectations passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--replay", action="store_true")
    p.add_argument("--survey-domains", type=Path)
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    args = p.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply Plumb with --plumb")
    run(
        Path(binary).resolve(),
        args.inputs.resolve(),
        args.workspace.resolve(),
        args.replay,
        args.survey_domains,
    )
