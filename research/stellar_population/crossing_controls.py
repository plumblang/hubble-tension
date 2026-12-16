"""Remove the two fitted common slopes using the screened NGC 4639 control."""

from decimal import Decimal
from fractions import Fraction as F

import numpy as np

from panel_rows import HOSTS, packed, require
from geometric import solve
from survey_response import table, units

PAIRS = ((1852, 1851), (1851, 1732))


def contrasts(d):
    indices = {int(k): j for j, k in enumerate(d.indices)}
    control = np.flatnonzero(d.group == HOSTS.index("N4639"))
    require(len(control) == 30 and len(indices) == len(d.indices), "control sample")
    matrix = np.array(
        [[1, F(p), F(z)] for p, z in zip(d.period, d.metal, strict=True)], dtype=object
    )
    q = matrix[control]
    gram = q.T @ q
    result = []
    for i, j in PAIRS:
        a, b = indices[i], indices[j]
        require(d.group[a] == d.group[b] == HOSTS.index("N5643"), "target rows")
        weights = np.full(len(d.indices), F(0), dtype=object)
        weights[a], weights[b] = F(1), F(-1)
        weights[control] = q @ solve(gram, matrix[b] - matrix[a])
        require(
            all(v == 0 for v in weights @ matrix) and sum(weights[control]) == 0,
            "uncancelled slope",
        )
        require(
            sum(abs(weights[control])) < F("2.265") and weights @ weights < F("2.234"),
            "excess leverage",
        )
        result.append(weights)
    return np.array(result)


def sources(d):
    first, second = contrasts(d)
    lookup = {int(r["equation0"]): r for r in table("membership") if r["equation0"]}
    data = []
    for i, key in enumerate(d.indices):
        r = lookup[int(key)]
        require(
            r["host"] == HOSTS[d.group[i]]
            and d.labels[i] == f"r22_{key:04d}_{r['host']}_{r['id']}",
            "control catalogue join",
        )
        data.append(
            (
                d.labels[i],
                key,
                d.group[i] + 1,
                format(Decimal.from_float(d.period[i]), "f"),
                format(Decimal.from_float(d.metal[i]), "f"),
                first[i].numerator,
                first[i].denominator,
                second[i].numerator,
                second[i].denominator,
                units(r["min_photflam"]),
                units(r["max_photflam"]),
            )
        )
    return packed("id row group p z num1 den1 num2 den2 lo hi", data).encode()


def report(d):
    weights = contrasts(d)
    support = np.flatnonzero(np.any(weights != 0, axis=0))
    require(len(support) == 33, "contrast support")
    v = np.frompyfunc(F, 1, 1)(d.metric[np.ix_(support, support)])
    y = weights[:, support]
    variance = y @ v @ y.T
    result = []
    for k, (i, j) in enumerate(PAIRS):
        sd = (F(".7476175244"), F(".5700325407"))[k]
        require(
            (sd - F("1e-10")) ** 2 < variance[k, k] < (sd + F("1e-10")) ** 2,
            "control variance",
        )
        w = weights[k]
        result.append(
            (
                i,
                j,
                f"{float(sum(abs(w)) - 2):.12f}",
                f"{float(w @ w):.12f}",
                f"{1000 * np.sqrt(float(variance[k, k])):.9f}",
                f"{float(variance[0, 1]):.12f}",
            )
        )
    return packed(
        "positive negative control_l1 weight_norm_squared sigma_mmag cross_covariance_mag2",
        result,
    )
