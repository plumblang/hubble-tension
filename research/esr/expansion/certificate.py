"""Independent bounds on the separation of one difficult pair, including full C."""

import csv
from fractions import Fraction as F
import io
from math import comb
import re

import numpy as np

from candles import ORDER_SHA
from observations import HERE, SOURCES, get_data, load_table, options, pinned, write

S = 10**8
LABEL = "b0_12_123456789abc"


def pair(out):
    with (out / "alternatives.csv").open() as src:
        a, b = [
            r
            for r in csv.DictReader(src)
            if r["panel"] == "pp_ceph"
            and r["model"] == LABEL
            and r["choice"] == "fixed_cap"
            and r["limit"] == "3.2"
        ]
    if (a["side"], b["side"]) != ("short", "long") or any(
        a[key] != b[key] for key in ("h", "mag", "step", "amp")
    ):
        raise ValueError("pair calibration")
    qs = [[F(1)] + [F(row[f"p{j}"]) for j in range(1, 13)] for row in [a, b]]
    return F(a["h"]), F(a["amp"]), qs


def power(q):
    n = len(q) - 1
    return [
        comb(n, j) * sum((-1) ** (j - i) * comb(j, i) * q[i] for i in range(j + 1))
        for j in range(n + 1)
    ]


def values(q, z):
    u = z * F(2, 5)
    return sum(v * u**j for j, v in enumerate(q)), z * sum(
        v * u**j / (j + 1) for j, v in enumerate(q)
    )


def logbound(x, n):
    """atanh series with an absolute geometric bound on the omitted tail."""
    if x <= 0:
        raise ValueError("nonpositive argument")
    t = (x - 1) / (x + 1)
    mid = 2 * sum(t ** (2 * j + 1) / (2 * j + 1) for j in range(n))
    radius = 2 * abs(t) ** (2 * n + 1) / ((2 * n + 1) * (1 - t * t))
    return mid, radius


def supernova(qs, z):
    a, da = logbound(F(2), 16)
    b, db = logbound(F(5, 4), 16)
    ln10, rad = 3 * a + b, 3 * da + db
    out = []
    for x in z:
        lo, hi = [values(q, x)[1] for q in qs]
        log, err = logbound(hi / lo, 6)
        estimate = round(S * 5 * log / ln10)
        if (
            abs(S * 5 * log - estimate * ln10) + S * 5 * err + abs(estimate) * rad
            >= ln10 - rad
        ):
            raise ValueError("distance bound")
        out.append(estimate)
    return np.array(out, dtype=np.int64)


def gram_sn(A, w):
    # C=A/(2*S). Show C-2*dd' is positive definite by subtracting a
    # quantized Gram matrix and checking strict row diagonal dominance.
    n = len(A)
    if not np.array_equal(A, A.T) or int(abs(A).max()) > 2 * S or int(abs(w).max()) > S:
        raise ValueError("input bound")
    B = A * (S // 2) - 2 * np.outer(w, w)
    gram = np.linalg.cholesky(B / S**2 - 1e-4 * np.eye(n))
    L = np.rint(S * gram).astype(np.int64)
    cap = int(np.abs(L).max())
    if n * cap**2 + 4 * S**2 > 2**63 - 1:
        raise ValueError("Gram overflow")
    E = B - L @ L.T
    # True d differs from w/S by < 1/S on each axis, including the
    # calibrator rows whose true and estimated differences are both zero.
    uncertainty = 2 * (abs(w[:, None]) + abs(w[None, :]) + 1)
    if (
        n * (int(abs(E).max()) + int(uncertainty.max())) + 2 * int(abs(E).max())
        > 2**63 - 1
    ):
        raise ValueError("row overflow")
    margin = np.diag(E) + abs(np.diag(E)) - (abs(E) + uncertainty).sum(axis=1)
    return int(margin.min())


def sn_input(cache, qs):
    rows = load_table(cache / SOURCES[0][1])
    cal = np.array([int(r["IS_CALIBRATOR"]) for r in rows], bool)
    flagged = {
        r["CID"] for i, r in enumerate(rows) if cal[i] or int(r["USED_IN_SH0ES_HF"])
    }
    use = np.array(
        [
            i
            for i, r in enumerate(rows)
            if cal[i] or (F(r["zHD"]) > F(1, 100) and r["CID"] not in flagged)
        ]
    )
    if len(use) != 1375 or sum(cal[use]) != 77:
        raise ValueError("calibrated sample")
    z = [F(rows[i]["zHD"]) for i in use if not cal[i]]
    w = np.zeros(len(use), dtype=np.int64)
    w[~cal[use]] = supernova(qs, z)
    raw = (cache / SOURCES[1][1]).read_bytes()
    if not re.fullmatch(rb"1701\n(?:-?\d+\.\d{8}\n)+", raw):
        raise ValueError("covariance precision")
    entries = np.fromstring(
        raw[5:].replace(b".", b""), dtype=np.int64, sep="\n"
    ).reshape((1701, 1701))
    if int(abs(entries).max()) > S:
        raise ValueError("covariance magnitudes")
    order = pinned(HERE.parents[1] / "pantheon_axes" / "candidate-order.csv", ORDER_SHA)
    a, b = np.loadtxt(io.BytesIO(order), delimiter=",", skiprows=1, dtype=int).T
    if not np.array_equal(a, np.arange(1701)) or not np.array_equal(a, np.sort(b)):
        raise ValueError("permutation")
    for name, idx in (("positional", a[use]), ("candidate", b[use])):
        matrix = entries[np.ix_(idx, idx)]
        yield name, matrix + matrix.T, w


def small_input(lib, h, amp, qs, label):
    axes, covfile, ceiling = {
        "clock": ("cc_moresco15_axes", "cc_moresco15_cov", F(7, 10)),
        "bao": ("desi_dr2_bao.axes", "desi_dr2_bao.cov", F(93, 10)),
    }[label]
    lib.block({"clock": "cc_moresco15", "bao": "desi_dr2_bao"}[label])
    table = lib.data(axes + ".json")["items"]
    cov = [[F(y) for y in r] for r in lib.data(covfile + ".json")["entries"]]
    w = []
    for row in table:
        z = F(row["coordinate"].removeprefix("z="))
        role = row["role"]
        predictions = []
        for q in qs:
            r, area = values(q, z)
            if role == "bao.d_v_over_r_d":
                cube = amp**3 * z * r * area**2
                y = F(round(float(cube) ** (1 / 3) * 2 * S), 2 * S)
                if not (y - F(1, 2 * S)) ** 3 < cube < (y + F(1, 2 * S)) ** 3:
                    raise ValueError("cube root")
            else:
                y = {
                    "cc.bc03_rate": h / r,
                    "bao.d_h_over_r_d": amp * r,
                    "bao.d_m_over_r_d": amp * area,
                }[role]
            predictions.append(y)
        w.append(predictions[1] - predictions[0])
    return cov, w, ceiling


def gram_small(C, w, t, rounded):
    n = len(w)
    d = np.array(w, float)
    trial = np.linalg.cholesky(
        np.array(C, float) - np.outer(d, d) / float(t) - np.eye(n) * 1e-6
    )
    scale = 10**12
    factor = [[F(round(y * scale), scale) for y in row] for row in trial]
    margins = []
    for i in range(n):
        terms = []
        for j in range(n):
            B = C[i][j] - w[i] * w[j] / t
            value = B - sum(a * b for a, b in zip(factor[i], factor[j], strict=True))
            err = ((abs(w[i]) + abs(w[j])) / S + F(1, S * S)) / t
            terms.append((value if i == j else -abs(value)) - (err if rounded else 0))
        margins.append(sum(terms))
    return min(margins)


def main():
    args = options()
    lib = get_data(args)
    h, amp, qs = pair(args.out)
    qs = list(map(power, qs))
    records = []
    for label in ("clock", "bao"):
        C, w, t = small_input(lib, h, amp, qs, label)
        margin = gram_small(C, w, t, rounded=label == "bao")
        d = np.asarray(w, float)
        val = d @ np.linalg.solve(np.asarray(C, float), d)
        records.append([label, len(w), float(t), float(margin), val])
    for label, A, w in sn_input(args.cache, qs):
        margin = gram_sn(A, w)
        d = w / S
        val = d @ np.linalg.solve(A / (2 * S), d)
        records.append([label, len(w), 0.5, margin / S**2, val])
    if min(r[3] for r in records) <= 0:
        raise ValueError(records)
    write(
        args.out / "separation_proof.csv",
        "case n ceiling margin approximate_d2",
        records,
    )
    print(records)


if __name__ == "__main__":
    main()
