"""Unchanged radial formulas beyond their original fitting domain."""

from math import comb

import numpy as np
from scipy.integrate import quad

from high_forest import Z

# isort: split
from histories import coordinate, inv
from monotone import Form, atoms
from physics import bernstein

T, W = np.polynomial.legendre.leggauss(64)


def extension(m, z=Z):
    # Retain the definition of u on the original interval. Do not clip the
    # polynomial argument at 1, nor change the pivot scale after seeing data.
    if isinstance(m, Form) or not m.n:
        x = 1 + np.r_[z, z * (T + 1) / 2]
        if isinstance(m, Form):
            a = atoms(x - 1)[:, m.support]

            def fn(t):
                return (1 + a @ t[1:]) ** (-1 / m.root)
        else:

            def fn(t):
                return inv(m.name, x, t)

        def terms(t):
            v = fn(t)
            return np.array([v[0], v[1:] @ W * z / 2, 1.0])

        def evaluate(t):
            y = terms(t)
            J = np.stack(
                [terms(t + 1j * 1.0e-18 * q).imag / 1.0e-18 for q in np.eye(len(t))],
                axis=1,
            )
            return y, J

        return evaluate
    n = m.n
    u, L = coordinate(z, m.p)
    # Incomplete beta functions need analytic continuation here. Instead
    # integrate the polynomial exactly using tail sums of degree n+1.
    b = bernstein(u, n)[0] * (1 + z) ** (-1 - m.p)
    a = np.cumsum(bernstein(u, n + 1)[0][::-1])[::-1][1:] * L / (n + 1)
    # Bernstein control values on [1,u] by blossoming. Positivity of all
    # controls is sufficient for a positive inverse rate throughout.
    P = np.zeros((n + 1, n + 1))
    for j in range(n + 1):
        P[j, n - j :] = bernstein(u, j)[0]
    M = np.vstack([b, a, P])
    J = np.c_[np.zeros(len(M)), M[:, m.support]]

    def evaluate(t):
        return M @ m.coefficients(t), J

    return evaluate


def radial(m, t, z):
    x = 1 + np.asarray(z)
    if isinstance(m, Form):
        return (1 + atoms(np.asarray(z))[..., m.support] @ t[1:]) ** (-1 / m.root)
    if not m.n:
        return inv(m.name, x, t)
    u = coordinate(z, m.p)[0]
    q = m.coefficients(t)
    return x ** (-1 - m.p) * sum(
        comb(m.n, j) * u**j * (1 - u) ** (m.n - j) * v for j, v in enumerate(q)
    )


def validate(m, t, y):
    r = radial(m, t, Z)
    d = quad(lambda z: radial(m, t, z), 0, Z, epsabs=1e-12, epsrel=1e-12)[0]
    gap = np.max(abs(y[:2] - [r, d]))
    if gap > 2.0e-8:
        raise ValueError((m.label, "distance check", gap))
    return gap
