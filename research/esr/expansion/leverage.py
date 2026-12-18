"""How precisely must a finite or point clock be measured to time z=1.8 to 2.2?"""

import csv
from fractions import Fraction
from math import exp, expm1, log
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

import certificate
from forecasts import Forecast, DRIFT
from histories import menu
from resolution import proof, extra
from observations import HERE, K, options, write, pinned

LOW, HIGH = 1.8, 2.2
RADIUS = 0.045
OLDER = "0179fea23f7870a989daa60d436af56ee85f5fb5d5ceb81d9e6c13f08201a01e"


def spans(left, right):
    if not LOW <= left <= right <= HIGH:
        raise ValueError("clock window outside target")
    return (
        log((1 + left) / (1 + LOW)),
        log((1 + right) / (1 + left)),
        log((1 + HIGH) / (1 + right)),
    )


def point(z, cap):
    before, _, r = spans(z, z)
    if cap <= 0:
        raise ValueError("positive slope cap required")
    return K * (before - expm1(-cap * r) / cap), K * (expm1(cap * before) / cap + r)


def finite(left, right, cap):
    """Sharp ratios of total to measured duration, with the switch in log(1+z)."""
    before, w, r = spans(left, right)
    if w <= 0 or cap <= 0:
        raise ValueError("positive interval and slope cap required")
    if before + r == 0:
        return [(1.0, 0.0), (1.0, 0.0)]
    out = []
    for upper in (False, True):
        A = expm1(cap * before) / cap if upper else before
        B = r if upper else -expm1(-cap * r) / cap

        def derivative(t):
            y = exp(-cap * t)
            if upper:
                return cap * A * (w - t) - B * (1 - y)
            return A * (1 - y) - cap * B * y * (w - t)

        t = brentq(derivative, 0, w, xtol=1e-15)
        y = exp(-cap * t)
        area = -expm1(-cap * t) / cap + (w - t) * (y if upper else 1)
        out.append((1 + (A + B * y) / area, t))
    return out


def target(bounds, central, rate):
    a, b = bounds
    if rate:
        # Invert H +/- e. The radius includes the worst allowed shape change.
        def duration(e):
            return a / (central + e), b / (central - e)
    else:

        def duration(e):
            return a * (central - e), b * (central + e)

    low, high = duration(0)

    def excess(e):
        u, v = duration(e)
        return (v - u) / 2 - RADIUS

    if excess(0) > 0:
        return [low, high, (high - low) / 2, "", "", "", ""]
    width = brentq(excess, 0, 0.99 * central)
    return [low, high, (high - low) / 2, width, width / central, *duration(width)]


def design(out):
    file = HERE.parent / "chronometry" / "older.csv"
    pinned(file, OLDER)
    with file.open() as f:
        source = list(csv.DictReader(f))
    anchor = []
    jobs = []
    for row in source:
        if row["reconstruction"] == "constant_H_transport":
            continue
        left, right = [float(row[k]) for k in ("low_z", "high_z")]
        a, m, b = [float(row["dt_" + k]) for k in ("low", "centre", "high")]
        for cap in (1.5, 2.0, 3.0, 4.0):
            (u, t), (v, s) = finite(left, right, cap)
            anchor.append(
                [
                    row["reconstruction"],
                    left,
                    right,
                    cap,
                    t,
                    s,
                    u,
                    v,
                    u * m,
                    v * m,
                    u * a,
                    v * b,
                ]
            )
            jobs.append(
                [
                    row["reconstruction"],
                    "Gyr",
                    left,
                    right,
                    cap,
                    m,
                    *target((u, v), m, False),
                ]
            )
    for cap in (1.5, 2.0, 3.0, 4.0):
        for z, h in ((1.965, 186.5), (2.0, 200.0)):
            jobs.append(
                ["point", "km/s/Mpc", z, z, cap, h, *target(point(z, cap), h, True)]
            )
        for left, right in [(1.85, 2.15), (1.9, 2.1), (1.8, 2.2)]:
            u, v = [v for v, t in finite(left, right, cap)]
            m = spans(left, right)[1] * K / 200
            jobs.append(
                ["window", "Gyr", left, right, cap, m, *target((u, v), m, False)]
            )
    write(
        out / "clock_windows.csv",
        "reconstruction z1 z2 cap lower_switch upper_switch multiplier_lo multiplier_hi exact_lo exact_hi mapped_lo mapped_hi",
        anchor,
    )
    write(
        out / "clock_design.csv",
        "type unit z1 z2 cap measured exact_lo exact_hi shape_radius_Gyr max_error fractional_error edge_lo edge_hi",
        jobs,
    )


def forecasts(out):
    h, _, qs = certificate.pair(out)
    m = menu()[certificate.LABEL]
    curves = [np.array(list(map(float, [h, *q[1:]]))) for q in qs]
    jobs = [
        Forecast("age_Gyr", LOW, HIGH),
        Forecast("H_ratio", 2.0, 1.5),
        Forecast("H_ratio", 0.7, 1.5),
    ]
    for z in (1.8, 1.965, 2.0, 2.2):
        jobs.extend((Forecast("H", z), Forecast(DRIFT, z)))
    records = []
    for job in jobs:
        fn = job.operator(m)
        a, b = [float(fn(theta)[0]) for theta in curves]
        if job.kind == "H":
            exact = [
                float(
                    h
                    / certificate.values(certificate.power(q), Fraction(str(job.z)))[0]
                )
                for q in qs
            ]
            np.testing.assert_allclose([a, b], exact, atol=1e-10, rtol=0)
        gap = abs(a - b)
        records.append(
            [job.kind, job.z, job.end, a, b, gap, gap / 2, gap / (2 * norm.ppf(0.95))]
        )
    write(
        out / "clock_pair.csv",
        "observable z1 z2 short long gap half_gap sigma_for_5pct",
        records,
    )


if __name__ == "__main__":
    a = options(extra)
    if not a.replay:
        design(a.out)
        forecasts(a.out)
    proof(
        a,
        "window.plumb",
        (HERE / "leverage/window.plumb").read_text(),
        "window_proof.csv",
    )
