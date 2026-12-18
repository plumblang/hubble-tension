"""Finite search over positive inverse expansion functions, and controls."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb

import numpy as np
from scipy.special import betainc

from observations import K
from reproduce import LOG

ZMAX = 2.5
PIVOTS = (-1, -0.5, 0, 0.5, 1, 2)
DEGREES = (*range(1, 7), 8, 10, 12)
PARAMETERS = {
    "coast": [],
    "cubic": [],
    "selfpower": [],
    "constant": [],
    "lcdm": [(0.01, 0.95, 0.3)],
    "stretch": [(0.05, 0.6, 0.16)],
    "powerlaw": [(0.5, 5, 1.5)],
    "exponential": [(0.05, 2, 1.1)],
    "doubleexp": [(0.01, 0.5, 0.13)],
    "indexpower": [(0.05, 2, 0.36)],
    "fluid": [(0.01, 0.95, 0.3), (0.5, 6, 3)],
    "cpl": [(0.01, 0.95, 0.3), (-2.5, 0, -1), (-5, 3, 0)],
}
X, W = np.polynomial.legendre.leggauss(32)
T = (X + 1) / 2
W = W / 2


def coordinate(z, p):
    # u' = (1+z)^(-1-p) / length and 0 <= u <= 1 on the study interval.
    if p == 0:
        length = np.log1p(ZMAX)
        return np.log1p(z) / length, length
    length = -np.expm1(-p * np.log1p(ZMAX)) / p
    return -np.expm1(-p * np.log1p(z)) / (p * length), length


def basis(z, p, n):
    u, length = coordinate(z, p)
    u = np.clip(u, 0, 1)[:, None]
    j = np.arange(n + 1)
    b = np.array([comb(n, i) for i in j]) * u**j * (1 - u) ** (n - j)
    return b * (1 + z[:, None]) ** (-p - 1), length * betainc(j + 1, n - j + 1, u) / (
        n + 1
    )


def esr(name, params):
    h, *a = params
    if name in ("lcdm", "fluid"):
        return [h * h * (1 - a[0]), h * h * a[0], *a[1:]]
    if name == "exponential":
        return [h * h * np.exp(-a[0]), np.exp(-a[0])]
    if name == "doubleexp":
        return [np.exp(2 * np.log(h) * np.exp(-a[0])), np.exp(a[0])]
    if name == "cubic":
        return [h * h - 1]
    return [h * h, *a]


def inv(name, x, params):
    if name == "constant":
        return np.ones_like(x, dtype=params.dtype)
    if name == "cpl":
        h, o, w, v = params
        return (
            o * x**3
            + (1 - o) * np.exp(3 * (1 + w + v) * np.log(x) - 3 * v * (1 - 1 / x))
        ) ** (-0.5)
    return params[0] * np.exp(-0.5 * LOG[name](x, esr(name, params)))


@dataclass(frozen=True)
class Model:
    name: str
    p: float = 0
    n: int = 0
    support: tuple = ()

    @property
    def label(self):
        if not self.n:
            return self.name
        return "b%d_%02d_%s" % (
            PIVOTS.index(self.p),
            self.n,
            "".join("0123456789abc"[j] for j in self.support),
        )

    def box(self):
        ranges = [(40, 110, 70)]
        if not self.n:
            ranges += PARAMETERS[self.name]
        else:
            # Use the value of a smooth reference to initialize only.
            u = np.array(self.support) / self.n
            _, length = coordinate(0, self.p)
            x = (
                (1 - self.p * length * u) ** (-1 / self.p)
                if self.p
                else np.exp(length * u)
            )
            start = x ** (1 + self.p) / np.sqrt(0.7 + 0.3 * x**3)
            ranges.extend([(0.02, 50, t) for t in start])
        return np.asarray(ranges, dtype=float).T

    def coefficients(self, theta):
        q = np.ones(self.n + 1, dtype=theta.dtype)
        q[list(self.support)] = theta[1:]
        return q

    def code(self):
        # Discrete two-part menu, conditional on entering the polynomial family.
        if not self.n:
            return 0.0
        sizes = tuple(
            sorted(set([*range(1, min(self.n, 3 if self.n <= 6 else 2) + 1), self.n]))
        )
        return np.log(
            len(PIVOTS) * len(DEGREES) * len(sizes) * comb(self.n, len(self.support))
        )

    def evaluate(self, z, theta):
        z = np.atleast_1d(z).astype(float)
        theta = np.asarray(theta)
        if not np.all(np.isfinite(theta)) or theta[0].real <= 0:
            raise ValueError("invalid expansion parameters")
        if not np.all((z >= 0) & (z <= ZMAX)):
            raise ValueError("outside the measured late domain")
        if self.n:
            b, a = basis(z, self.p, self.n)
            q = self.coefficients(theta)
            if np.min(q) <= 0:
                raise ValueError("nonpositive Bernstein coefficient")
            return b @ q, a @ q
        r = inv(self.name, 1 + z, theta)
        return r, z * (inv(self.name, 1 + z[:, None] * T, theta) @ W)

    def elapsed(self, theta, lo=1.8, hi=2.2):
        z = lo + (hi - lo) * T
        return K * (hi - lo) / theta[0] * (W @ (self.evaluate(z, theta)[0] / (1 + z)))


def candidates():
    for p in PIVOTS:
        for n in DEGREES:
            js = range(1, n + 1)
            for k in range(1, n + 1):
                if k == n or k <= (3 if n <= 6 else 2):
                    for support in combinations(js, k):
                        yield Model("bernstein", p, n, support)


@lru_cache(None)
def menu():
    all_models = [Model(k) for k in PARAMETERS] + list(candidates())
    models = {m.label: m for m in all_models}
    if len(models) != len(all_models):
        raise ValueError("duplicate model ID")
    return models


class Evaluator:
    """Cache the linear maps for an entire family on one observation grid."""

    def __init__(self, z):
        self.z = z
        self.cache = {}
        if not np.all((z >= 0) & (z <= ZMAX)):
            raise ValueError("outside the measured late domain")

    def at(self, m):
        if not m.n:

            def reference(theta):
                r, s = m.evaluate(self.z, theta)
                jac = [
                    m.evaluate(self.z, theta + 1j * 1e-18 * e)
                    for e in np.eye(len(theta))
                ]
                return (
                    r,
                    s,
                    *[np.array(v).imag.T / 1e-18 for v in zip(*jac, strict=True)],
                )

            return reference
        k = (m.p, m.n)
        if k not in self.cache:
            self.cache[k] = basis(self.z, *k)
        b, a = self.cache[k]
        rb = b[:, m.support]
        ri = a[:, m.support]
        # Omitted coefficients, including q0, are one.
        base_b = b.sum(axis=1)
        base_a = a.sum(axis=1)
        db = np.column_stack([np.zeros(len(b)), rb])
        da = np.column_stack([np.zeros(len(a)), ri])

        def polynomial(theta):
            dev = theta[1:] - 1
            return base_b + rb @ dev, base_a + ri @ dev, db, da

        return polynomial
