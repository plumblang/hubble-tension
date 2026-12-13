"""Probe a single R22 anchor-variance origin for the Pantheon+ crosswalk gap."""

import argparse
from decimal import Decimal
import json
import os
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import least_squares, linprog

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import crosswalk  # noqa: E402


GAIA_ROW = 3208
HST_ROW = 3207
NEW_SIGMA = 0.023


def prior_update(fit, design, y, row, sigma):
    """Sherman-Morrison update for one observation's variance."""
    e = np.zeros(len(y))
    e[row] = 1
    p = fit.response(e)
    whitened = solve_triangular(fit.lower, e, lower=True, check_finite=False)
    old_variance = float(fit.lower[row] @ fit.lower[row])
    residual_precision = float(whitened @ whitened - (fit.upper @ p) @ (fit.upper @ p))
    variance_change = sigma**2 - old_variance
    denominator = 1 + variance_change * residual_precision
    if denominator <= 0:
        raise ValueError("nonpositive covariance update denominator")
    coefficient = variance_change / denominator
    residual = y - design @ fit.coefficients
    whitened_residual = solve_triangular(
        fit.lower, residual, lower=True, check_finite=False
    )
    weighted_residual = float(whitened @ whitened_residual)
    mean_change = -coefficient * p * weighted_residual
    revised_mean_response = p / denominator
    return (
        old_variance,
        residual_precision,
        coefficient,
        p,
        mean_change,
        revised_mean_response,
    )


def smallest_print_cell_excess(target, half_step, directions):
    """Minimum extra error needed to hit all rounded host distances."""
    n = len(target)
    scale = np.max(abs(directions), axis=0)
    if np.any(scale == 0):
        raise ValueError("zero mean-response direction")
    directions = directions / scale
    lhs = np.block(
        [
            [directions, -np.ones((n, 1))],
            [-directions, -np.ones((n, 1))],
        ]
    )
    rhs = np.r_[target + half_step, -target + half_step]
    objective = np.r_[np.zeros(directions.shape[1]), 1.0]
    result = linprog(
        objective,
        A_ub=lhs,
        b_ub=rhs,
        bounds=[(None, None)] * directions.shape[1] + [(0, None)],
        method="highs",
    )
    if not result.success:
        raise ValueError(result.message)
    return float(result.x[-1])


def replay(r22_directory, pp_directory):
    hosts, fit, design, y = crosswalk.r22_inputs(r22_directory)
    _, indices, attached, _, values, order = crosswalk.release_table(pp_directory)
    if set(hosts) != set(values):
        raise ValueError("different R22 and Pantheon+ host sets")
    stat_file = pp_directory / "Pantheon+SH0ES_STATONLY.cov"
    positional = crosswalk.release_covariance(stat_file, indices)
    candidate = crosswalk.release_covariance(stat_file, order[indices])
    curve_hosts = np.array([host for _, _, host, _ in attached])
    groups = {host: np.flatnonzero(curve_hosts == host) for host in hosts}
    a, b, observed, positional_difference = [], [], [], []
    for i, first in enumerate(hosts):
        for j in range(i + 1, len(hosts)):
            second = hosts[j]
            block = np.ix_(groups[first], groups[second])
            reference = fit.covariance[i, j]
            a.append(i)
            b.append(j)
            observed.append(float(np.mean(candidate[block])) - reference)
            positional_difference.append(float(np.mean(positional[block])) - reference)
    a, b = np.array(a), np.array(b)
    observed = np.array(observed)
    positional_difference = np.array(positional_difference)

    row = GAIA_ROW - 77
    if not (design[row, 38] == 1 and np.count_nonzero(design[row]) == 1):
        raise ValueError("unexpected Gaia constraint row")
    old_variance, residual_precision, coefficient, p, mean_change, mean_response = (
        prior_update(fit, design, y, row, NEW_SIGMA)
    )
    product = p[a] * p[b]
    covariance_prediction = coefficient * product
    covariance_error = observed - covariance_prediction
    positional_error = positional_difference - covariance_prediction
    paper_control = prior_update(fit, design, y, row, 0.024)[2] * product
    paper_control_error = observed - paper_control
    best_coefficient = float(np.dot(observed, product) / np.dot(product, product))
    best_variance_change = best_coefficient / (
        1 - best_coefficient * residual_precision
    )
    best_sigma = float(np.sqrt(old_variance + best_variance_change))
    hst_row = HST_ROW - 77
    hst_variance = float(fit.lower[hst_row] @ fit.lower[hst_row])
    added_precision = 1 / best_sigma**2 - 1 / old_variance
    equivalent_hst_sigma = float(np.sqrt(1 / (1 / hst_variance + added_precision)))
    hst_mean_change = prior_update(fit, design, y, hst_row, equivalent_hst_sigma)[4]

    factors = least_squares(
        lambda u: u[a] * u[b] + observed,
        np.full(len(hosts), np.sqrt(-observed.mean())),
        ftol=1e-14,
        xtol=1e-14,
        gtol=1e-14,
    ).x
    rank_one_error = observed + factors[a] * factors[b]

    distance_change = np.array(
        [
            float(Decimal(next(iter(values[host])))) - fit.coefficients[i]
            for i, host in enumerate(hosts)
        ]
    )
    half_step = np.array(
        [
            float(
                Decimal(10) ** Decimal(next(iter(values[host]))).as_tuple().exponent / 2
            )
            for host in hosts
        ]
    )
    updated_target = distance_change - mean_change[:37]
    directions = np.column_stack([np.ones(len(hosts)), mean_response[:37]])
    least_squares_mean = np.linalg.lstsq(directions, updated_target, rcond=None)[0]
    mean_error = updated_target - directions @ least_squares_mean
    anchor_rows = (3208, 3209, 3211, 3212, 3213, 3214)
    basis = np.zeros((len(y), len(anchor_rows)))
    for j, original in enumerate(anchor_rows):
        basis[original - 77, j] = 1
    broad_directions = np.column_stack([np.ones(len(hosts)), fit.response(basis)[:37]])

    def rms(vector):
        return float(np.sqrt(np.mean(vector**2)))

    return {
        "pair_count": len(observed),
        "old_gaia_sigma_mag": float(np.sqrt(old_variance)),
        "old_hst_sigma_mag": float(np.sqrt(hst_variance)),
        "trial_gaia_sigma_mag": NEW_SIGMA,
        "paper_printed_gaia_sigma_mag": 0.024,
        "best_gaia_sigma_from_candidate_cov_mag": best_sigma,
        "equivalent_hst_sigma_from_candidate_cov_mag": equivalent_hst_sigma,
        "added_absolute_magnitude_prior_precision_inv_mag2": float(added_precision),
        "rank_one_pair_rms_mag2": rms(rank_one_error),
        "rank_one_pair_max_mag2": float(np.max(abs(rank_one_error))),
        "candidate_gaia_pair_rms_mag2": rms(covariance_error),
        "candidate_gaia_pair_max_mag2": float(np.max(abs(covariance_error))),
        "candidate_paper_control_pair_rms_mag2": rms(paper_control_error),
        "candidate_gaia_pairs_within_half_print_step": int(
            np.count_nonzero(abs(covariance_error) <= 5e-9)
        ),
        "positional_gaia_pair_rms_mag2": rms(positional_error),
        "candidate_factor_gaia_response_correlation": float(
            np.corrcoef(factors, p[:37])[0, 1]
        ),
        "released_distance_minus_r22_mean_mag": float(distance_change.mean()),
        "same_mean_gaia_variance_edit_mean_mag": float(mean_change[:37].mean()),
        "same_mean_hst_variance_edit_mean_mag": float(hst_mean_change[:37].mean()),
        "same_mean_gaia_variance_edit_distance_rms_mag": rms(
            distance_change - mean_change[:37]
        ),
        "gaia_mean_and_common_offset_residual_rms_mag": rms(mean_error),
        "gaia_mean_and_common_offset_residual_max_mag": float(np.max(abs(mean_error))),
        "gaia_mean_and_common_offset_min_cell_excess_mag": smallest_print_cell_excess(
            updated_target, half_step, directions
        ),
        "all_ancillary_mean_and_offset_min_cell_excess_mag": smallest_print_cell_excess(
            distance_change, half_step, broad_directions
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--r22", type=Path, default=os.getenv("R22_INPUTS"))
    parser.add_argument("--pantheon", type=Path, default=os.getenv("PP_INPUTS"))
    args = parser.parse_args()
    if args.r22 is None or args.pantheon is None:
        parser.error("set R22_INPUTS and PP_INPUTS or pass both directories")
    print(json.dumps(replay(args.r22, args.pantheon), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
