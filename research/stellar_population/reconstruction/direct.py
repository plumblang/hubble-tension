"""Reconstruct the matched operators in the original equation coordinates."""

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from release import BACKGROUND, GAIN, SELECT, Ladder, read, require


def solve(matrix, rhs):
    return cho_solve(cho_factor(matrix, lower=False), rhs)


def symmetric(m):
    return 0.5 * (m + m.T)


def check(label, observed, expected, precision):
    if not np.allclose(observed, expected, rtol=0, atol=precision):
        raise ValueError(
            f"{label} mismatch: maximum error {np.max(abs(observed - expected))}"
        )


@dataclass
class Fit:
    gls: np.ndarray
    matched: np.ndarray
    covariance: np.ndarray
    residual: np.ndarray
    length: float
    noise: np.ndarray


def fit(data, *, prior_sd=None):
    x, y = data.design, data.value
    s = data.pattern * GAIN
    noise = data.noise
    if prior_sd is not None:
        require(prior_sd > 0, "invalid prior")
        row = 3208 - 77
        np.testing.assert_array_equal(x[row], np.eye(45)[38])
        require(np.count_nonzero(noise[row]) == 1, "correlated prior")
        noise = noise.copy()
        noise[row, row] = prior_sd**2

    # Solve in the original units, equilibrating columns for the tight prior.
    chol = cho_factor(noise, lower=False)
    dual = cho_solve(chol, x)
    scale = 1 / np.sqrt(np.sum(x * dual, axis=0))
    normal = (x * scale).T @ (dual * scale)
    operator = scale[:, None] * solve(symmetric(normal), (dual * scale).T)
    check("all fitted columns", operator @ x, np.eye(x.shape[1]), 1e-11)
    p = operator[:37]
    # Construct the two orthogonal directions as covectors, not whitened data.
    e = cho_solve(chol, y - x @ (operator @ y))
    e = e / np.sqrt(e @ noise @ e)
    q0 = p + np.outer((data.distances - p @ y) / (e @ y), e)
    r = cho_solve(chol, s - x @ (operator @ s)) - e * (e @ s)
    r /= np.sqrt(r @ noise @ r)
    check("residual directions", r @ x, np.zeros(x.shape[1]), 2e-10)
    check("unchanged centre", r @ y, 0.0, 2e-9)
    check("orthogonal increment", q0 @ noise @ r, np.zeros(len(p)), 1e-11)
    require(r @ s > 0, "empty residual")
    # Refit the perturbed data instead of reading an imposed scalar correction.
    both = np.column_stack((y, y - s))
    fitted = scale[:, None] * np.linalg.solve(
        normal, (x * scale).T @ cho_solve(chol, both)
    )
    check("finite refit", fitted[:37, 0] - fitted[:37, 1], p @ s, 5e-11)
    return Fit(p, q0, symmetric(q0 @ noise @ q0.T), r, float(r @ s), noise)


@dataclass
class Calibration:
    weights: np.ndarray
    mean: float
    variance: float
    ceilings: dict
    axes: np.ndarray

    @property
    def cut(self):
        return self.mean - BACKGROUND - 3 * np.sqrt(self.variance)

    def score(self, c):
        return (self.mean - BACKGROUND - c) ** 2 / self.variance


def calibrate(data, order=None):
    ix = data.indices if order is None else order[data.indices]
    embed = np.zeros((1701, 37))
    embed[ix] = data.incidence
    ceilings = {}
    for tag, m in data.matrices.items():
        # The lift is indexed on both complete original axes, before any cut.
        precision = embed.T @ solve(m, embed)
        ceilings[tag] = symmetric(np.linalg.inv(precision))
    block = data.matrices["STAT+SYS"][np.ix_(ix, ix)]
    ones = np.ones(len(ix))
    u = solve(block, ones)
    u /= u.sum()
    require(min(u @ data.incidence) > 0, "nonpositive host weight")
    mean = u @ (data.photometry - data.incidence @ data.distances)
    return Calibration(
        u @ data.incidence, float(mean), float(u @ block @ u), ceilings, ix
    )


def certify_pair(data: Ladder, f, cal, left, right, *, interior=True):
    s = data.pattern * GAIN
    results = []
    previous = None
    constant = 4.5 * GAIN * (data.field < -8.31085)
    for q in (left, right):
        check("design", q @ data.design, SELECT, 5e-11)
        check("centre", q @ data.value, data.distances, 5e-10)
        check(
            "host-constant injection",
            q @ (data.design[:, :37] @ constant),
            constant,
            1e-12,
        )
        covariance = q @ f.noise @ q.T
        if previous is not None:
            check("shared covariance", covariance, previous, 1e-13)
        previous = covariance
        for tag, matrix in data.matrices.items():
            gap = np.linalg.eigvalsh(cal.ceilings[tag] - covariance)[0]
            require(gap >= -1e-12, f"{tag} noise budget")
            if interior:
                rest = matrix.copy()
                rest[np.ix_(cal.axes, cal.axes)] -= (
                    data.incidence @ covariance @ data.incidence.T
                )
                np.linalg.cholesky(rest)
        shifts = q @ s
        check("injection sign", data.distances - q @ (data.value - s), shifts, 5e-10)
        results.append(shifts)
    return np.array(results)


def pair(data, f, cal, axis, *, interior=True):
    offset = np.outer(axis, f.residual)
    left, right = f.matched - offset, f.matched + offset
    return certify_pair(data, f, cal, left, right, interior=interior)


def cap_axis(f, maximum):
    slack = maximum - np.diag(f.covariance)
    require(min(slack) >= 0, "variance cap below minimum")
    return np.sqrt(slack)


def analyze(data, f, cal):
    w = cal.weights
    s = data.pattern * GAIN
    base = f.matched @ s
    center = w @ base
    k = cal.ceilings["STATONLY"] - f.covariance
    axis = (k @ w) / np.sqrt(w @ k @ w)
    edges = pair(data, f, cal, axis, interior=False)
    for tag, m in cal.ceilings.items():
        require(np.linalg.eigvalsh(m - f.covariance)[0] > 0, f"infeasible {tag}")
    radius = f.length * np.sqrt(w @ k @ w)
    check(
        "sharp bounds", edges @ w, np.array([center - radius, center + radius]), 1e-12
    )
    interior = pair(data, f, cal, 0.95 * axis)
    pvar = w @ f.covariance @ w
    threshold = pvar + ((center - cal.cut) / f.length) ** 2
    require(center > cal.cut, "different side of cut")
    step = (center - cal.cut) / radius
    critical = pair(data, f, cal, step * axis)
    check(
        "critical variance",
        w @ (f.covariance + step**2 * np.outer(axis, axis)) @ w,
        threshold,
        1e-14,
    )
    check("critical calibration", cal.score(critical[0] @ w), 9.0, 1e-11)
    capped = cap_axis(f, (data.table6[:, 1] + 0.0005) ** 2)
    restricted = pair(data, f, cal, capped)
    check(
        "printed caps",
        np.diag(f.covariance) + capped**2,
        (data.table6[:, 1] + 0.0005) ** 2,
        1e-14,
    )
    check(
        "maximum attainable at box corner",
        restricted @ w,
        center + np.array([-1.0, 1.0]) * f.length * (w @ capped),
        1e-12,
    )
    # The lower member touches zero in eight hosts. Move both maps inside
    # the caps and above zero to give a strict two-sided witness.
    clipped = np.minimum(capped, base / f.length)
    require(min(clipped) > 0, "no positive centred pair")
    positive_floor = pair(data, f, cal, clipped)[0]
    check("joint floor", positive_floor, np.maximum(restricted[0], 0), 1e-12)
    positive = pair(data, f, cal, 0.95 * clipped)
    require(positive.min() > 0, "negative fitted host response")
    require(
        np.all(
            np.diag(f.covariance) + (0.95 * clipped) ** 2
            < (data.table6[:, 1] + 0.0005) ** 2
        ),
        "excess variance in positive pair",
    )
    return dict(
        center=center,
        radius=radius,
        axis=axis,
        shifts=interior,
        endpoints=edges,
        restricted=restricted,
        positive=positive,
        positive_floor=positive_floor,
        minimum_sd=np.sqrt(pvar),
        critical_sd=np.sqrt(threshold),
        pair_sd=np.sqrt(pvar + (0.95 * w @ axis) ** 2),
    )


def report(data, f, cal, result):
    w = cal.weights
    diff = data.distances - f.gls @ data.value
    gap = max(diff - data.half_step) - min(diff + data.half_step)
    sd = np.sqrt(np.diag(f.gls @ f.noise @ f.gls.T))
    error = np.abs(f.gls @ data.value - data.table6[:, 0])
    print(
        f"R22 Table 6: {np.sum(error <= 0.0005)} means, {np.sum(abs(sd - data.table6[:, 1]) <= 0.0005)} errors in print cells"
    )
    print(
        f"Largest mean discrepancy {data.hosts[error.argmax()]} {max(error):.12f} mag"
    )
    print(
        f"Pantheon+ minus R22 [{min(diff):.12f},{max(diff):.12f}] mag, common offset gap {gap:.12f} mag"
    )
    print(
        f"R22 response {w @ f.gls @ data.pattern * GAIN:.12f} mag, residual norm {f.length:.12f}"
    )
    print(
        f"Calibrator {cal.mean:.12f} mag, variance {cal.variance:.15f} mag^2, lower cut {cal.cut:.12f} mag"
    )
    for name in ("minimum_sd", "critical_sd", "pair_sd"):
        print(f"{name} {result[name]:.12f} mag")
    print(
        f"Minimum with caps and nonnegative corrections {w @ result['positive_floor']:.12f} mag"
    )
    for name in ("endpoints", "shifts", "restricted", "positive"):
        a, b = result[name] @ w
        print(
            f"{name} {a:.12f}, {b:.12f} mag; separation {(b - a) * 1000:.9f} mmag; chi-square {cal.score(a):.9f}, {cal.score(b):.9f}"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r22", type=Path)
    parser.add_argument("pp", type=Path)
    args = parser.parse_args()
    data = read(args.r22, args.pp)
    f = fit(data)
    cal = calibrate(data)
    report(data, f, cal, analyze(data, f, cal))
