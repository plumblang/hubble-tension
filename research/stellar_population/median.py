"""Three nonnegative matched stellar contrasts protected against a single step."""

import argparse
from fractions import Fraction as F
from pathlib import Path
import shutil

from astropy.io import fits
import numpy as np
from scipy import linalg

from anchors import ANCHORS, CONTROL, load, select
from balance import (
    BITS,
    HERE,
    HOSTS,
    MASS,
    check_feasible,
    exact_solve,
    packed_weights,
    require,
)
from influence import axis, integral, verify_run
from population import R22_HASH, checked
from geometric import DEFAULT_SOURCE, normal
from colour import packed


# Coordinates are fixed before any response is supplied. Endpoints are
# ten-thousandths of a dex. Windows 1 and 2 also contain the one LMC atom.
WINDOWS = (
    (-10000, -3110),
    (-2699, -2670),
    (-2670, -2140),
    (-2140, -1940),
    (-1940, -1900),
    (-1900, -1610),
    (-1610, -810),
    (-810, -350),
    (-350, 60),
    (60, 720),
    (720, 1060),
    (1060, 10000),
)
SCALES = (
    176313299552398858971984767363196683534346723143116818049680,
    722130724760274187660997712288371001036270716793856320,
    80406567033701668841911324144965376379471527784533273040240,
)


def coordinates(sample):
    codes = HOSTS + ANCHORS
    h = np.array([codes.index(k) + 1 for k in sample.host], dtype=np.int64)
    sign = np.where(h <= 9, 1, -1)
    np.testing.assert_array_equal(sign, sample.sign)
    p = integral(sample.features[:, 0], BITS).astype(np.int64)
    k = np.rint(sample.features[:, 1] * 100).astype(np.int64)
    np.testing.assert_array_equal(k / 100, sample.features[:, 1])
    z = integral(sample.metal, BITS).astype(np.int64)
    require(
        len(h) == 1027 and sum(h == 13) == 69 and np.all(z[h == 13] == -2491080960),
        "unexpected LMC assignment",
    )
    return h, sign, p, k, z


def equations(data, j):
    h, sign, p, k, z = data
    bands = np.zeros(len(h), dtype=np.int64)
    for i in range(j, len(WINDOWS), 3):
        lo, hi = WINDOWS[i]
        take = ((lo * 2**BITS <= z * 10000) & (z * 10000 < hi * 2**BITS)) | (
            (h == 13) & (i < 2)
        )
        require(not np.any(bands[take]), "overlapping windows")
        bands[take] = i + 1
    a = np.array(
        [h == i for i in range(1, 10)]
        + [sign * p, sign * k, sign * z]
        + [(bands == i + 1) * sign for i in range(j, 12, 3)],
        dtype=np.int64,
    )
    rhs = np.array([*MASS[:9], *([0] * 7)], dtype=object)
    return bands, a[:, bands > 0], rhs


def optimum(data, j):
    """Minimum squared norm within a fixed choice of windows."""
    bands, a, b = equations(data, j)
    scaled = a / np.max(abs(a), axis=1)[:, None]
    active = np.ones(a.shape[1], dtype=bool)
    for _ in range(40):
        m = scaled[:, active]
        y = linalg.solve(m @ m.T, b.astype(float), assume_a="pos")
        proposed = scaled.T @ y > 1e-14
        if np.array_equal(active, proposed):
            break
        active = proposed
    # Floating point only proposes a face. Exact KKT conditions decide.
    support = a[:, active].astype(object)
    dual = exact_solve(support @ support.T, b)
    w = np.maximum(0, a.astype(object).T @ dual)
    check_feasible(a, b, w)
    require(w @ w == dual @ b and 0 < w @ w < F("0.291") ** 2, "noise bound")
    filled = np.full(len(bands), F(0), dtype=object)
    filled[bands > 0] = w
    return filled, bands


def membership(data):
    h, _, _, _, z = data
    is_target = h == 6
    require(not (set(z[is_target]) & set(z[~is_target])), "shared N7250 atom")
    levels = np.unique(z)
    flag = np.isin(levels, z[is_target]).astype(int)
    transitions = flag[:-1] - flag[1:]
    require(len(levels) == 948 and sum(abs(transitions)) == 13, "N7250 support changes")
    return levels, np.r_[transitions, 0]


def check_steps(data, vectors):
    h, sign, _, _, z = data
    levels, changes = membership(data)
    for y in vectors:
        require(y[h == 6].sum() == MASS[5], "wrong N7250 weight")
    gap = np.zeros((len(levels), 3), dtype=object)
    np.add.at(gap, np.searchsorted(levels, z), vectors.T * sign[:, None])
    gap = gap.cumsum(axis=0)
    require(
        np.max(np.sum(gap != 0, axis=1)) == 1, "step contaminates multiple contrasts"
    )
    require(
        np.all(gap[-1] == 0) and np.all(changes @ gap == MASS[5]), "CDF decomposition"
    )
    return gap


def two_scores(changes, cdf):
    """Provide one step per explanation that aligns two fixed scalar summaries."""
    require(
        cdf.shape == (len(changes), 2) and np.all(changes @ cdf == MASS[5]),
        "missing target mass",
    )
    edges = np.flatnonzero(changes)
    require(len(edges) == 13 and np.all(abs(changes[edges]) == 1), "boundary count")

    def det(u, v):
        return u[0] * v[1] - u[1] * v[0]

    i, j = max(
        ((i, j) for i in edges for j in edges),
        key=lambda p: abs(det(cdf[p[0]], cdf[p[1]])),
    )
    u, v = cdf[i], cdf[j]
    need = F("0.0146") * F("4.11") / F("4.61591115") - 4 * F("0.003")
    rhs = np.array([need, need], dtype=object)
    if det(u, v):
        a, b = det(rhs, v) / det(u, v), det(u, rhs) / det(u, v)
    else:
        i = max(edges, key=lambda k: abs(cdf[k, 0]))
        a, b = need / cdf[i, 0], F(0)
    require(
        max(abs(a), abs(b)) < F("0.062") and np.all(cdf[i] * a + cdf[j] * b == rhs),
        "two-score alias",
    )
    return (i, a), (j, -b)


def noise_limits():
    # One upper-tail union bound over two uncontaminated comparisons.
    alpha, miss = F("2.807034"), F("1.644854")
    require(
        normal(alpha)[0] > F("0.9975") and normal(miss)[0] > F("0.95"), "normal tails"
    )
    for floor, independent, dependent in (
        ("0.01261472", "0.00047450", "0.00006904"),
        ("0.03677167", "0.01912", "0.002782"),
    ):
        for sd, norm in [(independent, "0.291"), (dependent, "2")]:
            require(
                4 * F("0.003") + (alpha + miss) * F(sd) * F(norm) < F(floor),
                "precision",
            )
    require(
        13 * (F("0.0146") * F("4.11") / F("4.61591115") - 4 * F("0.003"))
        < F("0.062") * MASS[5],
        "two-score construction",
    )


def design(r22):
    sample = select(load(r22), CONTROL + ANCHORS)
    data = coordinates(sample)
    weights, bands = (
        np.array(cols)
        for cols in zip(*(optimum(data, j) for j in range(3)), strict=True)
    )
    gap = check_steps(data, weights)
    _, changes = membership(data)
    for i, j in ((0, 1), (0, 2), (1, 2), (0, 0)):
        two_scores(changes, gap[:, [i, j]])
    noise_limits()
    return sample, data, weights, bands, gap


def catalogue(sample, data, weights, bands):
    h, _, p, k, z = data
    rows = []
    for j, w in enumerate(weights):
        q, den = packed_weights(w)
        require(den == SCALES[j], "unexpected scale")
        for i in np.flatnonzero(q):
            rows.append(
                (
                    f"c{j + 1}_r22_{sample.indices[i]:04d}",
                    j + 1,
                    bands[j, i],
                    h[i],
                    p[i],
                    k[i],
                    z[i],
                    q[i],
                )
            )
    require(len(rows) == 346 and len(set(t[0] for t in rows)) == len(rows), "support")
    return [t[0] for t in rows], packed(
        "id score band host period colour metal weight", rows
    )


def stage(work, sample, data, weights, bands, replay):
    labels, content = catalogue(sample, data, weights, bands)
    folder = work / "data"
    if not replay:
        folder.mkdir(parents=True)
        shutil.copyfile(HERE / "median.plumb.in", work / "median.plumb")
        axis(folder, "points", labels, "survey.design", "Dimensionless")
        (folder / "weights.csv").write_text(content)
    require((folder / "weights.csv").read_text() == content, "unreviewed design")


def report(r22, sample, weights, gap):
    name = "allc_shoes_ceph_topantheonwt6.0_112221.fits"
    v = fits.getdata(checked(r22 / name, R22_HASH[name]))[
        np.ix_(sample.indices, sample.indices)
    ].astype(float)
    q = weights.astype(float) * sample.sign
    old = q @ v @ q.T
    result = []
    for i in range(3):
        result.append(
            (
                f"score_{i + 1}",
                sum(weights[i] > 0),
                f"{float(weights[i, sample.host == 'LMC'].sum()):.12f}",
                f"{np.linalg.norm(q[i]):.12f}",
                f"{float(max(abs(gap[:, i]))):.12f}",
                f"{np.sqrt(old[i, i]):.12f}",
            )
        )
    return packed("id active lmc_share norm2 largest_step_loading released_sd", result)


def step_table(data, gap):
    """Report each jump of the three signed CDFs at the fitted coordinates."""
    levels, _ = membership(data)
    prev = np.zeros(3, dtype=object)
    rows = []
    for z, col in zip(levels, gap, strict=True):
        if not np.array_equal(prev, col):
            rows.append(
                (f"{float(z) / 2**BITS:.12f}", *(f"{float(y):.12f}" for y in col))
            )
            prev = col
    return packed("metal score_1 score_2 score_3", rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--plumb", default="plumb")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    binary = shutil.which(args.plumb)
    if not binary:
        raise SystemExit("Supply the pinned Plumb compiler")
    r22 = args.r22.resolve()
    sample, data, weights, bands, gap = design(r22)
    summary = report(r22, sample, weights, gap)
    require(summary == (HERE / "median.csv").read_text(), "changed design summary")
    require(
        step_table(data, gap) == (HERE / "median_steps.csv").read_text(),
        "changed step response",
    )
    work = args.work.resolve()
    stage(work, sample, data, weights, bands, args.replay)
    findings = verify_run(
        work, Path(binary).resolve(), args.source.resolve(), "median", args.replay
    )
    require(len(findings) == 13, "unexpected native checks")
    print(summary, end="")


if __name__ == "__main__":
    main()
