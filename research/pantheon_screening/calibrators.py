"""Calibrator-only projections of the published Pantheon+ STAT+SYS block."""

import csv
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction as F
import hashlib
from pathlib import Path
import sys

import numpy as np
from scipy.special import ndtri

HERE = Path(__file__).resolve().parent
sys.path.insert(1, str(HERE.parent / "stellar_environment"))
sys.path.insert(1, str(HERE.parent / "pantheon_axes"))
import order  # noqa: E402
from projection import FIELDS, masks, source  # noqa: E402

TABLE = "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8"
MATRIX = "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc"
EVENTS = "7f13e307a77262c32bd9fcbb8792f227e706cce15e75763d8cdea498f363bb00"
ALIASES = {"2005df_ANU": "2005df", "2008fv_comb": "2008fv"}
HOSTS = {"N0105": "N105A", "N0976": "N976A"}
EDGE = "potential_0_4"
WEIGHT = F("0.9015071551551693")
ALTERNATIVE_WEIGHT = F("0.8781495861506778")


def identify(rows, events):
    ref = {}
    for row in events:
        event, host = row["event"], row["host"]
        if event in ref:
            raise ValueError(f"duplicate supernova {event}")
        ref[event] = HOSTS.get(host, host), Decimal(row["mu_no_sn"])
    ids = [ALIASES.get(row["CID"], row["CID"]) for row in rows]
    if set(ids) != set(ref) or len(ref) != 42 or len(set(r["CID"] for r in rows)) != 43:
        raise ValueError("unmatched calibrator event")
    labels = []
    for row, event in zip(rows, ids, strict=True):
        host, modulus = ref[event]
        if abs(Decimal(row["CEPH_DIST"]) - modulus) > Decimal("0.002"):
            raise ValueError(f"inconsistent host distance for {event}")
        labels.append(host)
    if len(set(labels)) != 37:
        raise ValueError("expected 37 SN hosts")
    return np.array(labels)


def inputs(directory, alternative=False):
    lines = source(directory / "Pantheon+SH0ES.dat", TABLE)
    header = lines[0].split()
    if len(set(header)) != len(header):
        raise ValueError("duplicate column")
    table = [
        dict(zip(header, row.split(), strict=True)) for row in lines[1:] if row.strip()
    ]
    indices = np.array(
        [i for i, row in enumerate(table) if row["IS_CALIBRATOR"] == "1"]
    )
    if (len(table), len(indices)) != (1701, 77):
        raise ValueError("unexpected selection")
    rows = [table[i] for i in indices]
    names = identify(rows, csv.DictReader(source(HERE / "hosts.csv", EVENTS)))
    controls, fields = masks(source(directory / "Table_I.txt", FIELDS), names)
    selected = {"full": np.arange(len(names))}
    for key, keep in controls.items():
        selected[key] = np.flatnonzero(np.isin(names, list(keep)))
    path = directory / "Pantheon+SH0ES_STAT+SYS.cov"
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != MATRIX:
            raise ValueError("unexpected release covariance")
    raw = np.fromfile(path, sep=" ")
    if raw.size != 1 + 1701**2 or raw[0] != 1701:
        raise ValueError("unexpected covariance shape")
    positions = indices
    if alternative:
        release = order.load(directory)
        q, ambiguity = order.recover(release)
        if ambiguity or q != order.candidate():
            raise ValueError("unverified covariance hypothesis")
        positions = np.asarray(q)[indices]
    block = raw[1:].reshape(1701, 1701)[np.ix_(positions, positions)]
    cov = (block + block.T) / 2
    y = np.array(
        [float(Decimal(r["m_b_corr"]) - Decimal(r["CEPH_DIST"]) + 19) for r in rows]
    )
    return y, cov, names, indices, controls, fields, selected


def divide(num, den):
    q, remainder = divmod(num, den)
    if remainder:
        raise ValueError("nonintegral elimination step")
    return q


def solve(cov, y):
    """Solve against the intercept and the response by fraction-free elimination."""
    if cov.ndim != 2 or not len(cov) or not np.array_equal(cov, cov.T):
        raise ValueError("not a symmetric covariance")
    ratios = [[float(v).as_integer_ratio() for v in row] for row in cov]
    scale = max(d for row in ratios for _, d in row)
    obs = [float(t).as_integer_ratio() for t in y]
    base = max(d for _, d in obs)
    values = [num * (base // den) for num, den in obs]
    a = [
        [num * (scale // den) for num, den in row] + [1, b]
        for row, b in zip(ratios, values, strict=True)
    ]
    n = len(a)
    previous = 1
    for i, row in enumerate(a):
        if row[i] <= 0:
            raise ValueError("covariance is not positive definite")
        for lower in a[i + 1 :]:
            left = lower[i]
            for j in range(i + 1, n + 2):
                lower[j] = divide(row[i] * lower[j] - left * row[j], previous)
        previous = row[i]

    def adjugate(col, rhs):
        z = [0] * n
        for i in reversed(range(n)):
            r = previous * a[i][col] - sum(a[i][j] * z[j] for j in range(i + 1, n))
            z[i] = divide(r, a[i][i])
        for row, b in zip(ratios, rhs, strict=True):
            dot = sum(
                num * (scale // den) * x for (num, den), x in zip(row, z, strict=True)
            )
            if dot != previous * b:
                raise ValueError("uncertified solve")
        return z

    z = adjugate(n, [1] * n)
    u = adjugate(n + 1, values)
    total = sum(z)
    v = F(previous, scale * total)
    raw_score = F(
        scale * sum(x * b for x, b in zip(u, values, strict=True)), previous * base**2
    )
    return [F(x, total) for x in z], v, raw_score


@dataclass
class Fit:
    indices: np.ndarray
    weight: list
    mean: F
    variance: F
    score: F


def fit(y, cov, indices):
    if not len(indices) or len(set(indices)) != len(indices):
        raise ValueError("empty or duplicated sample")
    block = cov[np.ix_(indices, indices)]
    w, var, raw_score = solve(block, y[indices])
    mean = sum(t * F(float(obs)) for t, obs in zip(w, y[indices], strict=True))
    full = [F(0)] * len(y)
    for j, t in zip(indices, w, strict=True):
        full[j] = t
    return Fit(indices, full, mean - 19, var, raw_score - mean**2 / var)


def summarize(data, stream, alternative=False):
    y, cov, names, _, controls, _, selected = data
    fits = {key: fit(y, cov, idx) for key, idx in selected.items()}
    full = fits["full"]
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(
        [
            "mask",
            "hosts",
            "curves",
            "difference_mag",
            "sigma_mag",
            "upper_95",
            "upper_99",
            "upper_995",
            "active_weight",
        ]
    )
    for key, hosts in controls.items():
        control = fits[key]
        active = [j for j, h in enumerate(names) if h not in hosts]
        if any(control.weight[j] for j in active) or sum(control.weight) != 1:
            raise ValueError("invalid control")
        weight = sum(full.weight[j] for j in active)
        expected = ALTERNATIVE_WEIGHT if alternative else WEIGHT
        if key == EDGE and abs(weight - expected) >= F("1e-15"):
            raise ValueError("active weight differs from the model")
        d = float(full.mean - control.mean)
        sigma = np.sqrt(float(control.variance - full.variance))
        delta = np.array(
            [float(t - u) for t, u in zip(full.weight, control.weight, strict=True)]
        )
        np.testing.assert_allclose(delta @ cov @ delta, sigma**2, rtol=1e-12, atol=0)
        np.testing.assert_allclose(delta @ y, d, atol=1e-14, rtol=0)
        bounds = d + sigma * ndtri([0.95, 0.99, 0.995])
        writer.writerow(
            [
                key,
                len(hosts),
                len(control.indices),
                *(f"{v:.10f}" for v in (d, sigma, *bounds, float(weight))),
            ]
        )
    return fits
