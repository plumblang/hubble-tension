"""Regular forward solution of the idealized matter limit on a finite interval."""

from functools import lru_cache

import numpy as np

from growth_adjust import observation_costs
from growth_intersection import PV, Z
from matter_limit import DATA, terms
from pair_refit import expansion

LOCAL = {
    "nominal": PV["said"],
    "wide": PV["said"],
    **{
        name.removeprefix("stiskalek_6df_"): (z, y, lo)
        for name, _, _, _, z, y, lo, hi, *_ in DATA
        if name.startswith("stiskalek_6df_") and lo == hi
    },
}


@lru_cache(maxsize=8)
def grid(n, zs=tuple(Z)):
    # Chebyshev-Lobatto nodes in u=sqrt(a) including the regular singular point.
    j = np.arange(n + 1)
    u = (1 - np.cos(j * np.pi / n)) / 2
    lam = (-1.0) ** j
    lam[[0, -1]] *= 0.5
    x = u[:, None] - u
    H = (lam / lam[:, None]) / (x + np.eye(n + 1))
    H -= np.diag(H.sum(axis=1))
    target = 1 / np.sqrt(1 + np.array(zs))
    delta = target[:, None] - u
    K = lam / np.where(delta == 0, 1, delta)
    exact = np.any(delta == 0, axis=1)
    K[exact] = (delta == 0)[exact]
    K /= K.sum(axis=1, keepdims=True)
    return u, u[:, None] * H, K


def regular_mode(w, b, n=40, zs=tuple(Z)):
    """Return fD per unit present amplitude. Arrays allowed for complex steps."""
    u, A, K = grid(n, zs)
    w, b = np.broadcast_arrays(np.asarray(w), np.asarray(b))
    S, C, _, _ = terms(w[..., None], b[..., None], u)
    # G=D/a and V=(dD/d ln a)/a, normalized to one at u=0.
    # u G'=2(V-G), u V'=3(dG/S-(2-C/S)V).
    size = 2 * (n + 1)
    rows = np.arange(n + 1)
    M = np.zeros(w.shape + (size, size), dtype=S.dtype)
    h = n + 1
    M[..., :h, :h] = M[..., h:, h:] = A
    M[..., rows, rows] += 2
    M[..., rows, rows + h] = -2
    M[..., rows + h, rows] = -3 * S[..., :1] / S
    M[..., rows + h, rows + h] += 6 - 3 * C / S
    M[..., [0, h], :] = np.eye(size)[[0, h]]
    rhs = np.zeros(w.shape + (size, 1))
    rhs[..., [0, h], 0] = 1
    Y = np.linalg.solve(M, rhs)[..., 0]
    return ((Y[..., h:] @ K.T) / Y[..., n, None]) / (1 + np.array(zs))


def prediction(o, wiggle, v, law):
    rows = np.vstack([v, v + 1j * 1.0e-17 * np.eye(len(v))])
    t = rows[:, :3].T
    a, sigma = rows[:, 3:].T
    modes = regular_mode(t[1, :4], t[2, :4])
    growth = sigma * modes[[0, 1, 2, 3, 0, 0]].T

    def rate(z):
        return 1 / np.sqrt(expansion(0, t, np.log1p(z[..., None]))[0])

    return observation_costs(o, wiggle, a, growth, rate, LOCAL[law])
