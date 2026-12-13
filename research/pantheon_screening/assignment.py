"""Bound the Pantheon+ calibrator comparison over every continuous-error assignment."""

import argparse
from fractions import Fraction as F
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


def bounds(directory):
    y, v, names, idx, controls, _, selected = inputs(directory, True)
    homogeneous, mixed = partitions(order.load(directory), idx, names)
    values = [F(float(r)) - 19 for r in y]
    full = fit(y, v, selected["full"])
    fits = {}
    records = []
    means = []
    for a, b in itertools.product((0, 1), repeat=2):
        assigned = np.arange(len(y))
        for bit, g in zip((a, b), mixed, strict=True):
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
            records.append((f"{key}_{a}{b}", lo, hi, dv))
    print(
        "full mean range",
        float(min(low for low, _ in means)),
        float(max(high for _, high in means)),
    )
    for p, zl, zh, lower, upper in [
        (".95", "1.644853", "1.644854", "0.165719", "0.165720"),
        (".99", "2.326347", "2.326348", "0.207066", "0.207067"),
    ]:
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


def prepare(work, rows):
    work.mkdir(parents=True)
    (work / "data").mkdir()
    shutil.copyfile(HERE / "assignment.plumb.in", work / "assignment.plumb")
    axis(
        work / "data", "maxima", [r[0] for r in rows], "assign.extreme", "Dimensionless"
    )
    (work / "data/maxima.csv").write_text(encode(rows))


def run(binary, directory, work, replay):
    rows = bounds(directory)
    reviewed = HERE / "assignment.lock"
    if not replay:
        prepare(work, rows)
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
    )
