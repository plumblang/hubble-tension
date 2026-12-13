"""Conditional robust Gaussian noise bounds for the fixed SN--tip design."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri

from research.stellar_population.sn_tip import study


SIZE = 0.05
TARGET_POWER = 0.90
ASSIGNMENTS = ("positional", "candidate")
TIP_CASES = ("diagonal", "free_psd")


@dataclass
class Certificate:
    assignment: str
    tip_case: str
    q: np.ndarray
    v: np.ndarray
    t: np.ndarray
    sn_covariance: np.ndarray
    tip_covariance: np.ndarray
    joint_covariance: np.ndarray
    nuisance_shift: np.ndarray
    sn_sigma: float
    tip_sigma: float
    worst_sigma: float
    observed_contrast: float

    @property
    def np_upper(self):
        return float(
            ndtr(
                abs(study.TIP_TRUE_MINUS_INFERRED) / self.worst_sigma - ndtri(1 - SIZE)
            )
        )

    @property
    def sign_lower(self):
        return float(
            2 * SIZE * ndtr(abs(study.TIP_TRUE_MINUS_INFERRED) / self.worst_sigma)
        )


def nuisance_design(obs):
    """Host distances, one SN zero point, and four tip calibration terms."""
    a = obs.attachment
    n = len(obs.curves)
    return np.block(
        [
            [a, np.ones((n, 1)), np.zeros((n, 4))],
            [np.eye(10), np.zeros((10, 1)), obs.design[:, :4]],
        ]
    )


def sn_only_covariance(obs, pp, assignment):
    """The study's conditional subtraction, never the composite STATONLY block."""
    c = study.statonly_block(pp, obs.curves, assignment)
    c -= obs.attachment @ study.distance_covariance() @ obs.attachment.T
    np.linalg.cholesky(c)
    return c


def host_covariance(c, a):
    information = a.T @ np.linalg.solve(c, a)
    return np.linalg.solve(information, np.eye(a.shape[1]))


def diagonal_weights(s, tip_sigma, design):
    tip = np.diag(tip_sigma**2)

    def weights(ratio):
        return study.minimum_variance(s + ratio * tip, design)

    def residual(ratio):
        q = weights(ratio)
        return np.sqrt(q @ s @ q / (q @ tip @ q)) - ratio

    ratio = brentq(residual, 0.0, 1e6, xtol=1e-13)
    q = weights(ratio)
    return q, tip @ q / np.sqrt(q @ tip @ q)


def free_psd_weights(s, tip_sigma, design, zero_index):
    """Solve the verified nine-sign face, then check its full subgradient."""
    e = np.eye(len(tip_sigma))[:, zero_index]
    constraints = np.column_stack((design, e))
    target = np.r_[np.array([0.0, 0.0, 0.0, 0.0, 1.0]), 0.0]
    q0 = study.minimum_variance(s, constraints, target)
    inverse_constraints = np.linalg.solve(s, constraints)
    inverse_s = np.linalg.solve(s, np.eye(len(tip_sigma)))
    residual_operator = inverse_s - inverse_constraints @ np.linalg.solve(
        constraints.T @ inverse_constraints, inverse_constraints.T
    )
    signs = np.array([-1, -1, 0, -1, 1, -1, -1, -1, 1, 1])
    if zero_index != study.HOSTS.index("N2442"):
        raise ValueError("the fixed sign face has its zero at N2442")
    loading = tip_sigma * signs
    curvature = float(loading @ residual_operator @ loading)
    if not 0 <= curvature < 1:
        raise ValueError("invalid sign-face curvature")
    sn_sigma = np.sqrt((q0 @ s @ q0) / (1 - curvature))
    q = q0 - sn_sigma * residual_operator @ loading
    if not np.array_equal(np.sign(np.where(abs(q) < 1e-10, 0, q)), signs):
        raise ValueError("the proposed sign face is inactive")
    np.testing.assert_allclose(q @ constraints, target, atol=1e-10, rtol=0)
    np.testing.assert_allclose(np.sqrt(q @ s @ q), sn_sigma, atol=1e-10, rtol=0)
    gradient = s @ q / sn_sigma + loading
    multipliers = np.linalg.lstsq(constraints, gradient, rcond=None)[0]
    np.testing.assert_allclose(constraints @ multipliers, gradient, atol=1e-10, rtol=0)
    t = loading.copy()
    t[zero_index] = -multipliers[-1]
    if abs(t[zero_index]) > tip_sigma[zero_index] + 1e-10:
        raise ValueError("zero-coordinate subgradient exceeds its bound")
    np.testing.assert_allclose(
        design @ np.linalg.lstsq(design, s @ q / sn_sigma + t, rcond=None)[0],
        s @ q / sn_sigma + t,
        atol=1e-10,
        rtol=0,
    )
    return q, t


def make_certificate(obs, c, assignment, tip_case):
    a = obs.attachment
    x = obs.design
    s = host_covariance(c, a)
    if tip_case == "diagonal":
        q, t = diagonal_weights(s, obs.tip_sigma, x)
        tip = np.diag(obs.tip_sigma**2)
    elif tip_case == "free_psd":
        q, t = free_psd_weights(s, obs.tip_sigma, x, study.HOSTS.index("N2442"))
        tip = np.outer(t, t) + np.diag(obs.tip_sigma**2 - t**2)
    else:
        raise ValueError(f"unknown tip case {tip_case}")
    v = np.linalg.solve(c, a @ s @ q)
    np.testing.assert_allclose(a.T @ v, q, atol=1e-10, rtol=0)
    np.testing.assert_allclose(q @ x, [0, 0, 0, 0, 1], atol=1e-10, rtol=0)
    sn_sigma = float(np.sqrt(v @ c @ v))
    tip_sigma = float(np.sqrt(q @ tip @ q))
    worst_sigma = sn_sigma + tip_sigma
    np.testing.assert_allclose(tip @ q, tip_sigma * t, atol=1e-10, rtol=0)
    cross = -np.outer(c @ v / sn_sigma, t)
    joint = np.block([[c, cross], [cross.T, tip]])
    if np.linalg.eigvalsh(joint).min() < -1e-10:
        raise ValueError("least-favourable joint covariance is not PSD")
    w = np.r_[v, -q]
    np.testing.assert_allclose(w @ joint @ w, worst_sigma**2, atol=1e-10, rtol=0)
    signal = study.TIP_TRUE_MINUS_INFERRED
    physical_shift = np.r_[np.zeros(len(v)), -signal * obs.response]
    b = nuisance_design(obs)
    target_shift = signal / worst_sigma**2 * (joint @ w)
    nuisance_shift = np.linalg.lstsq(b, target_shift - physical_shift, rcond=None)[0]
    np.testing.assert_allclose(
        physical_shift + b @ nuisance_shift, target_shift, atol=1e-10, rtol=0
    )
    np.testing.assert_allclose(w @ b, np.zeros(b.shape[1]), atol=1e-10, rtol=0)
    observed = float(v @ obs.apparent_sn - q @ obs.apparent_tip)
    return Certificate(
        assignment,
        tip_case,
        q,
        v,
        t,
        c,
        tip,
        joint,
        nuisance_shift,
        sn_sigma,
        tip_sigma,
        worst_sigma,
        observed,
    )


def results(pp):
    obs = study.observations(pp)
    covariances = {
        assignment: sn_only_covariance(obs, pp, assignment)
        for assignment in ASSIGNMENTS
    }
    certificates = {
        (assignment, tip_case): make_certificate(
            obs, covariances[assignment], assignment, tip_case
        )
        for tip_case in TIP_CASES
        for assignment in ASSIGNMENTS
    }
    combined = {}
    for tip_case in TIP_CASES:
        positional = certificates[("positional", tip_case)]
        # A single test cannot change its curve weights with the unknown ordering.
        candidate_s = covariances["candidate"]
        candidate_at_positional = float(
            np.sqrt(positional.v @ candidate_s @ positional.v) + positional.tip_sigma
        )
        if candidate_at_positional > positional.worst_sigma + 1e-10:
            raise ValueError("positional solution does not certify the joint optimum")
        combined[tip_case] = (positional, candidate_at_positional)
    return obs, certificates, combined


def required_sigma(signal=study.TIP_TRUE_MINUS_INFERRED):
    return abs(signal) / (ndtri(1 - SIZE) + ndtri(TARGET_POWER))


def certificate_dict(item):
    return {
        "assignment": item.assignment,
        "tip_case": item.tip_case,
        "q": item.q.tolist(),
        "v": item.v.tolist(),
        "t": item.t.tolist(),
        "sn_covariance": item.sn_covariance.tolist(),
        "tip_covariance": item.tip_covariance.tolist(),
        "joint_covariance": item.joint_covariance.tolist(),
        "nuisance_shift": item.nuisance_shift.tolist(),
        "sn_sigma": item.sn_sigma,
        "tip_sigma": item.tip_sigma,
        "worst_sigma": item.worst_sigma,
        "observed_contrast": item.observed_contrast,
        "sign_lower": item.sign_lower,
        "np_upper": item.np_upper,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pp", type=Path, help="pinned pantheon-response directory")
    parser.add_argument(
        "--certificate",
        action="store_true",
        help="print full numerical certificates as JSON",
    )
    args = parser.parse_args()
    _, certificates, combined = results(args.pp)
    if args.certificate:
        print(
            json.dumps(
                {
                    f"{assignment}_{tip_case}": certificate_dict(item)
                    for (assignment, tip_case), item in certificates.items()
                },
                indent=2,
            )
        )
        return
    print(f"signal_mag={study.TIP_TRUE_MINUS_INFERRED:.12f}")
    print(f"required_sigma_for_90pct_power_mag={required_sigma():.12f}")
    print(
        "tip_case,assignment,sn_sigma,tip_sigma,worst_sigma,sign_lower,np_upper,observed"
    )
    for (assignment, tip_case), item in certificates.items():
        print(
            f"{tip_case},{assignment},{item.sn_sigma:.12f},{item.tip_sigma:.12f},"
            f"{item.worst_sigma:.12f},{item.sign_lower:.9f},{item.np_upper:.9f},"
            f"{item.observed_contrast:.12f}"
        )
    for tip_case, (item, candidate_at_positional) in combined.items():
        print(
            f"combined_{tip_case}_worst_sigma_mag={item.worst_sigma:.12f} "
            f"candidate_at_positional_mag={candidate_at_positional:.12f}"
        )
    print(f"zero_signal_size_and_power={SIZE:.9f}")


if __name__ == "__main__":
    main()
