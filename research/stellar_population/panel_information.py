"""Check the mean-vector and Gaussian information certificates for the panel."""

from fractions import Fraction as F

import numpy as np
from scipy.special import ndtr, ndtri

from balance import COV_BITS, objective
from influence import integral
from information import SIZE, Z_SIZE_LO, _normal_power_upper, normal
from panel_rows import HOSTS, STEP, WEIGHTS, inj, packed, require
from panel_selection import FIELD, means, weights

BIAS = F("0.003")


def bounds(value):
    if isinstance(value, str):
        return F(value), F(value)
    a, b = F(value["lo"]), F(value["hi"])
    require(a <= b, "reversed enclosure")
    return a, b


def coefficients(measures, dof):
    require(int(measures["dof"]) == dof and F(measures["spd.m"]) > 0, "uncertified fit")
    require(
        {k[5:] for k in measures if k.startswith("qhat.")} == set(HOSTS), "host axes"
    )
    intervals = [bounds(measures["qhat." + h]) for h in HOSTS]
    require(
        all(-BIAS < lo <= hi < BIAS for lo, hi in intervals), "offset beyond allowance"
    )
    return intervals


def contrast(intervals):
    pairs = [
        sorted((w * a, w * b)) for w, (a, b) in zip(WEIGHTS, intervals, strict=True)
    ]
    return tuple(map(sum, zip(*pairs, strict=True)))


def host_limits(intervals):
    # With a floating common zero, centre the eleven differences and split
    # the remainder equally between the two hypotheses.
    lo, hi = zip(*intervals, strict=True)
    smallest = (max(lo) - min(hi)) / 4
    largest = (max(hi) - min(lo)) / 4
    require(F(".00059809187") < smallest <= largest < F(".00059809189"), "field range")
    require(F(".00219764216") < max(lo) <= max(hi) < F(".00219764218"), "field maximum")
    require(min(lo) > -max(lo), "larger negative offset")
    require(
        lo[4] > max(hi[:4] + hi[5:]) and hi[1] < min(lo[:1] + lo[2:]),
        "extremal host identity",
    )
    return largest


def information(data, trial, findings):
    require(
        set(findings) == {"fixed_hosts", "matched_hosts", "unadjusted", "adjusted"},
        "missing information check",
    )
    for name, item in findings.items():
        require(
            item["disposition"]["outcome"]["outcome"] == "compared", f"failed {name}"
        )
    all_rows = np.ones(len(data.group), dtype=bool)
    d = data.signal - FIELD[data.group]
    table = {}
    for name, mask in (("fixed_hosts", all_rows), ("matched_hosts", trial.after)):
        fit = coefficients(findings[name]["measures"], int(mask.sum()) - len(HOSTS))
        eta = means(data.group, mask, d)
        np.testing.assert_allclose([float(x[0]) for x in fit], eta, atol=2e-14, rtol=0)
        np.testing.assert_allclose([float(x[1]) for x in fit], eta, atol=2e-14, rtol=0)
        if name == "matched_hosts":
            np.testing.assert_allclose(
                trial.matched + eta, trial.physical, atol=5e-14, rtol=0
            )
        table[name] = eta
        limit = host_limits(fit)
        lo, hi = contrast(fit)
        require(hi - lo < F("1e-14"), "unresolved host contrast")
        print(
            f"{name}: gap {float(lo) * 1e3:.9f} mmag, "
            f"two-sided host allowance with a free zero point {float(limit) * 1e3:.9f} mmag"
        )
    # An exact variance for the one signed contrast, separate from deterministic shifts.
    w = weights(data.group, all_rows)
    variance = objective(integral(data.metric, COV_BITS), w)
    require(
        F(".11150794924") ** 2 < variance < F(".11150794925") ** 2, "panel variance"
    )
    fixed = float(np.array(w, float) @ data.signal)
    sigma = float(variance) ** 0.5
    print(f"Released covariance metric: contrast sigma {sigma:.9f} mag")
    for rival, gap in (("common", fixed), ("field", fixed - float(STEP))):
        print(
            f"  {rival} one-sided simple power {ndtr(gap / sigma - ndtri(0.995)):.9f}"
        )

    # Independent whitened QR checks the native validated GLS projection.
    qr = inj.WhitenedFit(data.assignment.astype(float), data.metric)
    eta = qr.coefficients(d)
    table["adjusted"] = eta
    qhat = coefficients(findings["adjusted"]["measures"], 504)
    for side in (0, 1):
        np.testing.assert_allclose(
            [float(pair[side]) for pair in qhat], eta, atol=2e-13, rtol=0
        )
    require(normal(Z_SIZE_LO)[1] < 1 - SIZE, "normal critical value")
    for name, key, y, distance, ceiling in (
        ("unadjusted", "chi2", qr.whiten(d), F(".10336"), F(".006710")),
        ("adjusted", "chi2_min", qr.residual(d), F(".096323"), F(".006579")),
    ):
        a, b = bounds(findings[name]["measures"][key])
        require(0 < a <= b < distance**2 and b - a < F("1e-12"), "distance enclosure")
        require(
            abs(float((a + b) / 2) - y @ y) < 1e-12, "independent distance mismatch"
        )
        require(_normal_power_upper(distance) < ceiling, "power bound")
        print(
            f"515-star {name} distance squared {float(b):.12f}, "
            f"one-sided guaranteed power at most {float(ceiling):.6f}"
        )
    return packed(
        "host weight fixed_gap_mag matched_gap_mag gls_offset_mag",
        (
            (
                h,
                w,
                *(
                    f"{table[k][i]:.12f}"
                    for k in ("fixed_hosts", "matched_hosts", "adjusted")
                ),
            )
            for i, (h, w) in enumerate(zip(HOSTS, WEIGHTS, strict=True))
        ),
    )
