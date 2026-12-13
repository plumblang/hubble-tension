"""Cross-check the native certificates from the three original FITS files."""

import argparse
from fractions import Fraction
import hashlib
from pathlib import Path
import shutil
from statistics import NormalDist

import numpy as np
from astropy.io import fits
from scipy.linalg import cholesky, qr, solve_triangular

from run import CASES, DEFAULT_SOURCE, PROGRAMS, execute, receipt, use_data, verify_lock


def raw(inputs):
    values = []
    for key, sha in (
        ("y", "10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433"),
        ("l", "9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8"),
        ("c", "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172"),
    ):
        path = inputs / f"all{key}_shoes_ceph_topantheonwt6.0_112221.fits"
        with path.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != sha:
                raise ValueError(f"{path.name} differs from the release")
        values.append(fits.getdata(path).astype(float))
    y, design, cov = values
    return y[:3215], design[:46, :3215].T, cov[:3215, :3215]


def bounds(result, name):
    v = result["measures"][name]
    return Fraction(v["lo"]), Fraction(v["hi"])


def check_fit(result, chi2, mb):
    if result["measures"]["dof"] != "3169":
        raise ValueError("unexpected degrees of freedom")
    for name, value in [("chi2_min", chi2), ("qhat.M_B", mb)]:
        lo, hi = bounds(result, name)
        if not lo <= Fraction(float(value)) <= hi:
            raise ValueError(f"{name} = {value} outside [{float(lo)}, {float(hi)}]")


def bound_mixtures(projections):
    # A norm of an affine vector is convex. Normalizing a positive
    # affine shift reweights the same two endpoints by positive weights.
    ref = -bounds(projections["uniform_shift"], "qhat.M_B")[0]
    if not Fraction("0.15389") < ref < Fraction("0.15390"):
        raise ValueError("constant response changed")
    for name in ("all_second", "all_third"):
        score = bounds(projections[name], "chi2_min")[1]
        effect = -bounds(projections[name], "qhat.M_B")[1]
        if effect <= 0 or score >= Fraction("0.591") ** 2:
            raise ValueError(f"{name} does not prove the fixed-force bound")
        if score >= (Fraction("3.567") * effect) ** 2:
            raise ValueError(f"{name} does not prove the separation per magnitude")
        if score * ref**2 >= (Fraction("0.549") * effect) ** 2:
            raise ValueError(f"{name} does not prove the matched-shift bound")


def verify(inputs, work):
    y, design, cov = raw(inputs)
    np.testing.assert_array_equal(cov, cov.T)
    expected = np.zeros(3215)
    expected[:2150] = 1
    # X times (+1 for each host distance, -1 for M_B) is this vector.
    np.testing.assert_array_equal(design[:, :37].sum(axis=1) - design[:, 42], expected)
    np.testing.assert_array_equal(design[:2150, 38], 1)
    factor = cholesky(cov, lower=True)

    def whiten(v):
        return solve_triangular(factor, v, lower=True)

    basis, r = qr(whiten(design), mode="economic")

    def fit(v):
        w = whiten(v)
        projection = basis.T @ w
        qhat = solve_triangular(r, projection)
        residual = w - basis @ projection
        return float(residual @ residual), float(qhat[42])

    score, mb = fit(y)
    check_fit(receipt(work, "calibrator")["calibration_ladder"], score, mb)
    weights = solve_triangular(r.T, np.eye(46)[42], lower=True)
    variance = weights @ weights
    print(f"R22   chi2 {score:.8f}   M_B {mb:.10f}   variance {variance:.14f}")

    # Independent Table II transcription from Högås et al. Use the fixed
    # release row range here, independently of the indicator in Plumb.
    mass = 10 ** (0.7705 + 0.2754 * design[:2150, 41])
    if not (5 <= min(mass) <= max(mass) <= 13):
        raise ValueError("period proxy outside the tabulated range")
    print(f"Mass proxy {min(mass):.6f} to {max(mass):.6f}, {sum(mass < 7)} below 7")
    grid = np.array(
        [
            [4.21, 4.52, 4.45, 4.34, 4.18, 4.00, 3.81, 3.67, 3.58],
            [3.67, 3.61, 3.79, 3.58, 3.46, 3.48, 3.58, 3.92, 3.95],
        ]
    )
    projections = {name: receipt(work, name)["separation"] for name in CASES}
    bound_mixtures(projections)
    g = 2.5 * np.log10(1.032)
    reference = 4.5 * g
    for mode in ("linear", "nearest"):
        if mode == "linear":
            second, third = [np.interp(mass, np.arange(5, 14), row) for row in grid]
        else:
            second, third = grid[:, np.rint(mass).astype(int) - 5]
        print(
            mode,
            "       shift        norm       delta_chi2    x_match       norm_match",
        )
        split = np.where(design[:2150, 41] < np.log10(3), second, third)
        for name, slope in zip(
            CASES,
            (3.85, third, (second + third) / 2, second, second, split),
            strict=True,
        ):
            alpha = 2.5 * np.log10(1.15) if name == "strong_control" else g
            injection = np.zeros_like(y)
            injection[:2150] = alpha * (0.65 + slope)
            cost, offset = fit(injection)
            shifted, calibrated = fit(y + injection)
            if mode == "linear":
                check_fit(projections[name], cost, offset)
                check_fit(receipt(work, name)["ladder_shift"], shifted, calibrated)
            ratio = -reference / offset
            norm = np.sqrt(cost)
            print(
                f"{name:15} {-offset:.8f}  {norm:.8f}  {shifted - score:+.8f}   "
                f"{10 ** (alpha * ratio / 2.5) - 1:.8f}   {norm * ratio:.8f}"
            )
    normal = NormalDist()
    z = normal.inv_cdf(0.95)
    print(
        f"Power bound at one-sided 5% for matched mean shifts {normal.cdf(0.549 - z):.6f}"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--plumb", default="plumb")
    p.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    p.add_argument("inputs", type=Path)
    p.add_argument("workspace", type=Path)
    options = p.parse_args()
    binary = shutil.which(options.plumb)
    if not binary:
        raise SystemExit("Supply the original Plumb executable with --plumb")
    binary = Path(binary).resolve()
    use_data(options.source)
    verify_lock(binary, options.workspace)
    total = 0
    for case in PROGRAMS:
        execute(
            binary,
            options.workspace,
            "replay",
            "runs/" + case,
            "--target",
            case + ".plumb",
        )
        total += len(receipt(options.workspace, case))
    print(f"{len(PROGRAMS)} locked receipts reproduced, {total} expectations passed.")
    verify(options.inputs, options.workspace)
