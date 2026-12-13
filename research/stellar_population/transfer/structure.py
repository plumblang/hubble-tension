"""Test host-only statistical covariance structure for the distance maps."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np
from scipy.linalg import qr, solve_triangular

import operators as op
from distance_origin import replay as origin


FRACTION = 0.906
ETA = 0.999
N_CURVES = 1701


def full_covariance(pp, tag):
    name = f"Pantheon+SH0ES_{tag}.cov"
    raw = np.fromfile(op.cw.checked(pp / name, op.cw.PP_PINS[name]), sep=" ")
    op.require(
        raw.size == 1 + N_CURVES**2 and raw[0] == N_CURVES and np.isfinite(raw).all(),
        "bad full covariance",
    )
    return op.sym(raw[1:].reshape(N_CURVES, N_CURVES))


def conditional(full, indices):
    other = np.setdiff1d(np.arange(N_CURVES), indices)
    block = full[np.ix_(indices, indices)]
    cross = full[np.ix_(indices, other)]
    return op.sym(block - cross @ op.solve(full[np.ix_(other, other)], cross.T))


def grouped_rows(hosts, attached):
    positions = {host: i for i, host in enumerate(hosts)}
    groups = [[] for _ in hosts]
    for curve, (_, _, host, _) in enumerate(attached):
        groups[positions[host]].append(curve)
    op.require(len(groups) == 37 and sum(map(len, groups)) == 77, "bad host groups")
    return groups


def host_covariance(stat, groups):
    count = len(groups)
    common = np.zeros((count, count))
    maximal = np.empty(count)
    for i, rows in enumerate(groups):
        local = stat[np.ix_(rows, rows)]
        ones = np.ones(len(rows))
        maximal[i] = 1 / (ones @ op.solve(local, ones))
        for j in range(i):
            entries = stat[np.ix_(rows, groups[j])]
            op.require(
                np.array_equal(entries, np.full_like(entries, entries[0, 0])),
                "nonconstant cross-host STATONLY entries",
            )
            common[i, j] = common[j, i] = entries[0, 0]
    return common + np.diag(FRACTION * maximal), maximal


def maps(study, distance_covariance):
    base = study.base_fit
    increment = op.sym(distance_covariance - base @ base.T)
    np.linalg.cholesky(increment)
    radius = np.linalg.norm(study.residual)
    r = study.residual / radius
    weight = study.weight
    direction = ETA * increment @ weight / np.sqrt(weight @ increment @ weight)

    basis, _ = qr(study.x, mode="economic")
    e = study.z - basis @ (basis.T @ study.z)
    e /= np.linalg.norm(e)
    random = np.random.default_rng(20261213).standard_normal((len(study.z), 37))
    for vectors in (basis, e[:, None], r[:, None]):
        random -= vectors @ (vectors.T @ random)
    orthogonal, _ = qr(random, mode="economic")
    shared = np.linalg.cholesky(op.sym(increment - np.outer(direction, direction)))
    shared = shared @ orthogonal.T
    return base - np.outer(direction, r) + shared, base + np.outer(
        direction, r
    ) + shared


def calibration(study, block, stat_conditional, table, indices):
    curve_weight = op.solve(block, np.ones(77))
    variance = 1 / curve_weight.sum()
    curve_weight *= variance
    weight = study.lift.T @ curve_weight
    value = np.array(
        [float(table[i]["m_b_corr"]) - float(table[i]["CEPH_DIST"]) for i in indices]
    )
    mean = float(curve_weight @ value)
    center = float(weight @ study.base_fit @ study.s)
    limit = float(mean - op.MB - 3 * np.sqrt(variance))
    budget = op.allowance(
        stat_conditional, study.lift, study.base_fit @ study.base_fit.T
    )
    radius = float(np.linalg.norm(study.residual) * np.sqrt(weight @ budget @ weight))
    endpoints = [center - radius, center + radius]
    return {
        "mean_mag": mean,
        "variance_mag2": float(variance),
        "baseline_correction_mag": center,
        "three_sigma_boundary_mag": limit,
        "needed_response_mag": center - limit,
        "statonly_full_response_bound_mag": radius,
        "fixed_background_chi2_upper_bound": float(
            max((mean - op.MB - correction) ** 2 / variance for correction in endpoints)
        ),
    }


def event_independence(full_stat, indices, attached):
    rows = [i for i, (_, _, host, _) in enumerate(attached) if host == "N3147"]
    op.require(
        len(rows) == 3 and len({attached[i][1] for i in rows}) == 3,
        "different N3147 event assignment",
    )
    local = full_stat[np.ix_(indices[rows], indices[rows])]
    off_diagonal = local[np.triu_indices(3, 1)]
    op.require(np.all(off_diagonal == off_diagonal[0]), "different N3147 covariance")
    return float(np.min(np.diag(local) - off_diagonal[0]))


def gaia_response(study, r22):
    _, fit, design, y = op.cw.r22_inputs(r22)
    row = origin.GAIA_ROW - 77
    _, _, coefficient, direction, mean_change, _ = origin.prior_update(
        fit, design, y, row, origin.NEW_SIGMA
    )
    unit = np.zeros(len(y))
    unit[row] = 1
    whitened = solve_triangular(fit.lower, unit, lower=True, check_finite=False)
    injection_residual = study.s - fit.basis @ (fit.basis.T @ study.s)
    old_shift = study.baseline @ study.s
    new_shift = old_shift - coefficient * direction[:37] * (
        whitened @ injection_residual
    )
    old_correction = float(study.weight @ old_shift)
    new_correction = float(study.weight @ new_shift)
    return {
        "covariance_rank_one_coefficient_mag2": float(coefficient),
        "mean_host_change_mag": float(np.mean(mean_change[:37])),
        "old_correction_mag": old_correction,
        "revised_correction_mag": new_correction,
        "correction_difference_mag": new_correction - old_correction,
        "revised_fixed_background_chi2": float(study.score(new_correction)),
    }


@dataclass
class Result:
    study: op.Study
    full: dict
    indices: np.ndarray
    order: np.ndarray
    attached: list
    distance_covariance: np.ndarray
    lower: np.ndarray
    upper: np.ndarray
    summary: dict


def analyze(r22, pp):
    study = op.build(r22, pp)
    table, indices, attached, _, _, order = op.cw.release_table(pp)
    full = {tag: full_covariance(pp, tag) for tag in op.COVS}
    groups = grouped_rows(study.hosts, attached)
    positional_stat = full["STATONLY"][np.ix_(indices, indices)]
    distance_covariance, maximal = host_covariance(positional_stat, groups)
    lower, upper = maps(study, distance_covariance)
    embedded = study.lift @ distance_covariance @ study.lift.T
    cross_host_max = max(
        abs(positional_stat[a, b] - embedded[a, b])
        for i, rows in enumerate(groups)
        for j in range(i)
        for a in rows
        for b in groups[j]
    )
    op.require(cross_host_max == 0, "nonzero cross-host SN remainder")

    residual_eigenvalues = {}
    for tag in op.COVS:
        for label, assignment in (
            (tag, full[tag][np.ix_(indices, indices)]),
            (tag + "_full", conditional(full[tag], indices)),
        ):
            residual_eigenvalues[label] = float(
                np.linalg.eigvalsh(assignment - embedded)[0]
            )
    op.require(min(residual_eigenvalues.values()) > 0, "bad covariance split")

    for q in (lower, upper):
        np.testing.assert_allclose(q @ study.x, np.eye(45)[:37], atol=1e-11, rtol=0)
        np.testing.assert_allclose(q @ study.z, study.d, atol=1e-11, rtol=0)
        np.testing.assert_allclose(q @ q.T, distance_covariance, atol=1e-11, rtol=0)
        for tag in op.COVS:
            remainder = full[tag].copy()
            remainder[np.ix_(indices, indices)] -= (study.lift @ q) @ (study.lift @ q).T
            np.linalg.cholesky(remainder)

    correction = [float(study.weight @ q @ study.s) for q in (lower, upper)]
    scores = [float(study.score(value)) for value in correction]
    op.require(scores[0] > 9 > scores[1], "no structured reversal")

    candidate_indices = order[indices]
    candidate_stat = full["STATONLY"][np.ix_(candidate_indices, candidate_indices)]
    host_covariance(candidate_stat, groups)
    sensitivity = {
        "positional": calibration(
            study,
            full["STAT+SYS"][np.ix_(indices, indices)],
            conditional(full["STATONLY"], indices),
            table,
            indices,
        ),
        "candidate": calibration(
            study,
            full["STAT+SYS"][np.ix_(candidate_indices, candidate_indices)],
            conditional(full["STATONLY"], candidate_indices),
            table,
            indices,
        ),
    }
    reference = study.baseline @ study.baseline.T
    base = study.base_fit @ study.base_fit.T
    off_diagonal = distance_covariance - np.diag(np.diag(distance_covariance))
    base_off_diagonal = base - np.diag(np.diag(base))
    weight = study.weight
    needed = float(weight @ study.base_fit @ study.s - study.limit)
    required_budget = (needed / np.linalg.norm(study.residual)) ** 2
    diagonal_ratio_floor = (
        required_budget
        - weight @ (off_diagonal - base_off_diagonal) @ weight
        + np.sum(weight**2 * np.diag(base))
    ) / np.sum(weight**2 * np.diag(reference))
    summary = {
        "host_variance_fraction": FRACTION,
        "response_eta": ETA,
        "maximal_host_variance_min_mag2": float(min(maximal)),
        "minimum_increment_eigenvalue_mag2": float(
            np.linalg.eigvalsh(distance_covariance - study.base_fit @ study.base_fit.T)[
                0
            ]
        ),
        "cross_host_statonly_remainder_max_mag2": float(cross_host_max),
        "remainder_minimum_eigenvalues_mag2": residual_eigenvalues,
        "lower_correction_mag": correction[0],
        "upper_correction_mag": correction[1],
        "lower_chi2": scores[0],
        "upper_chi2": scores[1],
        "same_covariance_max_error_mag2": float(
            np.max(abs(lower @ lower.T - upper @ upper.T))
        ),
        "necessary_uniform_distance_variance_ratio_for_reversal": float(
            diagonal_ratio_floor
        ),
        "constructed_distance_variance_ratio_range": [
            float(np.min(np.diag(distance_covariance) / np.diag(reference))),
            float(np.max(np.diag(distance_covariance) / np.diag(reference))),
        ],
        "n3147_independent_event_remainder_min_diagonal_mag2": {
            "positional": event_independence(full["STATONLY"], indices, attached),
            "candidate": event_independence(
                full["STATONLY"], candidate_indices, attached
            ),
        },
        "calibration_sensitivity": sensitivity,
        "gaia_variance_edit": gaia_response(study, r22),
    }
    return Result(
        study,
        full,
        indices,
        order,
        attached,
        distance_covariance,
        lower,
        upper,
        summary,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(args.r22, args.pp).summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
