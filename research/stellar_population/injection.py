"""One fixed field and period response in the R22 and Pantheon+ calibrators.

Only the pinned development Cepheids and 77 historical calibrator curves enter.
The two covariance matrices are scored separately; no joint likelihood is implied.
"""

import argparse
import csv
from decimal import Decimal as D
from pathlib import Path
import sys

from astropy.io import fits
import numpy as np
from scipy.linalg import cholesky, qr, solve_triangular

from population import (
    ANCHORS,
    CONTROL,
    PANEL,
    R22_HASH,
    T,
    U,
    checked,
    field_boxes,
    population,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pantheon_screening"))
from calibrators import inputs as pantheon_inputs  # noqa: E402


HERE = Path(__file__).resolve().parent
THRESHOLD_HOST = "M31"
TARGET_C_PP = 0.048


class WhitenedFit:
    def __init__(self, x, cov):
        self.lower = cholesky(cov, lower=True, check_finite=False)
        whitened = solve_triangular(self.lower, x, lower=True, check_finite=False)
        self.basis, self.upper = qr(whitened, mode="economic", check_finite=False)

    def whiten(self, value):
        return solve_triangular(self.lower, value, lower=True, check_finite=False)

    def coefficients(self, value):
        return solve_triangular(
            self.upper,
            self.basis.T @ self.whiten(value),
            check_finite=False,
        )

    def residual(self, value):
        whitened = self.whiten(value)
        return whitened - self.basis @ (self.basis.T @ whitened)


def score(y_residual, signal_residual, scale):
    """Change in profiled chi-square after adding scale times signal."""
    cross = float(y_residual @ signal_residual)
    norm = float(signal_residual @ signal_residual)
    return 2 * scale * cross + scale**2 * norm


def optimum(y_residual, signal_residual):
    """Unrestricted fitted amplitude, calculated after seeing outcomes."""
    cross = float(y_residual @ signal_residual)
    norm = float(signal_residual @ signal_residual)
    return -cross / norm, norm


def central_potential(r22, hosts):
    checked(r22 / "Table_I.txt", R22_HASH["Table_I.txt"])
    centres = {}
    for line in (r22 / "Table_I.txt").read_text().splitlines()[21:]:
        name, *values, radius = line.split()
        if radius == "0.4":
            if name in centres:
                raise ValueError(f"duplicate 0.4 Mpc field: {name}")
            centres[name] = D(values[1])
    if set(hosts) | set(ANCHORS) | {"M31", "SMC"} != set(centres):
        raise ValueError("unexpected 0.4 Mpc field catalogue")
    boxes = field_boxes(r22)
    if any(not boxes[h][0] <= m <= boxes[h][1] for h, m in centres.items()):
        raise ValueError("central field outside widened marginal box")
    # Midpoint of the field-only gap below M31's central value: it gives
    # the 28-host mask a nonzero margin on both sides of the threshold.
    next_lower = max(centres[h] for h in hosts if centres[h] < centres[THRESHOLD_HOST])
    threshold = (next_lower + centres[THRESHOLD_HOST]) / 2
    active = {h for h in hosts if centres[h] < threshold}
    if (
        len(active) != 28
        or not set(PANEL) <= active
        or active & set(CONTROL)
        or any(centres[h] < threshold for h in (*ANCHORS, "M31", "SMC"))
    ):
        raise ValueError("central mask changed")
    return centres, threshold, active


def r22_inputs(r22):
    def array(name):
        return fits.getdata(checked(r22 / name, R22_HASH[name])).astype(float)

    design = array("alll_shoes_ceph_topantheonwt6.0_112221.fits")[:46, :3215].T
    covariance = array("allc_shoes_ceph_topantheonwt6.0_112221.fits")[:3215, :3215]
    y = array("ally_shoes_ceph_topantheonwt6.0_112221.fits")[:3215]
    if design.shape != (3215, 46) or not np.array_equal(covariance, covariance.T):
        raise ValueError("unexpected R22 fit system")
    keep = np.flatnonzero(design[:, 42] == 0)
    np.testing.assert_array_equal(keep, np.r_[0:3130, 3207:3215])
    return y, design, covariance, keep


def diagnostics(r22, pp):
    names, mass, second, _ = population(r22)
    hosts = sorted(set(names))
    centres, threshold, active = central_potential(r22, hosts)
    y, design, covariance, keep = r22_inputs(r22)
    m31_rows = np.flatnonzero(design[:, 40] == 1)
    np.testing.assert_array_equal(m31_rows, np.arange(2593, 2648))
    np.testing.assert_array_equal(
        np.flatnonzero(design[:3130, 37] == 1), np.arange(2150, 2593)
    )
    m31_mass = 10 ** (0.7705 + 0.2754 * design[m31_rows, 41])
    if np.flatnonzero(m31_mass < 5).tolist() != [2635 - 2593]:
        raise ValueError("unexpected M31 mass-proxy coverage")
    full = WhitenedFit(design, covariance)
    cepheid = WhitenedFit(
        np.delete(design[keep], 42, axis=1), covariance[np.ix_(keep, keep)]
    )

    response = np.zeros(3215)
    direct = np.isin(names, sorted(active)).astype(float)
    response[:2150] = direct * second
    scalar = np.zeros(3215)
    scalar[:2150] = direct
    if not np.all(response[:2150] >= 0) or np.any(response[2150:]):
        raise ValueError("unexpected stellar response")

    host_unit = cepheid.coefficients(response[keep])[:37]
    np.testing.assert_allclose(
        cepheid.coefficients(scalar[keep])[:37],
        [float(h in active) for h in hosts],
        atol=3e-10,
        rtol=0,
    )
    joint_unit = full.coefficients(response)
    joint_scalar_unit = full.coefficients(scalar)

    pp_y, pp_cov, pp_names, _, _, _, _ = pantheon_inputs(pp)
    if set(pp_names) != set(hosts):
        raise ValueError("R22 and Pantheon+ host catalogues differ")
    pp_fit = WhitenedFit(np.ones((77, 1)), pp_cov)
    # The 77-curve intercept weights include all released correlations.
    inv_one = solve_triangular(pp_fit.lower, np.ones(77), lower=True)
    inv_one = solve_triangular(pp_fit.lower.T, inv_one, check_finite=False)
    curve_weights = inv_one / inv_one.sum()
    host_weights = np.array([curve_weights[pp_names == h].sum() for h in hosts])
    if not (np.all(host_weights > 0) and abs(host_weights.sum() - 1) < 1e-12):
        raise ValueError("invalid Pantheon+ weights")
    host_lookup = dict(zip(hosts, host_unit, strict=True))
    curve_unit = np.array([host_lookup[h] for h in pp_names])
    c_pp_unit = float(curve_weights @ curve_unit)
    if c_pp_unit <= 0:
        raise ValueError("nonpositive Pantheon+ calibration response")
    g = TARGET_C_PP / c_pp_unit
    x = float(np.expm1(g * np.log(10) / 2.5))
    if not 0 < x <= 0.15:
        raise ValueError("force step outside stated stellar grid")
    c_r22 = -g * joint_unit[42]
    shifts = g * host_unit
    c_pp = float(curve_weights @ (g * curve_unit))
    contrast = float(T @ shifts[[hosts.index(h) for h in PANEL]]) / U - float(
        np.mean(shifts[[hosts.index(h) for h in CONTROL]])
    )

    r22_y = full.residual(y)
    r22_signal = full.residual(response)
    r22_scalar = full.residual(scalar)
    scalar_step_r22 = c_r22 / (-joint_scalar_unit[42])
    pp_y_residual = pp_fit.residual(pp_y)
    pp_signal = pp_fit.residual(-curve_unit)
    pp_scalar = pp_fit.residual(-np.isin(pp_names, sorted(active)).astype(float))
    scalar_step_pp = TARGET_C_PP / float(
        curve_weights @ np.isin(pp_names, sorted(active)).astype(float)
    )
    r22_best, r22_info = optimum(r22_y, r22_signal)
    pp_best, pp_info = optimum(pp_y_residual, pp_signal)

    summary = {
        "threshold_dex": str(threshold),
        "active_count": len(active),
        "responding_cepheids": int(direct.sum()),
        "M31_cepheids_screened": len(m31_rows),
        "M31_below_crossing_grid": int((m31_mass < 5).sum()),
        "M31_min_proxy_mass_msun": float(m31_mass.min()),
        "g_mag": g,
        "x": x,
        "C_R22_mag": float(c_r22),
        "C_PP_mag": c_pp,
        "L_11_mag": contrast,
        "R22_chi2_zero": float(r22_y @ r22_y),
        "R22_delta_vs_zero": score(r22_y, r22_signal, g),
        "R22_delta_vs_matched_scalar": score(r22_y, r22_signal, g)
        - score(r22_y, r22_scalar, scalar_step_r22),
        "R22_matched_scalar_step_mag": float(scalar_step_r22),
        "R22_best_g_mag_posthoc": r22_best,
        "R22_information_per_g2": r22_info,
        "PP_chi2_zero": float(pp_y_residual @ pp_y_residual),
        "PP_delta_vs_zero": score(pp_y_residual, pp_signal, g),
        "PP_delta_vs_matched_scalar": score(pp_y_residual, pp_signal, g)
        - score(pp_y_residual, pp_scalar, scalar_step_pp),
        "PP_matched_scalar_step_mag": scalar_step_pp,
        "PP_best_g_mag_posthoc": pp_best,
        "PP_information_per_g2": pp_info,
    }
    host_rows = []
    for j, h in enumerate(hosts):
        own = names == h
        host_rows.append(
            {
                "host": h,
                "potential_0_4_central_dex": str(centres[h]),
                "active": int(h in active),
                "r22_cepheids": int(own.sum()),
                "mean_second_kappa": float(second[own].mean()),
                "fitted_shift_mag": float(shifts[j]),
                "pp_curves": int((pp_names == h).sum()),
                "pp_weight": float(host_weights[j]),
            }
        )
    return summary, host_rows


def write_hosts(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    key: f"{value:.12f}" if isinstance(value, float) else value
                    for key, value in row.items()
                }
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    parser.add_argument("--hosts-out", type=Path)
    args = parser.parse_args()
    summary, hosts = diagnostics(args.r22, args.pp)
    for key, value in summary.items():
        print(f"{key}={value}")
    print("active_hosts=" + ",".join(row["host"] for row in hosts if row["active"]))
    if args.hosts_out:
        write_hosts(args.hosts_out, hosts)


if __name__ == "__main__":
    main()
