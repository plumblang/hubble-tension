#!/usr/bin/env python3
"""Check the dust light cone, reconstruct the Pantheon+ point, and replay covered scores."""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
C = 299792.458  # km/s
HUBBLE_TIME = (648000 / np.pi * 149597870700) * 1000 / (365.25 * 86400 * 1e9)
LANE_F = 0.675  # Lane et al. arXiv:2311.01438v2, section 4.5 and Figs. 1, 8.
BARE_PIVOT = 50
AGE_MEAN, AGE_SIGMA, AGE_SHIFT = 13.61, 0.25, 0.23
DELAY_BOX = (0.2, 0.4)
BARE_BOX = (40, 65)
SN_BUDGET, DOVEKIE_BUDGET, LADDER_BUDGET, AGE_BUDGET = 40, 27, 9, 9


def n(f):
    return 4 * f**2 + f + 4


def rate_conversion(f):
    return n(f) / (2 * (2 + f))


def times(f, bare, x=1):
    """Volume and wall time in Gyr at x = (t/t0)^(1/3)."""
    t0 = HUBBLE_TIME * (2 + f) / (3 * bare)
    b = 2 * (1 - f) * t0 / (3 * f)
    t = t0 * x**3
    return t, (2 * t + b * np.log1p(t / b)) / 3


def distances(z, f, bare):
    """Dimensionless tracker inversion and the Wiltshire/Lane analytic primitive."""
    def residual(r):
        a = 2 / (2 + f)
        return ((1 + f / (1 - f) * r)**3
                * (1 + (3 * a - 1) * r + 3 * a*a * r*r / (1 - r) + a**3 * r**3 / (1 - r)**2)
                - (1 + z)**3)

    r = brentq(residual, 0, 4 / 5, xtol=1e-15)
    x = np.cbrt((1 - r) / (1 + f / (1 - f) * r))
    assert (1 + z)**(-2 / 3) - 1e-15 <= x <= (1 + z)**(-1 / 3) + 1e-15
    k = np.cbrt(2 * (1 - f) / (3 * f))
    dx = 1 - x
    ln_arg = 1 + 3 * k * dx * (k*k - x) / (((k - 1 / 2)**2 + 3 / 4) * (x + k)**2)
    angle = np.arctan(np.sqrt(3) * k * dx / (2 * (k - 1 / 4)**2 + x * (2 - k) - 1 / 8))
    assert ln_arg >= 1 / 4
    path = 2 * dx + k / 6 * np.log(ln_arg) + k / np.sqrt(3) * angle
    assert path >= 2 * dx
    da = C * (2 + f) / (3 * bare) * x*x * path
    return x, da, (1 + z)**2 * da


def direct(z, f, bare):
    """Independent Lane A4/A6/A7 replay in dimensional volume time."""
    rate = bare / HUBBLE_TIME
    t0 = (2 + f) / (3 * rate)
    b = 2 * (1 - f) * (2 + f) / (9 * f * rate)

    def fv(t):
        return 3 * f * rate * t / (3 * f * rate * t + (1 - f) * (2 + f))

    def redshift(t):
        return (2**(4 / 3) * np.cbrt(t) * (t + b) / (np.cbrt(f) * rate * t * (2 * t + 3 * b)**(4 / 3))) - 1

    t = brentq(lambda t: redshift(t) - z, t0 / 100, t0, xtol=1e-14) if z > 0 else t0
    integral = quad(lambda u: 2 / ((2 + fv(u)) * u**(2 / 3)), t, t0, epsabs=1e-12)[0]
    da = C * t**(2 / 3) * integral / HUBBLE_TIME
    wall = quad(lambda u: 1 / (1 + fv(u) / 2), 0, t, epsabs=1e-12)[0]
    return t, wall, da


def modulus(zs, f, bare):
    return np.array([25 + 5 * np.log10(distances(z, f, bare)[2]) for z in zs])


def series_coefficient(f):
    # Lane Eq. (A8), coefficient of z in ln(d_L H0 / (c z)).
    return (24*f**4 - 23*f**3 + 99*f*f + 8) / (2 * n(f)**2)


def check_geometry(zs):
    # The Duley row is radiation-inclusive. Compare its rounded late-time
    # central values to the dust limit using the quoted bare scale.
    for label, f, bare in [
        ("Wiltshire 2007", 0.759, 48.4),
        ("Duley Table 1 (Planck angular/drag-scale matching)", 0.695, 50.1),
        ("Lane section 4.5 (scale illustrative)", LANE_F, BARE_PIVOT),
        ("Seifert section 3, Fig. 1 (scale illustrative)", 0.737, BARE_PIVOT),
    ]:
        dressed = bare * rate_conversion(f)
        t0, wall0 = times(f, bare)
        print(f"{label}: F={f}, Hbare={bare:.4f}, H0={dressed:.6f}, t0={t0:.6f}, wall={wall0:.6f}")
        for z in [0, 1e-5, *zs]:
            x, da, dl = distances(z, f, bare)
            t, wall, da_direct = direct(z, f, bare)
            np.testing.assert_allclose(times(f, bare, x), [t, wall], atol=3e-13, rtol=0)
            q = x / np.cbrt(1 - f + f * x**3)
            coeff = f / ((1 - f) * (2 + f))
            assert abs((1 + z) * q*q - 1 - coeff * (1 - q**3 + f * (1 - q**6))) < 1e-13
            np.testing.assert_allclose([da, dl], [da_direct, (1 + z)**2 * da_direct], atol=5e-9, rtol=0)
        z = 1e-5
        dl = distances(z, f, bare)[2]
        assert abs(np.log(dl * dressed / (C * z)) / z - series_coefficient(f)) < 4e-5
        # The dressed rate follows from the lapse times the derivative of ln(a_bar/lapse).
        for x in [0.7, 0.9, 1.0]:
            t = t0 * x**3
            dt = t * 1e-5
            def log_a(tt):
                u = (tt / t0)**(1 / 3)
                s = 1 - f + f * u**3
                fv = f * u**3 / s
                return 2 * np.log(u) + np.log(s) / 3 - np.log1p(fv / 2)
            fv = f * x**3 / (1 - f + f * x**3)
            numeric_h = (1 + fv / 2) * (log_a(t + dt) - log_a(t - dt)) / (2 * dt)
            np.testing.assert_allclose(numeric_h * HUBBLE_TIME, n(fv) * HUBBLE_TIME / (6 * t), rtol=3e-10)
    f, bare = 0.695, 50.1
    np.testing.assert_allclose([bare * rate_conversion(f), *times(f, bare)], [61.7, 17.5, 14.2], atol=0.12, rtol=0)
    assert abs(1 + f / 2 - 1.348) < 0.00051
    np.testing.assert_allclose(times(0.759, 48.4), [18.6, 14.7], atol=0.08, rtol=0)


def factor(std_data, prefix, mean=None):
    axes = json.loads((std_data / f"{prefix}_axes.json").read_text())["items"]
    rows = json.loads((std_data / f"{mean or prefix + '_means'}.json").read_text())["rows"]
    assert [row["label"] for row in rows] == [axis["id"] for axis in axes]
    z = [float(axis["coordinate"].split("=")[1]) for axis in axes if axis.get("coordinate", "").startswith("z=")]
    y = np.array([float(row["values"]["value"]) for row in rows])
    cov = np.loadtxt(std_data / f"{prefix}_cov.csv", delimiter=",", ndmin=2)
    return z, y, cov


def chi2(residual, cov):
    return residual @ np.linalg.solve(cov, residual)


def fit_offset(predicted, observed, cov):
    one = np.ones(len(observed))
    return (one @ np.linalg.solve(cov, observed - predicted)) / (one @ np.linalg.solve(cov, one))


def profile_shape(sample, f):
    redshifts, observed, cov = sample
    predicted = modulus(redshifts, f, BARE_PIVOT)
    offset = fit_offset(predicted, observed, cov)
    return offset, chi2(predicted + offset - observed, cov)


def read_point(name):
    witness = json.loads((HERE / name).read_text())
    return {key: float(value.split()[0]) for key, value in witness.items()}


def age_scores(cluster_age):
    residual = abs(cluster_age - AGE_MEAN)
    return ((max(residual - AGE_SHIFT, 0) / AGE_SIGMA)**2,
            (residual / AGE_SIGMA)**2,
            ((residual + AGE_SHIFT) / AGE_SIGMA)**2)


def check_joint_feasibility(pantheon, calibrator, lane_shape):
    zs, y, cov = pantheon
    _, cal, cal_cov = calibrator
    offset, minimum = lane_shape
    assert minimum > SN_BUDGET

    # At fixed F, profile M_B within the ladder interval and eliminate delay
    # by requiring the cluster age to fit at both stellar-scale endpoints.
    cal_mean, = cal
    cal_halfwidth = np.sqrt(LADDER_BUDGET * cal_cov[0, 0])
    m_lo, m_hi = max(-19.8, cal_mean - cal_halfwidth), min(-18.8, cal_mean + cal_halfwidth)
    age_halfwidth = AGE_SIGMA * np.sqrt(AGE_BUDGET) - AGE_SHIFT
    age_lo, age_hi = AGE_MEAN - age_halfwidth, AGE_MEAN + age_halfwidth
    wall_scale = times(LANE_F, 1)[1]
    h_lo = max(BARE_BOX[0], wall_scale / (age_hi + DELAY_BOX[1]))
    h_hi = min(BARE_BOX[1], wall_scale / (age_lo + DELAY_BOX[0]))
    h = np.linspace(h_lo, h_hi, 10001)
    scale = 5 * np.log10(h / BARE_PIVOT)
    m_b = np.clip(offset + scale, m_lo, m_hi)
    one = np.ones(len(y))
    precision = one @ np.linalg.solve(cov, one)
    scores = minimum + precision * (m_b - scale - offset)**2
    best = np.argmin(scores)

    # The intercept is monotone in both coordinates, so the endpoints also
    # bound the exact continuous profile between grid points.
    intercept = np.clip(offset, m_lo - scale[-1], m_hi - scale[0])
    constrained_minimum = minimum + precision * (intercept - offset)**2
    np.testing.assert_allclose(scores[best], constrained_minimum, atol=1e-9, rtol=0)
    print(f"Lane ladder + worst-case age: H_bare in [{h_lo:.8f}, {h_hi:.8f}], "
          f"M_B in [{m_lo:.8f}, {m_hi:.8f}], minimum SN chi2={constrained_minimum:.8f} "
          f"at H_bare={h[best]:.8f}, M_B={m_b[best]:.8f}")

    point = read_point("broad_witness.json")
    f, h, mb, delay = (point[k] for k in ("F", "H_bare", "M_B", "delay"))
    assert 0.5 <= f <= 0.799 and BARE_BOX[0] <= h <= BARE_BOX[1]
    assert DELAY_BOX[0] <= delay <= DELAY_BOX[1] and m_lo <= mb <= m_hi
    cluster_age = times(f, h)[1] - delay
    _, central_age, worst_age = age_scores(cluster_age)
    ladder = chi2(mb - cal, cal_cov)
    shape = chi2(modulus(zs, f, h) + mb - y, cov)
    assert ladder < LADDER_BUDGET and shape < SN_BUDGET and worst_age < AGE_BUDGET
    print(f"Broad witness: cluster age={cluster_age:.8f} Gyr, ladder chi2={ladder:.8f}, "
          f"SN chi2={shape:.8f}, central age chi2={central_age:.8f}, "
          f"worst-case age chi2={worst_age:.8f}")


def reconstruct(pantheon, calibrator, pivot_moduli, cross):
    _, cal, cal_cov = calibrator
    _, shape, shape_cov = pantheon
    design = np.ones((1 + len(shape), 2))
    design[0] = (1, 0)
    design[1:, 0] = 0
    y = np.concatenate([cal, shape - pivot_moduli])
    matrix = np.block([[cal_cov, cross], [cross.T, shape_cov]])
    left = np.linalg.solve(matrix, design).T
    m_b, intercept = np.linalg.solve(left @ design, left @ y)
    bare = BARE_PIVOT * 10**((m_b - intercept) / 5)
    return bare, m_b, matrix


def raw_score(z_hd, z_hel, y, precision, design, bin_z, bin_y, bin_cov, mu_ref):
    def profile(residual):
        offset = (precision @ residual).sum() / precision.sum()
        residual = residual - offset
        return residual @ precision @ residual

    left = design.T @ precision
    base = y - mu_ref
    orthogonal = base - design @ np.linalg.solve(left @ design, left @ base)
    orthogonal_chi2 = orthogonal @ precision @ orthogonal
    predicted = modulus(z_hd, LANE_F, BARE_PIVOT) + 5 * np.log10((1 + z_hel) / (1 + z_hd))
    raw_chi2 = profile(y - predicted) - orthogonal_chi2
    binned = modulus(bin_z, LANE_F, BARE_PIVOT)
    binned_chi2 = chi2(binned + fit_offset(binned, bin_y, bin_cov) - bin_y, bin_cov)
    row_error = predicted - mu_ref - design @ (binned - modulus_flat_at_bins(bin_z))
    return raw_chi2, binned_chi2, np.max(np.abs(row_error))


def modulus_flat_at_bins(z):
    # The upstream compression uses the flat reference only as a binning basis.
    return np.array([25 + 5 * np.log10((1 + zi) * C / 70 * quad(
        lambda u: 1 / np.sqrt(0.3 * (1 + u)**3 + 0.7), 0, zi)[0]) for zi in z])


def check_raw_compression(cache, pantheon, dovekie):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(HERE.parents[1] / "scripts"))
    import project_dovekie as des
    import project_pantheon as pp

    for base, name, pin in pp.SOURCES[:2]:
        pp.fetch(cache / "upstream", base, name, pin)
    rows = pp.load_table(cache / "upstream" / "Pantheon+SH0ES.dat")
    flagged = {row["CID"] for row in rows if row["IS_CALIBRATOR"] == "1" or row["USED_IN_SH0ES_HF"] == "1"}
    keep = np.array([row["CID"] not in flagged and float(row["zHD"]) > 0.01 for row in rows])
    z_hd, z_hel, y = (np.array([float(row[key]) for row in rows])[keep] for key in ("zHD", "zHEL", "m_b_corr"))
    assert len(z_hd) == 1298
    covariance, _ = pp.load_cov(cache / "upstream" / "Pantheon+SH0ES_STAT+SYS.cov")
    precision = cho_solve(cho_factor(covariance[np.ix_(keep, keep)]), np.eye(len(z_hd)))
    design = np.column_stack([(z_hd >= lo) & (z_hd < hi) for lo, hi in zip(pp.BIN_EDGES, pp.BIN_EDGES[1:])])
    assert np.all(design.sum(axis=1) == 1)
    score = raw_score(z_hd, z_hel, y, precision, design, *pantheon, pp.mu_model(z_hd, z_hel, 0.3, -1, 0))
    assert score[0] > SN_BUDGET and score[1] > SN_BUDGET
    print(f"Pantheon+ compression at Lane shape: raw effective chi2={score[0]:.8f}, "
          f"binned chi2={score[1]:.8f}, max row residual approximation={score[2]:.8f} mag")

    survey, z_hd, z_hel, y, _, precision = des.load_dovekie(cache / "dovekie")
    design = np.column_stack([
        in_survey & (z_hd >= lo) & (z_hd < hi)
        for in_survey, edges in [(survey != 10, des.LEG_EDGES), (survey == 10, des.DES_EDGES)]
        for lo, hi in zip(edges, edges[1:])
    ])
    assert len(z_hd) == 1820 and np.all(design.sum(axis=1) == 1)
    score = raw_score(z_hd, z_hel, y, precision, design, *dovekie, des.mu_model(z_hd, z_hel, 0.3, -1, 0))
    assert score[0] > DOVEKIE_BUDGET and score[1] > DOVEKIE_BUDGET
    print(f"Dovekie compression at Lane shape: raw effective chi2={score[0]:.8f}, "
          f"binned chi2={score[1]:.8f}, max row residual approximation={score[2]:.8f} mag")


def same_host_score(data):
    rows = json.loads((data / "cchp_r24_paired.table.json").read_text())["rows"]
    cols = ("mu_ceph_r24_printed", "mu_trgb_f115w", "sigma_ceph_h0dn_host", "sigma_trgb_host")
    ceph, trgb, ceph_sd, trgb_sd = np.array([
        [float(row["values"][col]) for col in cols] for row in rows
    ]).T
    # The geometric anchor cancels. Both photometric zero points are shared across hosts.
    covariance = np.diag(ceph_sd**2 + trgb_sd**2) + 2 * 0.025**2
    return chi2(ceph - 0.001 - trgb, covariance)


def receipt_finding(case, block):
    findings = json.loads((HERE / "receipts" / case / "receipt.json").read_text())["body"]["findings"]
    finding, = (f for key, f in findings.items() if key.endswith("::" + block))
    return finding


def check_receipt(case, block, chi2_ref):
    finding = receipt_finding(case, block)
    measures = finding["measures"]
    if "chi2" in measures:
        interval = measures["chi2"]
        assert float(Fraction(interval["lo"])) - 1e-7 <= chi2_ref
        assert chi2_ref <= float(Fraction(interval["hi"])) + 1e-7
    else:
        assert "chi2.hi" in measures, finding["disposition"]
        assert chi2_ref <= float(Fraction(measures["chi2.hi"])) + 1e-7


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("std", type=Path, help="Plumb checkout's std directory")
    parser.add_argument("--check-receipts", action="store_true", help="Check numeric scores against the stored receipts")
    parser.add_argument("--raw-cache", type=Path, help="Replay source rows using upstream/ and dovekie/ under this cache")
    parser.add_argument("--propose", action="store_true", help="Print the reconstructed witness JSON")
    args = parser.parse_args()
    data = args.std / "data"
    pantheon = factor(data, "pantheon_disjoint")
    cal = factor(data, "pantheon_calibrator", "pantheon_calibrator_mean")
    dovekie = factor(data, "dovekie_split")
    zs, y, shape_cov = pantheon
    cross = np.loadtxt(data / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
    bare, m_b, joint_cov = reconstruct(pantheon, cal, modulus(zs, LANE_F, BARE_PIVOT), cross)
    if args.propose:
        print(json.dumps({"F": str(LANE_F), "H_bare": f"{bare:.10f} km/s/Mpc",
                          "M_B": f"{m_b:.10f} mag", "delay": "0.3 Gyr"}, indent=2))
        return
    check_geometry(sorted(set(zs + dovekie[0])))
    witness = read_point("witness.json")
    f, h, mb, delay = (witness[k] for k in ("F", "H_bare", "M_B", "delay"))
    assert f == LANE_F
    np.testing.assert_allclose([h, mb], [bare, m_b], atol=6e-11, rtol=0)
    shape_resid = modulus(zs, f, h) + mb - y
    cal_resid = mb - cal[1]
    age = times(f, h)[1] - delay
    min_age_chi2, central_age_chi2, max_age_chi2 = age_scores(age)
    print(f"Pantheon+ witness: H0={h * rate_conversion(f):.8f}, cluster age={age:.8f} Gyr")
    cal_chi2 = chi2(cal_resid, cal[2])
    shape_chi2 = chi2(shape_resid, shape_cov)
    print(f"calibrator chi2={cal_chi2:.8f}, SN chi2={shape_chi2:.8f}, "
          f"correlated SN+calibrator chi2={chi2(np.r_[cal_resid, shape_resid], joint_cov):.8f}")
    print(f"age chi2: central={central_age_chi2:.8f}, "
          f"with stellar-scale bound=[{min_age_chi2:.8f}, {max_age_chi2:.8f}]")
    lane_shape = profile_shape(pantheon, LANE_F)
    lane_des_offset, lane_des_chi2 = profile_shape(dovekie, LANE_F)
    des_point = read_point("dovekie_witness.json")
    assert des_point["F"] == LANE_F and -1 <= lane_des_offset <= 1
    assert lane_des_chi2 > DOVEKIE_BUDGET
    np.testing.assert_allclose(des_point["des_offset"], lane_des_offset, atol=5e-13, rtol=0)
    for label, f in [("Lane", LANE_F), ("Seifert", 0.737), ("Duley", 0.695)]:
        for survey, sample in [("Pantheon+", pantheon), ("Dovekie", dovekie)]:
            offset, score = profile_shape(sample, f)
            print(f"{label} {survey} shape: pivot offset={offset:.12f}, chi2={score:.8f}")
    check_joint_feasibility(pantheon, cal, lane_shape)

    host_chi2 = same_host_score(data)
    print(f"same-host zero-contrast chi2={host_chi2:.8f}")
    if args.check_receipts:
        check_receipt("primary_witness", "ladder", cal_chi2)
        check_receipt("primary_witness", "sn_shape", shape_chi2)
        for case in ("primary_box", "primary_witness"):
            measures = receipt_finding(case, "age")["measures"]
            f, h, delay = [float(Fraction(measures[f"witness.{key}"]))
                           for key in ("F", "H_bare", "delay")]
            _, central, _ = age_scores(times(f, h)[1] - delay)
            check_receipt(case, "age", central)
        box = receipt_finding("primary_box", "sn_shape")["measures"]
        box_f, box_h, box_mb = [float(Fraction(box[f"witness.{key}"])) for key in ("F", "H_bare", "M_B")]
        box_chi2 = chi2(modulus(zs, box_f, box_h) + box_mb - y, shape_cov)
        check_receipt("primary_box", "sn_shape", box_chi2)
        des = receipt_finding("dovekie", "dovekie_sn")["measures"]
        des_f, offset = [float(Fraction(des[f"witness.{key}"])) for key in ("F", "des_offset")]
        des_z, des_y, des_cov = dovekie
        des_chi2 = chi2(modulus(des_z, des_f, BARE_PIVOT) + offset - des_y, des_cov)
        check_receipt("dovekie", "dovekie_sn", des_chi2)
        check_receipt("dovekie_at_claim", "dovekie_sn", lane_des_chi2)
        check_receipt("same_host", "paired_hosts", host_chi2)
        check_receipt("same_host_at_claim", "paired_hosts", host_chi2)
    if args.raw_cache is not None:
        check_raw_compression(args.raw_cache, pantheon, dovekie)


if __name__ == "__main__":
    main()
