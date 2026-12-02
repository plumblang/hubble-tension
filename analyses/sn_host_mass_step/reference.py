"""Replay Roy Choudhury (2607.24443v2), Eqs. 2–3 and Table 1, magnitude-only row."""

import argparse
import configparser
import hashlib
import json
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_upstream import fetch
from project_h0dn import ensure_h0dn
from project_pantheon import BIN_EDGES, SOURCES, compress_subset, load_cov, load_table, mu_model


def column(rows, key):
    return np.array([float(r[key]) for r in rows])


def corrected_rows(cache):
    for base, filename, digest in SOURCES:
        fetch(cache, base, filename, digest)
    rows = load_table(cache / SOURCES[0][1])
    released = load_table(cache / SOURCES[2][1])
    # The official table normalizes three historical CID spellings.
    aliases = {"1994DRichmond": "1994D", "2005df_ANU": "2005df", "2008fv_comb": "2008fv"}
    assert len(rows) == len(released) == 1701
    assert len({(r["CID"], r["IDSURVEY"]) for r in rows}) == len(rows)
    for r, s in zip(rows, released, strict=True):
        assert aliases.get(r["CID"], r["CID"]) == s["CID"] and r["IDSURVEY"] == s["IDSURVEY"]
        for key in ("zCMB", "zHD", "zHEL", "c", "HOST_LOGMASS", "CEPH_DIST", "IS_CALIBRATOR", "USED_IN_SH0ES_HF"):
            assert float(r[key]) == float(s[key])

    z, mass, color, bias = [column(rows, key) for key in ("zCMB", "HOST_LOGMASS", "c", "biasCor_m_b")]
    nearby = (0.01 <= z) & (z < 0.15)
    affected = nearby & (9.4 <= mass) & (mass < 10)
    low, high = nearby & (mass < 10), nearby & (mass >= 10)
    curve = [np.polyfit(color[m], bias[m], 3) for m in (low, high)]
    delta = np.zeros(len(rows))
    delta[affected] = np.polyval(curve[0] - curve[1], color[affected])
    mb = column(rows, "m_b_corr")
    np.testing.assert_allclose(mb + delta, column(released, "m_b_corr"), rtol=0, atol=1e-12)
    assert nearby.sum() == 713 and affected.sum() == 114
    return rows, delta


def check_locked_projection(data, bin_z, nominal, corrected, joint):
    axes = json.loads((data / "pantheon_disjoint_axes.json").read_text())["items"]
    projected = json.loads((data / "pantheon_disjoint_means.json").read_text())["rows"]
    assert [r["label"] for r in projected] == [a["id"] for a in axes]
    assert all(a["role"] == "sn.pantheon_disjoint_mb" and a["unit"] == "mag" for a in axes)
    assert [a["coordinate"] for a in axes] == [f"z={z:.8f}" for z in bin_z]
    calibration = json.loads((data / "pantheon_calibrator_axes.json").read_text())["items"]
    assert [(a["id"], a["role"], a["unit"]) for a in calibration] == [
        ("calibrator_mb", "sn.m_b_pantheon_plus", "mag")]
    cal_mean = json.loads((data / "pantheon_calibrator_mean.json").read_text())["rows"][0]
    assert cal_mean["label"] == calibration[0]["id"]
    for key, vector in [("value", nominal), ("hoyt_value", corrected)]:
        locked = [float(cal_mean["values"]["value"])] + [float(r["values"][key]) for r in projected]
        np.testing.assert_allclose(vector, locked, atol=5.1e-11, rtol=0)
    shape = np.loadtxt(data / "pantheon_disjoint_cov.csv", delimiter=",")
    cross = np.loadtxt(data / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
    variance = np.loadtxt(data / "pantheon_calibrator_cov.csv", delimiter=",", ndmin=2)
    np.testing.assert_allclose(joint, np.block([[variance, cross], [cross.T, shape]]),
                               atol=5e-14, rtol=0)


def check_control_receipt(path, scores):
    findings = json.loads(path.read_text())["body"]["findings"]
    for name, score, outcome in zip(
        ("hoyt_calibration_at_point", "hoyt_shape_at_point", "hoyt_joint_at_point"),
        scores, ("compared", "conflict", "conflict"), strict=True
    ):
        finding = findings[name]
        assert finding["disposition"]["outcome"]["outcome"] == outcome
        endpoints = [float(Fraction(finding["measures"][key])) for key in ("chi2.lo", "chi2.hi")]
        # Compare 24-node quadrature on source means with the locked decimal
        # means and eight-node rule. Omitting the cross-block moves chi2 by 0.013.
        np.testing.assert_allclose(endpoints, score, rtol=0, atol=1e-6)
    assert "stat.pantheon_hoyt_mean_only" in findings["hoyt_joint_at_point"]["assumptions"]["assumptions"]


def disjoint_shape(rows, delta, cache, std_data, control_receipt):
    z = column(rows, "zHD")
    flagged = {r["CID"] for r in rows if r["IS_CALIBRATOR"] == "1" or r["USED_IN_SH0ES_HF"] == "1"}
    retained = np.array([r["CID"] not in flagged for r in rows]) & (z > 0.01)
    covariance, _ = load_cov(cache / SOURCES[1][1])
    b = column(rows, "m_b_corr")
    result = compress_subset(z[retained], column(rows, "zHEL")[retained], b[retained],
                             (b + delta)[retained], covariance[np.ix_(retained, retained)])
    assert retained.sum() == 1298
    print(f"Retained Pantheon+ rows changed: {np.count_nonzero(delta[retained])}/{retained.sum()}")
    bin_z, original_bins, corrected_bins, bin_cov = result[:4]
    print("20-bin GLS corrected minus original (mag):", corrected_bins - original_bins)

    # The primary calibrator and shape means are two marginal GLS reductions
    # of one release. Project its cross-block with the very same weights.
    cal = column(rows, "IS_CALIBRATOR").astype(bool)
    assert cal.sum() == 77 and not np.any(delta[cal]) and not np.any(cal & retained)
    proj = np.zeros((1 + len(bin_z), len(rows)))
    cal_cov = covariance[np.ix_(cal, cal)]
    w = cho_solve(cho_factor(cal_cov), np.ones(cal.sum()))
    proj[0, cal] = w / w.sum()
    bin_idx = np.searchsorted(BIN_EDGES, z[retained], side="right") - 1
    design = np.eye(len(bin_z))[bin_idx]
    precision_design = cho_solve(cho_factor(covariance[np.ix_(retained, retained)]), design)
    proj[1:, retained] = bin_cov @ precision_design.T
    joint = proj @ covariance @ proj.T
    np.testing.assert_allclose(joint[1:, 1:], bin_cov, atol=2e-15, rtol=0)
    np.linalg.cholesky(joint)
    mb_cal = proj[0, cal] @ (b[cal] - column(rows, "CEPH_DIST")[cal])
    nominal = np.r_[mb_cal, original_bins]
    corrected = np.r_[mb_cal, corrected_bins]
    np.testing.assert_allclose(proj @ delta, corrected - nominal, atol=2e-14, rtol=0)
    assert np.count_nonzero(joint[0, 1:]) == len(bin_z)
    print(f"Pantheon+ calibration: {mb_cal:.10f} +/- {np.sqrt(joint[0, 0]):.10f} mag")
    print("Calibrator–shape cross-covariances (mag²):", joint[0, 1:])
    # Fixed sensitivity point: rounded source H0, replayed H0DN M_B, Omega_m=0.3
    # (the flat LCDM reference used by the Pantheon+ compression).
    mb_point = -19.250644038628
    # The locked axis manifest presents the effective redshifts to 8 decimals.
    z_axis = np.array([float(f"{z:.8f}") for z in bin_z])
    prediction = np.r_[mb_point, mb_point + mu_model(z_axis, z_axis, 0.3, -1, 0, h0=73.264)]
    for label, observed in [("Original", nominal), ("Hoyt", corrected)]:
        residual = observed - prediction
        cal_chi = residual[0]**2 / joint[0, 0]
        shape_chi = residual[1:] @ np.linalg.solve(bin_cov, residual[1:])
        full_chi = residual @ np.linalg.solve(joint, residual)
        print(f"{label} calibrator, shape and joint chi2: {cal_chi:.8f}, {shape_chi:.8f}, {full_chi:.8f}")
        if label == "Hoyt" and control_receipt is not None:
            check_control_receipt(control_receipt, (cal_chi, shape_chi, full_chi))
    if std_data is not None:
        check_locked_projection(std_data, bin_z, nominal, corrected, joint)
    return covariance


def network_fit(release, work, name, **settings):
    sys.path.insert(0, str(release / "h0_constrainer"))
    from h0_constrainer import main

    config = configparser.ConfigParser()
    config.read(release / "h0_constrainer/configs/config.ini")
    output = work / f"{name}.json"
    config["DEFAULT"].update(datadir=str(work), savefile=str(output),
                             warn="False", verbose="False", **settings)
    ini = work / f"{name}.ini"
    with ini.open("w") as handle:
        config.write(handle)
    main.main(str(ini))
    return json.loads(output.read_text())


def check_complete_rung(release, work, flow_rows, delta_flow, covariance):
    # Roy Choudhury §2.2: the public zHD already has the velocity correction.
    # Supply the SN intercept from the corrected magnitudes to vary just the
    # SN velocity treatment without changing the H0DN maser weights.
    from scipy.constants import c
    from h0_constrainer.intercept import compute_alpha

    def velocity(key):
        ratio = (1 + column(flow_rows, key)) ** 2
        return c / 1000 * (ratio - 1) / (ratio + 1)

    alpha, error, _, _ = compute_alpha(column(flow_rows, "m_b_corr") + delta_flow,
                                       vcmb=velocity("zHD"), vhel=velocity("zHEL"),
                                       vpec=np.zeros(len(flow_rows)), covar=covariance, vdisp=0)
    inputs = dict(sn1a_hf="", alpha_sn1a=str(alpha), alpha_sn1a_error=str(error))
    preserved = network_fit(release, work, "sn_only_dispersion", **inputs)
    global_zero = network_fit(release, work, "global_zero_dispersion", vpec_error="0", **inputs)
    for label, fit in [("SN-only zero dispersion", preserved), ("Global zero dispersion", global_zero)]:
        print(f"Complete rung ({label}): H0 = {fit['h0_value']:.6f} +/- {fit['h0_error']:.6f}")
    np.testing.assert_allclose([preserved["h0_value"], global_zero["h0_value"]],
                               [73.2114, 73.1391], rtol=0, atol=0.00005)


def replay(cache, network_cache, complete_rung, std_data, control_receipt):
    cache.mkdir(parents=True, exist_ok=True)
    rows, delta = corrected_rows(cache)
    covariance = disjoint_shape(rows, delta, cache, std_data, control_receipt)
    release = ensure_h0dn(network_cache.resolve())
    data = release / "data"
    for filename, digest in {
        "sn1a_hf_pp.dat": "6b3dd6591cfaade2a6bf4bdb632fafc504f1449b9c07db4176a14e8e2366258f",
        "sn1a_calib.dat": "653317c0763677bbc96cb15eed355e13c65e94078da93d317ddab86e9a399768",
    }.items():
        assert hashlib.sha256((data / filename).read_bytes()).hexdigest() == digest
    flow = column(rows, "USED_IN_SH0ES_HF").astype(bool)
    cal = column(rows, "IS_CALIBRATOR").astype(bool)
    mass = column(rows, "HOST_LOGMASS")
    high = mass > 10
    known = mass != -9
    assert [(r["CID"], r["IDSURVEY"]) for r, missing in zip(rows, cal & ~known) if missing] == [("2021pit", "56")]
    for selected, expected in [(cal, (76, 50, 42, 28)), (flow, (277, 135, 238, 113))]:
        measured = [r for r, keep in zip(rows, selected & known) if keep]
        massive = [r for r, keep in zip(rows, selected & high) if keep]
        assert (len(measured), len(massive), len({r["CID"] for r in measured}),
                len({r["CID"] for r in massive})) == expected
    changed = {r["CID"] for r, d in zip(rows, delta, strict=True) if d != 0}
    delta_flow = delta[flow]
    hf_file = data / "sn1a_hf_pp.dat"
    lines = hf_file.read_text().splitlines()
    patched = [lines[0]]
    flow_rows = [r for r, select in zip(rows, flow, strict=True) if select]
    for line, r, d in zip(lines[1:], flow_rows, delta_flow, strict=True):
        fields = line.split()
        assert fields[0] == r["CID"]
        assert float(fields[3]) == float(r["zHEL"]) and float(fields[4]) == float(r["zCMB"])
        assert abs(float(fields[1]) - float(r["m_b_corr"])) < 0.000501
        fields[1] = str(float(fields[1]) + d)
        patched.append(" ".join(fields))
    assert len(delta_flow) == 277 and np.count_nonzero(delta_flow) == 52
    assert len({r["CID"] for r, d in zip(flow_rows, delta_flow, strict=True) if d != 0}) == 46
    assert not np.any(delta[cal])
    # Compare the same 277 rows before the H0DN-specific velocity terms. The
    # Pantheon+ reader symmetrizes the input's roundoff-level asymmetry.
    raw_hf_cov = np.loadtxt(data / "sn1a_covar_pp.dat")
    assert raw_hf_cov[0] == len(flow_rows)
    raw_hf_cov = raw_hf_cov[1:].reshape(len(flow_rows), len(flow_rows))
    np.testing.assert_allclose((raw_hf_cov + raw_hf_cov.T) / 2,
                               covariance[np.ix_(flow, flow)], atol=1e-14, rtol=0)

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        # H0DN lowercases the configured basename; keep the working path out of it.
        for infile in data.iterdir():
            (work / infile.name).symlink_to(infile)
        corrected = work / "corrected.dat"
        corrected.write_text("\n".join(patched) + "\n")
        baseline = network_fit(release, work, "baseline", sn1a_hf=hf_file.name)
        alternate = network_fit(release, work, "corrected", sn1a_hf=corrected.name)
        if complete_rung:
            check_complete_rung(release, work, flow_rows, delta_flow, raw_hf_cov)

    for fit in (baseline, alternate):
        assert len(fit["sn1a_calib_details"]["sn_names"]) == 55
        assert changed.isdisjoint(fit["sn1a_calib_details"]["sn_names"])
    np.testing.assert_array_equal(baseline["covar"], alternate["covar"])
    np.testing.assert_array_equal(baseline["coeffs"], alternate["coeffs"])
    np.testing.assert_array_equal(baseline["invsolmat"], alternate["invsolmat"])
    diff = np.array(alternate["yval"]) - baseline["yval"]
    np.testing.assert_array_equal(np.flatnonzero(diff), [baseline["ieq_h0_m1a"]])
    for label, fit in [("Baseline", baseline), ("Corrected", alternate)]:
        print(f"{label}: H0 = {fit['h0_value']:.9f} +/- {fit['h0_error']:.9f} km/s/Mpc, "
              f"M_B = {fit['mzero_value']:.12f} mag, chi2 = {fit['chi2']:.6f}/{fit['ndof']}")
    np.testing.assert_allclose([baseline["h0_value"], baseline["h0_error"], alternate["h0_value"],
                                alternate["h0_error"]], [73.499, 0.809, 73.264, 0.806], atol=0.0005, rtol=0)
    print(f"Mean over all 114 / H0DN 52 affected rows: {delta[delta != 0].mean():.6f} / "
          f"{delta_flow[delta_flow != 0].mean():.6f} mag")
    print(f"Covariance-weighted flow shift: {-5 * diff[baseline['ieq_h0_m1a']]:.12f} mag")
    print("Corrected minus original joint coordinates (mag):",
          f"{5 * np.log10(alternate['h0_value'] / baseline['h0_value']):.12f},",
          f"{alternate['mzero_value'] - baseline['mzero_value']:.12f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=ROOT / ".cache/upstream")
    parser.add_argument("--network-cache", type=Path, default=ROOT / ".cache/h0dn")
    parser.add_argument("--complete-rung", action="store_true", help="also check the SN-only and global velocity settings")
    parser.add_argument("--std-data", type=Path, help="verify the projected means, labels and joint covariance against a Plumb std/data directory")
    parser.add_argument("--control-receipt", type=Path, help="check the three Hoyt fixed-point outcomes and chi2 enclosures")
    args = parser.parse_args()
    replay(args.cache, args.network_cache, args.complete_rung, args.std_data, args.control_receipt)
