"""Propose adversarial stellar signals. The independent bounds do not trust this search."""

import argparse
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import ndtri

import crowding_rows as rows
from panel_rows import inj, packed, require
from population import positional

BITS = 44
COUNT = 2150
CAP = 2.5 * np.log10(1.15)
TARGET = 0.048
Z = ndtri(0.995) + ndtri(0.90)


def support(q, t, groups, low, high):
    def maximizer(price):
        coef = q - price * t
        slope = np.where(coef > 0, high, low)
        gain = np.where(np.bincount(groups, weights=slope * coef) > 0, CAP, 0.0)
        return np.r_[slope * gain[groups], gain]

    left, right = -1.0, 1.0

    def val(a):
        return t @ a[: len(t)]

    require(val(maximizer(left)) > TARGET > val(maximizer(right)), "no price bracket")
    for _ in range(60):
        mid = (left + right) / 2
        if val(maximizer(mid)) > TARGET:
            left = mid
        else:
            right = mid
    a, b = maximizer(left), maximizer(right)
    return b + (a - b) * ((TARGET - val(b)) / (val(a) - val(b)))


def propose(precision, t, z, sigma, groups, lo, hi, steps=200):
    midpoint = (lo + hi) / 2
    gain = TARGET / (t @ midpoint)
    interior = np.r_[gain * midpoint, np.full(37, gain)]
    state = interior.copy()
    for _ in range(steps):
        y = state[:COUNT]
        residual = precision @ y
        adjusted = z - sigma * residual / np.sqrt(Z**2 - y @ residual)
        change = support(adjusted, t, groups, lo, hi) - state
        ds = change[:COUNT]
        dr = precision @ ds

        def loss(a):
            return -a * (z @ ds) - sigma * np.sqrt(
                max(0.0, Z**2 - (y + a * ds) @ (residual + a * dr))
            )

        state += minimize_scalar(loss, bounds=(0, 1), method="bounded").x * change
    # Leave the witness strictly inside the track and gain limits so it can
    # be rounded, normalized back to the scalar and checked by intervals.
    state = 0.9999 * state + 0.0001 * interior
    s = state[:COUNT]
    require(abs(t @ s - TARGET) < 1e-12, "lost scalar")
    return np.rint(np.ldexp(np.array([state[COUNT:][groups], s]), BITS)).astype(
        np.int64
    )


def search(r22, pp):
    d = rows.build(r22)
    _, _, second, third = inj.population(r22)
    projection = inj.WhitenedFit(d.x, d.v)
    cols = np.column_stack((d.x, d.u))
    augmented = inj.WhitenedFit(cols, d.v)
    probe = np.eye(len(d.x), COUNT)
    residual = augmented.residual(probe)
    precision = residual.T @ residual
    weights = positional(pp)
    w = np.array([weights[h] for h in d.hosts[:37]])
    t = w @ projection.coefficients(probe)[:37]
    a = w @ projection.coefficients(d.u)[:37]
    z = a @ augmented.coefficients(probe)[45:]
    sigma = np.linalg.norm(np.linalg.solve(augmented.upper.T, np.r_[np.zeros(45), a]))
    args = (precision, t, z, sigma, d.groups[:COUNT])
    tracks = propose(*args, np.minimum(second, third), np.maximum(second, third))
    wide = propose(*args, np.full(COUNT, 4.11), np.full(COUNT, 5.17))
    return packed(
        "id gain track broad_gain broad",
        ((f"r22_{i:04d}", *r) for i, r in enumerate(np.vstack((tracks, wide)).T)),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("r22", "pp", "output"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    result = search(args.r22, args.pp)
    with args.output.open("x") as out:
        out.write(result)
