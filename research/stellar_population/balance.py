"""Design an eleven-host Cepheid contrast using covariates and covariance only."""

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import math
from pathlib import Path
import shutil

from astropy.io import fits
import numpy as np
from scipy import linalg

from population import HERE, PANEL, CONTROL, population
from influence import axis, integral, system, verify_run
from colour import packed
from geometric import DEFAULT_SOURCE, ROUNDED, normal


HOSTS = PANEL + CONTROL
MASS = tuple(F(t, sum(ROUNDED)) for t in ROUNDED) + (F(1, 2), F(1, 2))
BITS = 33
COV_BITS = 50
# Active CDF thresholds and dual multipliers from the constrained
# minimum-variance problem. The exact bounds below verify this proposal.
THRESHOLDS = (0, 1, 2, 4, 5, 6, 7, 10, 11, 12, 14, 20, 21, 26, 35, 37)
DUAL = (
    13231326695,
    20188866147,
    14950924600,
    20725485168,
    10463463264,
    67393379095,
    19794308560,
    20452868301,
    23948783227,
    2379955611,
    -15864611307,
    -9051923728,
    5523780196,
    -131507672354,
    11696570882,
    10165847827,
    1341852509,
    1649790677,
    3273241006,
    1200598159,
    1471357704,
    770496065,
    1300627188,
    4685676161,
    3555315413,
    2020535660,
    8991745230,
    2229001324,
    791282407,
    960486939,
)
# R22 zero-based rows used to repair rounding in the three solutions.
PIVOTS = {
    11: (274, 302, 860, 1148, 1309, 1358, 1658, 1983, 2035, 2068, 2117),
    14: (
        288,
        304,
        861,
        1149,
        1314,
        1373,
        1386,
        1745,
        1985,
        2002,
        2042,
        2069,
        2078,
        2136,
    ),
    29: (
        284,
        307,
        310,
        313,
        315,
        861,
        864,
        1153,
        1157,
        1164,
        1192,
        1196,
        1314,
        1316,
        1364,
        1367,
        1369,
        1373,
        1376,
        1377,
        1738,
        1798,
        2001,
        2044,
        2054,
        2060,
        2069,
        2082,
        2123,
    ),
}


def require(ok, text):
    if not ok:
        raise ValueError(text)


@dataclass
class Design:
    indices: np.ndarray
    host: np.ndarray
    sign: np.ndarray
    metric: np.ndarray
    features: np.ndarray
    hand: np.ndarray

    def equations(self, balance):
        host = (self.host == np.arange(len(HOSTS))[:, None]).astype(int)
        if not balance:
            return host, np.array(MASS, dtype=object)
        return np.vstack((host, self.features * self.sign)), np.array(
            (*MASS, 0, 0, 0), dtype=object
        )

    @property
    def z(self):
        return self.features[2]

    @property
    def covariance(self):
        return (
            integral(self.metric, COV_BITS)
            * self.sign[:, None].astype(object)
            * self.sign[None, :].astype(object)
        )


def inputs(directory):
    names = population(directory)[0]
    x, v, _ = system(directory)
    table = [
        line.split("&")
        for line in (directory / "table2.tex").read_text().splitlines()[8:2158]
    ]
    # M_B is removed by system(). The original metallicity column 43 becomes 42.
    for j, row in enumerate(table):
        require(
            row[0].strip() == names[j]
            and abs(F(row[9].strip()) - F(float(x[j, 42]))) <= F(1, 200),
            "metallicity or host mismatch",
        )
    idx = np.flatnonzero(np.isin(names, HOSTS))
    code = np.array([HOSTS.index(h) for h in names[idx]])
    sign = np.where(code < 9, 1, -1)
    colour = np.array([F(table[j][5].strip()) * 100 for j in idx])
    require(all(t.denominator == 1 for t in colour), "colour precision")
    features = np.array(
        [integral(x[idx, 41], BITS), colour, integral(x[idx, 42], BITS)], dtype=np.int64
    )
    require(
        tuple(np.bincount(code)) == (28, 18, 22, 54, 251, 21, 33, 16, 33, 9, 30),
        "host counts",
    )
    hand = np.column_stack(
        [np.ones(len(idx)), x[idx, 41], colour.astype(float), x[idx, 42]]
    )
    return Design(idx, code, sign, v[np.ix_(idx, idx)], features, hand)


def exact_solve(a, b):
    # Small systems only. The 515-star covariance is never inverted here.
    m = [[F(int(x)) for x in row] + [F(y)] for row, y in zip(a, b, strict=True)]
    require(all(len(r) == len(m) + 1 for r in m), "not square")
    for i in range(len(m)):
        candidates = [k for k in range(i, len(m)) if m[k][i]]
        require(candidates, "singular support")
        j = candidates[0]
        m[i], m[j] = m[j], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for k, r in enumerate(m):
            if k != i and r[i]:
                m[k] = [x - r[i] * y for x, y in zip(r, m[i], strict=True)]
    return np.array([r[-1] for r in m], dtype=object)


def packed_weights(values):
    scale = math.lcm(*(F(t).denominator for t in values))
    return np.array([int(t * scale) for t in values], dtype=object), scale


def check_feasible(a, b, y):
    require(min(y) >= 0, "negative point weight")
    require(
        np.array_equal(a.astype(object) @ y, b),
        "weights or balanced moments do not match",
    )


def objective(cov, y):
    t, den = packed_weights(y)
    return F(int(t @ (cov @ t)), den**2 * 2**COV_BITS)


def propose(a, b, v):
    # Solve the KKT system on a trial face. Certification uses only
    # feasibility and a global tangent bound, independent of convergence.
    scale = np.array([1.0] * 11 + ([2**BITS, 100, 2**BITS] if len(a) > 11 else []))
    z = a / scale[:, None]
    free = np.ones(len(v), dtype=bool)
    for _ in range(60):
        x = linalg.solve(v[np.ix_(free, free)], z[:, free].T, assume_a="pos")
        lam = linalg.solve(z[:, free] @ x, b.astype(float), assume_a="pos")
        y = np.zeros(len(v))
        y[free] = x @ lam
        costs = v @ y - z.T @ lam
        new = np.where(free, y > 0, costs < 0)
        if np.array_equal(free, new):
            return y, lam, scale
        free = new
    raise ValueError("no feasible active set")


def feasible(design, a, b, y):
    # Snap to a reproducible grid. Repair every equality, including
    # the exact binary32 period and metallicity coordinates.
    q = 10**10
    approx = np.array([F(round(float(v) * q), q) for v in y], dtype=object)
    pivot = np.flatnonzero(np.isin(design.indices, PIVOTS[len(b)]))
    require(len(pivot) == len(b) and all(approx[pivot] > 0), "rounding support")
    approx[pivot] += exact_solve(a[:, pivot], b - a.astype(object) @ approx)
    check_feasible(a, b, approx)
    return approx


def tangent(design, cov, point, a, b, multipliers, allowed=True):
    q, den = packed_weights(point)
    grad = np.array([F(int(h), den * 2**COV_BITS) for h in cov @ q])
    r = grad - a.astype(object).T @ multipliers
    floor = sum(m * min(r[(design.host == h) & allowed]) for h, m in enumerate(MASS))
    return 2 * (b @ multipliers + floor) - objective(cov, point)


def variance_minimum(design, cov, balance):
    a, b = design.equations(balance)
    v = design.metric * design.sign[:, None] * design.sign[None, :]
    proposal, lam, scale = propose(a, b, v)
    y = feasible(design, a, b, proposal)
    mult = np.array(
        [
            F(round(float(v) * 10**12), 10**12 * int(d))
            for v, d in zip(lam, scale, strict=True)
        ]
    )
    lo = tangent(design, cov, y, a, b, mult)
    hi = objective(cov, y)
    require(0 < lo <= hi and hi - lo < F(1, 10**9), "loose covariance proof")
    return y, lo, hi


def transport(design, y):
    """Integral of the absolute signed empirical CDF along the metal axis."""
    js = np.argsort(design.z, kind="stable")
    area, total = F(0), F(0)
    last = int(design.z[js[0]])
    for i in js:
        now = int(design.z[i])
        area += abs(total) * (now - last)
        total += int(design.sign[i]) * y[i]
        last = now
    require(total == 0, "unequal total masses")
    return area / 2**BITS


def minimum_transport(design, cov):
    # At minimum transport, all N7250 mass is at its upper edge.
    # No other target can lie below the control minimum. Above it the
    # signed CDF must be nonpositive, including before each control atom.
    z, sign = design.z, design.sign
    controls = np.unique(z[sign < 0])
    flag = design.host == HOSTS.index("N7250")
    edge = int(max(z[flag]))
    threshold = int(controls[0])
    bound = 2 * MASS[HOSTS.index("N7250")] * F(threshold - edge, 2**BITS)
    require(bound > 0, "metallicity support")
    allowed = (z >= threshold) | (flag & (z == edge))
    cuts = (z[None, :] < controls[1:][list(THRESHOLDS), None]) * sign
    a, b = design.equations(True)
    rows = np.vstack((a, -cuts))
    rhs = np.r_[b, np.zeros(len(cuts), dtype=int)]
    scale = np.array([1] * 11 + [2**BITS, 100, 2**BITS] + [1] * len(cuts))
    multipliers = np.array(
        [F(n, 10**12 * int(s)) for n, s in zip(DUAL, scale, strict=True)]
    )
    require(min(multipliers[14:]) >= 0, "wrong sign on CDF multiplier")

    # Use the dual point to recover the active stars. The chosen constraints
    # need only be necessary for the lower bound. Check attainment separately.
    metric = design.metric * sign[None, :] * sign[:, None]
    target = rows.T @ multipliers.astype(float)
    free = allowed.copy()
    for _ in range(60):
        point = np.zeros(len(z))
        point[free] = linalg.solve(
            metric[np.ix_(free, free)], target[free], assume_a="pos"
        )
        cost = metric @ point - target
        active = allowed & np.where(free, point > 1e-7, cost < -1e-10)
        if np.array_equal(free, active):
            break
        free = active
    else:
        raise ValueError("no transport support")
    # Two adjacent thresholds have identical rows on this support.
    keep = np.delete(np.arange(len(rows)), 14 + THRESHOLDS.index(11))
    y = feasible(design, rows[keep], rhs[keep], point)
    check_feasible(rows, rhs, y)
    require(
        not any(y[~allowed]) and transport(design, y) == bound,
        "unattained metallicity bound",
    )
    low = tangent(design, cov, y, rows, rhs, multipliers, allowed)
    high = objective(cov, y)
    require(0 < low <= high and high - low < F(1, 10**9), "loose transport noise")
    return y, bound, low, high


def certify(design):
    cov = design.covariance
    simple, slow, shigh = variance_minimum(design, cov, False)
    linear, low, high = variance_minimum(design, cov, True)
    tight, gap, tlo, thi = minimum_transport(design, cov)
    require(F("0.08447267") ** 2 < slow <= shigh < F("0.08447270") ** 2, "simple noise")
    require(F("0.10181619") ** 2 < low <= high < F("0.10181622") ** 2, "balanced noise")
    require(F("0.15009850") ** 2 < tlo <= thi < F("0.15009851") ** 2, "transport noise")
    require(F("0.01508230") < gap < F("0.01508231"), "transport gap")
    require(
        F("0.04042598") < transport(design, linear) < F("0.04042601"), "balanced gap"
    )
    return simple, linear, tight


def serialize(d, solutions):
    cols = [packed_weights(y)[0] for y in solutions]
    labels = [f"r22_{k:04d}" for k in d.indices]
    body = list(zip(labels, d.host + 1, *d.features, *cols, strict=True))
    return labels, packed("id group period colour metal simple balanced robust", body)


def stage(work, d, solutions):
    folder = work / "data"
    folder.mkdir(parents=True)
    (work / "balance.plumb").write_bytes((HERE / "balance.plumb.in").read_bytes())
    labels, table = serialize(d, solutions)
    (folder / "stars.csv").write_text(table)
    axis(folder, "indices", labels, "matched.weights", "Dimensionless")
    axis(folder, "tracers", labels, "matched.shift")
    axis(
        folder,
        "coefficients",
        ["zero", "period", "colour", "metal"],
        "matched.coefficient",
    )
    for key, image in (
        ("metric", d.metric),
        ("matrix", d.hand.T),
        ("signal", (d.sign > 0).astype(float)),
    ):
        np.testing.assert_array_equal(image, image.astype(">f4"))
        fits.writeto(folder / (key + ".fits"), image.astype(">f4"))


def inventory(d, solutions):
    rows = []
    for h, name in enumerate(HOSTS):
        ii = d.host == h
        sub = d.z[ii]
        row = [
            name,
            int(ii.sum()),
            f"{min(sub) / 2**BITS:.10f}",
            f"{max(sub) / 2**BITS:.10f}",
        ]
        for y in solutions:
            weights = y[ii] / MASS[h]
            row.extend([sum(weights > 0), f"{float(1 / (weights @ weights)):.8f}"])
        rows.append(row)
    return packed(
        "host count zmin zmax simple_n simple_ess balanced_n balanced_ess transport_n transport_ess",
        rows,
    )


def power(results):
    require(len(results) == 12, "unexpected native checks")
    fit = results["projected"]["measures"]
    require(int(fit["dof"]) == 511 and F(fit["spd.m"]) > 0, "projection not certified")
    info = fit["chi2_min"]
    require(
        F("176.19558") < F(info["lo"]) <= F(info["hi"]) < F("176.195581"),
        "wrong star information",
    )
    z = F("2.575829")
    require(normal(z)[1] < F("0.995"), "one-sided size")
    # Geometric response weights and old-population coefficients are
    # independently enclosed in geometric.py and layers.py.
    for c, fresh, old, bias, distance, upper in (
        ("0.048", "1", "0.90150715515", "0", "0.706757", "0.030807"),
        ("0.1538965946", "1", "0.90150715515", "0", "2.265987", "0.378341"),
        ("0.048", "4.11", "4.74158880", "0", "0.552277", "0.021509"),
        ("0.1538965946", "4.11", "4.74158880", "0", "1.770698", "0.210373"),
        ("0.0146", "4.11", "4.61591115", "0", "0.172558", "0.008125"),
        ("0.0146", "4.11", "4.61591115", "0.003", "0.013272", "0.005196"),
    ):
        step = F(c) * F(fresh) / F(old) - 4 * F(bias)
        require(0 < step**2 * F(info["hi"]) < F(distance) ** 2, "distance ceiling")
        require(1 - normal(z - F(distance))[0] < F(upper), "power ceiling")


def run(binary, root, r22, work, replay):
    d = inputs(r22)
    sols = certify(d)
    require(inventory(d, sols) == (HERE / "balance.csv").read_text(), "changed support")
    if not replay:
        stage(work, d, sols)
    require(
        (work / "data/stars.csv").read_text() == serialize(d, sols)[1],
        "unreviewed weights",
    )
    power(verify_run(work, binary, root, "balance", replay))
    print(
        "Verified 515 design rows, three weight vectors, three variance bounds, a sharp metallicity gap and six power ceilings."
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("r22", type=Path)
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
        args.work.resolve(),
        args.replay,
    )
