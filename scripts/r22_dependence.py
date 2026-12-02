"""Measure SH0ES/Pantheon+ row overlap and limits on the calibration cross-covariance.

Run with the cache populated by fetch_upstream.py; --dovekie optionally checks
the DES-Dovekie HD table from project_dovekie.py. All covariances are in mag².
"""

import argparse
import hashlib
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.linalg import cho_factor, cho_solve, cholesky, solve_triangular

from fetch_upstream import FILES, fetch
from project_pantheon import BIN_EDGES, load_cov, load_table, write_json


def ladder_weights(y, design, cov):
    lower = cholesky(cov, lower=True)
    x = solve_triangular(lower, design.T, lower=True)
    scales = np.linalg.norm(x, axis=0)
    q, r = np.linalg.qr(x / scales)
    e_mb = np.eye(1, len(r), 42).ravel()
    a = solve_triangular(r.T, e_mb / scales, lower=True)
    weights = solve_triangular(lower.T, q @ a, lower=False)
    np.testing.assert_allclose(design @ weights, e_mb, rtol=0, atol=1e-12)
    np.testing.assert_allclose(weights @ cov @ weights, a @ a, rtol=1e-12)
    return weights, weights @ y, a @ a


def export_calibration(dest, mb, covariance):
    """Serialize the first row of the joint covariance, in retained-bin order."""
    dest.mkdir(parents=True, exist_ok=True)
    item = dict(id="calibrator_mb", role="sn.m_b_pantheon_plus", unit="mag", coordinate="")
    axis = write_json(dest, "pantheon_calibrator_axes.json", dict(
        schema_version="plumb.axis_manifest/v1", id="pantheon_calibrator_axes", items=[item]))
    write_json(dest, "pantheon_calibrator_mean.json", dict(
        schema_version="plumb.table/v1", id="pantheon_calibrator_mean",
        axis_manifest_sha256=axis, columns=["value"],
        rows=[dict(label=item["id"], values={"value": f"{mb:.10f}"})]))
    for name, row in (("cov", covariance[0, :1]), ("shape_cross", covariance[0, 1:])):
        data = (",".join(f"{v:.10e}" for v in row) + "\n").encode("ascii")
        (dest / f"pantheon_calibrator_{name}.csv").write_bytes(data)


def report(cache, dovekie, output, retained_cov):
    for host, path, digest in FILES:
        if path.endswith((".fits", "SH0ES.dat", "STAT+SYS.cov")):
            fetch(cache, host, path, digest)
    y, x, c = [fits.getdata(cache / f"all{k}_shoes_ceph_topantheonwt6.0_112221.fits")
               .astype(float) for k in "ylc"]
    rows = load_table(cache / "Pantheon+SH0ES.dat")
    pp, asym = load_cov(cache / "Pantheon+SH0ES_STAT+SYS.cov")
    cid = np.array([r["CID"] for r in rows])
    z = np.array([float(r["zHD"]) for r in rows])
    cal = np.array([int(r["IS_CALIBRATOR"]) == 1 for r in rows])
    flow = np.array([int(r["USED_IN_SH0ES_HF"]) == 1 for r in rows])
    flagged = set(cid[cal | flow])
    retained = np.array([i not in flagged for i in cid]) & (z > 0.01)
    print("Pantheon+ calibrator/flow/retained rows, distinct literal CIDs:",
          [(int(mask.sum()), len(set(cid[mask]))) for mask in (cal, flow, retained)])
    print("Retained CIDs also flagged calibrator/flow:",
          [len(set(cid[retained]) & set(cid[mask])) for mask in (cal, flow)])
    if dovekie:
        if hashlib.sha256(dovekie.read_bytes()).hexdigest() != (
                "2f57019d783eaa976df80a41b0054171a2d994ee9808d715ce850c2df5720aaf"):
            raise ValueError("DES-Dovekie HD table differs from release pin")
        des = {s.split()[1] for s in dovekie.read_text().splitlines() if s.startswith("SN:")}
        print("Dovekie CIDs also in Pantheon+ calibrator/flow/retained:",
              [len(des & set(cid[mask])) for mask in (cal, flow, retained)])

    # Common magnitude offset with the distance-redshift shape held fixed.
    block = pp[np.ix_(retained, retained)]
    metric = cho_factor(block)
    ones = np.ones(len(block))
    v = cho_solve(metric, ones)
    v /= ones @ v
    var_p = v @ block @ v
    bins = np.searchsorted(BIN_EDGES, z[retained], side="right") - 1
    if np.any((bins < 0) | (bins >= len(BIN_EDGES) - 1)):
        raise ValueError("Retained redshifts outside the primary bin edges")
    design = np.eye(len(BIN_EDGES) - 1)[bins]
    bin_cov = cho_solve(cho_factor(design.T @ cho_solve(metric, design)), np.eye(design.shape[1]))
    np.testing.assert_allclose(var_p, 1 / np.linalg.solve(bin_cov, np.ones(len(bin_cov))).sum())
    print("Retained common-offset sigma (mag), maximum input asymmetry (mag²):", np.sqrt(var_p), asym)
    print("Calibrator/flow cross-cov with retained, same Pantheon+ release (mag²):")
    for mask in (cal, flow):
        cross = pp[np.ix_(mask, retained)]
        print("nonzero cells, max |cell|, cov(unweighted flagged mean, retained GLS offset):",
              np.count_nonzero(cross), np.max(np.abs(cross)), np.mean(cross @ v))

    # In the Pantheon+ cosmology likelihood each calibrator residual is
    # m_b_corr - CEPH_DIST - M_B. This release supplies BOTH marginal blocks
    # and their cross-block. The November R22 FITS are a different reduction.
    cal_cov = pp[np.ix_(cal, cal)]
    w = cho_solve(cho_factor(cal_cov), np.ones(cal.sum()))
    w /= w.sum()
    cal_mag = np.array([float(r["m_b_corr"]) - float(r["CEPH_DIST"])
                        for r, selected in zip(rows, cal, strict=True) if selected])
    raw_cross = w @ pp[np.ix_(cal, retained)]
    bin_cross = raw_cross @ cho_solve(metric, design) @ bin_cov
    joint = np.block([[np.array([[w @ cal_cov @ w]]), bin_cross[None, :]],
                      [bin_cross[:, None], bin_cov]])
    cholesky(joint)
    # An independent multiplication lifts each output back to its original
    # Pantheon+ release rows (including all the zero-weight excisions).
    projector = np.zeros((len(bin_cov) + 1, len(pp)))
    projector[0, cal] = w
    projector[1:, retained] = bin_cov @ cho_solve(metric, design).T
    np.testing.assert_allclose(projector @ pp @ projector.T, joint, atol=1e-16, rtol=1e-11)
    if output:
        locked = np.loadtxt(retained_cov, delimiter=",")
        np.testing.assert_allclose(locked, bin_cov, atol=1e-15, rtol=1e-12)
        export_calibration(output, w @ cal_mag, joint)
        # Check the positive definiteness of the serialized block, including
        # the same rounded diagonal shape block used by the Plumb module.
        var_file = np.loadtxt(output / "pantheon_calibrator_cov.csv", ndmin=2)
        cross_file = np.loadtxt(output / "pantheon_calibrator_shape_cross.csv", delimiter=",", ndmin=2)
        cholesky(np.block([[var_file, cross_file], [cross_file.T, locked]]))
    print("Pantheon+-native calibrator M_B, sigma, cross with retained common offset:",
          w @ cal_mag, np.sqrt(w @ cal_cov @ w), raw_cross @ v)
    print("Pantheon+-native calibrator M_B cross with the 20 retained bins:", bin_cross.tolist())

    print("R22 calibrator-to-flow covariance: nonzero cells / max absolute entry:",
          np.count_nonzero(c[3130:3207, 3215:]), np.max(np.abs(c[3130:3207, 3215:])))
    for name, n, p in (("full", 3492, 47), ("calibration", 3215, 46)):
        cov = c[:n, :n]
        w, mb, var_mb = ladder_weights(y[:n], x[:p, :n], cov)
        sn = np.r_[3130:3207, 3215:n]
        other = np.setdiff1d(np.arange(n), sn)
        np.testing.assert_array_equal(cov[np.ix_(sn, other)], 0)
        var_sn = w[sn] @ cov[np.ix_(sn, sn)] @ w[sn]
        print(name, "M_B, variance, sum |flow weights|:", mb, var_mb, np.abs(w[3215:]).sum())
        print("all-source PSD upper bound |cross with retained offset|:", np.sqrt(var_mb * var_p))
        print("if non-SN rows have zero cross-covariance: bound, max |correlation|:",
              np.sqrt(var_sn * var_p), np.sqrt(var_sn / var_mb))
        print("same conditional bound for each of the 20 bin magnitudes:",
              np.sqrt(var_sn * np.diag(bin_cov)).tolist())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--dovekie", type=Path)
    parser.add_argument("--output", type=Path, help="export the Pantheon+-native calibration and cross-block")
    parser.add_argument("--retained-cov", type=Path, help="existing primary pantheon_disjoint_cov.csv")
    args = parser.parse_args()
    if args.output and not args.retained_cov:
        parser.error("--output requires --retained-cov")
    report(args.cache, args.dovekie, args.output, args.retained_cov)
