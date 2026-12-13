"""Identify the within-redshift bijection implied by a printed-error model."""

from collections import defaultdict
import csv
from dataclasses import dataclass
from decimal import Decimal as D
import hashlib
import io
import itertools
from math import isqrt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PINS = {
    "Pantheon+SH0ES.dat": "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8",
    "Pantheon+SH0ES_STATONLY.cov": "9f177129a332735d3637affd20054080d5260815f3ca0809120c05b2c902297f",
    "Pantheon+SH0ES_STAT+SYS.cov": "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc",
    "candidate-order.csv": "64bc920e6ac046e6392e806a1828224df06612f1f940ba2f7e89546283e06cf8",
}
N = 1701
UNIT = 40000


def payload(directory, name):
    raw = (directory / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != PINS[name]:
        raise ValueError(f"{name} differs from reviewed bytes")
    return raw


def exact(value, scale):
    scaled = D(value) * scale
    if not scaled.is_finite() or scaled != int(scaled):
        raise ValueError("unrepresentable input")
    return int(scaled)


def diagonal(raw):
    stream = io.BytesIO(raw)
    if int(next(stream)) != N:
        raise ValueError("wrong matrix dimension")
    diag = [
        exact(line.decode(), 10**8) for line in itertools.islice(stream, 0, None, N + 1)
    ]
    if len(diag) != N or min(diag) <= 0 or raw.count(b"\n") != N * N + 1:
        raise ValueError("incomplete or nonpositive diagonal")
    return diag


@dataclass
class Release:
    rows: list
    stat: list
    total: list
    support: np.ndarray

    def groups(self):
        by_z = defaultdict(list)
        for i, row in enumerate(self.rows):
            by_z[D(row["zHD"])].append(i)
        return by_z.values()


def load(directory):
    lines = payload(directory, "Pantheon+SH0ES.dat").decode().splitlines()
    header = lines[0].split()
    if len(set(header)) != len(header):
        raise ValueError("duplicate column")
    rows = [
        dict(zip(header, line.split(), strict=True))
        for line in lines[1:]
        if line.strip()
    ]
    if len(rows) != N or any(r["IS_CALIBRATOR"] not in {"0", "1"} for r in rows):
        raise ValueError("unexpected row count or flags")
    raw = payload(directory, "Pantheon+SH0ES_STATONLY.cov")
    stat = diagonal(raw)
    support = np.fromstring(raw, dtype=float, sep=" ")[1:].reshape(N, N) != 0
    if not np.array_equal(support, support.T):
        raise ValueError("asymmetric statistical support")
    total = diagonal(payload(directory, "Pantheon+SH0ES_STAT+SYS.cov"))
    return Release(rows, stat, total, support)


def rounding(row):
    d = exact(row["m_b_corr_err_DIAG"], 10**6)
    if not 100000 <= d < 10000000:
        raise ValueError("unexpected plotting precision")
    step = 1 if d < 1000000 else 10
    return (2 * d - step) ** 2, (2 * d + step) ** 2


def edge(data, i, j, *, lattice_only=False, uncertain=False):
    row = data.rows[i]
    if D(row["zHD"]) != D(data.rows[j]["zHD"]):
        raise ValueError("redshift mismatch")
    low, high = rounding(row)
    cal = int(row["IS_CALIBRATOR"])
    s, v = data.stat[j], data.total[j]
    if uncertain:
        # Allow half a printed digit per contributing covariance diagonal.
        e = UNIT // 2 if cal or lattice_only else UNIT
        low, high = low - e, high + e
    target = (low - 1) // UNIT - v
    k = isqrt(target) + 1 if target >= 0 else 0
    term = k * k if cal or lattice_only else s
    match = low <= UNIT * (v + term) <= high
    return low, high, v, s, k, cal, int(match)


def recover(data, **options):
    order = [-1] * len(data.rows)
    alternatives = 0
    for group in data.groups():
        choices = {
            i: {j for j in group if edge(data, i, j, **options)[-1]} for i in group
        }
        alternatives += sum(len(c) > 1 for c in choices.values())
        if len(group) > 5:
            raise ValueError("unexpected group size")
        valid = [
            p
            for p in itertools.permutations(group)
            if all(j in choices[i] for i, j in zip(group, p, strict=True))
        ]
        if len(valid) != 1:
            raise ValueError(
                f"expected a unique matching at rows {group}, got {len(valid)}"
            )
        for i, j in zip(group, valid[0], strict=True):
            order[i] = j
    if sorted(order) != list(range(len(order))):
        raise ValueError("not a permutation")
    return order, alternatives


def candidate():
    records = csv.reader(payload(HERE, "candidate-order.csv").decode().splitlines())
    if next(records) != ["table_index", "covariance_index"]:
        raise ValueError("unexpected mapping header")
    rows = [(int(i), int(j)) for i, j in records]
    if [i for i, _ in rows] != list(range(N)) or sorted(j for _, j in rows) != list(
        range(N)
    ):
        raise ValueError("incomplete row map")
    return [j for _, j in rows]


def graph(data, order):
    """Check statistical links using only flags, literal CIDs and nonzero support."""
    cal = np.array([r["IS_CALIBRATOR"] == "1" for r in data.rows])
    cid = np.array([r["CID"] for r in data.rows])
    support = data.support[np.ix_(order, order)]
    active = support.sum(axis=1)
    dense = active == cal.sum()
    outside = np.triu(~(cal[:, None] & cal), 1)
    repeated = outside & (cid[:, None] == cid)
    found = outside & support
    missing = list(zip(*np.where(repeated & ~found), strict=True))
    return (
        int(sum(dense != cal)),
        int(found.sum()),
        int((found & ~repeated).sum()),
        [(int(i), int(j)) for i, j in missing],
    )


def verify(data):
    q, ambiguous = recover(data)
    if ambiguous or q != candidate():
        raise ValueError("reconstruction differs from frozen hypothesis")
    for options in [dict(lattice_only=True), dict(uncertain=True)]:
        other, multi = recover(data, **options)
        if other != q:
            raise ValueError("sensitivity differs")
        print(options, "same permutation, rows with multiple choices", multi)
    z = np.array([float(r["zHD"]) for r in data.rows])
    if not np.all(np.diff(z) >= 0):
        raise ValueError("unsorted table")
    print(
        "Local quicksort agrees",
        np.array_equal(np.argsort(z, kind="quicksort"), q),
        "NumPy",
        np.__version__,
    )
    for name, p in [
        ("published", list(range(N))),
        ("candidate", q),
        ("inverse", np.argsort(q).tolist()),
    ]:
        counts = [
            sum(
                edge(data, i, j)[-1]
                for i, j in enumerate(p)
                if int(data.rows[i]["IS_CALIBRATOR"]) == c
            )
            for c in (0, 1)
        ]
        print(
            name, "matches (noncalibrator, calibrator)", counts, "graph", graph(data, p)
        )
    return q
