"""Conditional design limits for a positive calibration shift, with one unknown field rule."""

import argparse
import io
from pathlib import Path
from statistics import NormalDist

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.special import ndtr

from projection import TARGET, inputs, minimal_controls, summarize

GAUSS = NormalDist()
SIZE = 0.005
N = 200_000
SEED = 2601213


def allocation(separation, size):
    """Equalize the worst single-coordinate power subject to a union bound."""
    if not (
        0 < size < 0.5 and np.all(np.isfinite(separation)) and np.all(separation > 0)
    ):
        raise ValueError("invalid test")
    lo = min(separation) + GAUSS.inv_cdf(size / len(separation)) - 1
    hi = min(separation)
    for _ in range(80):
        mid = (lo + hi) / 2
        if sum(ndtr(mid - separation)) > size:
            hi = mid
        else:
            lo = mid
    return separation - lo, GAUSS.cdf(lo)


def host_example(x, cov, fit, indices, amplitude):
    """Constant positive step on all hosts outside the 0.4 Mpc potential mask."""
    s = np.ones(len(x))
    s[indices] = 0
    if np.any(s[2150:]) or not np.any(s):
        raise ValueError("only host Cepheids may move")
    fraction = -fit.weight @ s
    if not 0 < fraction < 1:
        raise ValueError("invalid effective weight")
    step = amplitude / fraction
    boost = 10 ** (step / 11.25) - 1
    if not 0 < boost <= 0.15:
        raise ValueError("outside the response grid")
    s *= step
    # A uniform M31 response is absorbed by its own free distance.
    np.testing.assert_array_equal(np.flatnonzero(x[:, 40]), np.arange(2593, 2648))
    np.testing.assert_allclose(fit.weight @ x[:, 40], 0, atol=2e-12)
    chol = cholesky(cov, lower=True)
    u = solve_triangular(chol, s, lower=True)
    a = solve_triangular(chol, x, lower=True)
    best, _, rank, _ = np.linalg.lstsq(a, u, rcond=None)
    if rank != x.shape[1]:
        raise ValueError("deficient design")
    np.testing.assert_allclose(-best[42], amplitude, atol=2e-12, rtol=0)
    return fraction, boost, np.linalg.norm(u - a @ best), s


def analyze(data):
    _, x, cov, _, controls, _, selected = data
    fits = summarize(data, io.StringIO())
    full = fits["calibrator"]
    arms = [k for k in fits if k not in ("calibrator", "common")]
    rows = np.array([full.weight - fits[k].weight for k in arms])
    variance = rows @ cov @ rows.T
    sigma = np.sqrt(np.diag(variance))
    correlation = variance / np.outer(sigma, sigma)
    np.testing.assert_allclose(correlation, correlation.T, atol=1e-12)
    common_error = np.sqrt(fits["common"].variance - full.variance)
    level = GAUSS.inv_cdf(1 - SIZE)
    observed = np.array([full.mean - fits[k].mean for k in arms])
    upper = observed + GAUSS.inv_cdf(0.95) * sigma
    print(f"Maximum 95% upper endpoint {max(upper):.8f} mag ({arms[np.argmax(upper)]})")
    print(
        f"Largest one-sided tail at the benchmark {max(ndtr((observed - TARGET) / sigma)):.8f}"
    )
    print(
        f"All-rule control separation {TARGET / common_error:.8f}, power {ndtr(TARGET / common_error - level):.8f}"
    )
    print(
        f"Control correlation range {min(correlation[np.triu_indices(len(rows), 1)]):.6f} "
        f"to {max(correlation[np.triu_indices(len(rows), 1)]):.6f}"
    )
    essential = [arms.index(k) for k in minimal_controls(controls)]
    rows = rows[essential]
    sigma = sigma[essential]
    correlation = correlation[np.ix_(essential, essential)]
    k = essential.index(arms.index("potential_0_4"))
    fit = fits["potential_0_4"]
    least = (cov @ fit.weight - x @ fit.dual) / sigma[k] ** 2
    np.testing.assert_allclose(least[fit.indices], 0, atol=2e-10)
    np.testing.assert_allclose(-full.weight @ least, 1, atol=2e-12)
    outside = least[~np.isin(np.arange(len(x)), fit.indices)] * TARGET
    print(
        f"Least separated response on {len(outside)} stars, {min(outside):.8f} to {max(outside):.8f} mag"
    )
    rng = np.random.default_rng(SEED)
    draws = (
        rng.standard_normal((N, len(essential))) @ cholesky(correlation, lower=True).T
    )
    # The smaller amplitude is an illustration of sensitivity to the target.
    # It does not import the uniform model's feasible set to another force law.
    for amplitude in (TARGET, 11.25 * np.log10(1.00927735)):
        separation = amplitude / sigma
        thresholds, power = allocation(separation, SIZE)
        false = np.mean(np.any(draws > thresholds, axis=1))
        if false > SIZE + 6 * np.sqrt(SIZE * (1 - SIZE) / N):
            raise ValueError("false positive calibration failed")
        rates = np.mean(draws + separation > thresholds, axis=0)
        if max(abs(rates - power)) > 6 * np.sqrt(power * (1 - power) / N) + 6 / N:
            raise ValueError("single-coordinate power check failed")
        fraction, boost, distance, step = host_example(
            x, cov, full, selected["potential_0_4"], amplitude
        )
        offset = -rows @ step / sigma
        np.testing.assert_allclose(offset[k], separation[k], rtol=1e-11)
        simulated = np.mean(np.any(draws + offset > thresholds, axis=1))
        hardest = -rows @ least * amplitude / sigma
        np.testing.assert_allclose(hardest[k], separation[k], rtol=1e-11)
        minimum = np.mean(np.any(draws + hardest > thresholds, axis=1))
        cap = ndtr(separation[k] - level)
        step_cap = ndtr(distance - level)
        if (
            not power <= cap
            or minimum > cap + 6 * np.sqrt(cap * (1 - cap) / N) + 6 / N
            or simulated > step_cap + 6 * np.sqrt(step_cap * (1 - step_cap) / N) + 6 / N
        ):
            raise ValueError("inconsistent design bounds")
        print(
            f"C={amplitude:.8f} mag, power in [{power:.8f},{cap:.8f}] for a minimax test"
        )
        print(
            f"0.4 Mpc step, weight={fraction:.8f}, x={boost:.8f}, D={distance:.8f}, ceiling={step_cap:.8f}"
        )
        print(
            f"Simulation, false={false:.8f}, step={simulated:.8f}, aligned={minimum:.8f}, "
            f"individual checks={min(rates):.8f} to {max(rates):.8f}"
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path)
    analyze(inputs(p.parse_args().inputs))
