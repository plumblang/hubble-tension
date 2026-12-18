"""A separate smooth canonical comparison with local, nonnegative kinetic terms."""

from functools import lru_cache

import numpy as np
from scipy.interpolate import BSpline

from continuation import Z

# isort: split
from fitting import MAG
from observations import C


@lru_cache
def rule(n):
    z, w = np.polynomial.legendre.leggauss(n)
    return (z + 1) * 0.5, w * 0.5


def power(r, t):
    y = r[:, 0] + r[:, 1:] @ t[1:]
    v = 1 / np.sqrt(y)
    J = (-0.5 * v / y)[:, None] * r
    J[:, 0] = 0
    return v, J


class Local:
    """F=(H/H0)^2. D_x(F-dx^3) is a positive quadratic B-spline."""

    def __init__(self, d, cells, mesh="z"):
        self.d, self.cells = d, cells
        self.edges = np.linspace(0, Z, cells + 1)
        self.mesh = mesh
        if mesh == "log":
            self.edges = np.expm1(np.linspace(0, np.log1p(Z), cells + 1))
            self.edges[-1] = Z
        elif mesh != "z":
            raise ValueError("mesh")
        self.knots = np.r_[0.0, 0.0, self.edges, Z, Z]
        self.label = f"local{cells}_{round(d * 100)}"
        self.n = cells + 2
        self.b = BSpline(self.knots, np.eye(self.n), 2, extrapolate=False)
        self.I = self.b.antiderivative()
        # Values at 0, 1/3, 2/3, 1 recover cubic Bernstein coefficients.
        v = np.arange(4) / 3
        self.grid = (self.edges[:-1, None] * (1 - v) + v * self.edges[1:, None]).ravel()
        self.to_controls = np.linalg.inv(
            np.stack(
                [(1 - v) ** 3, 3 * v * (1 - v) ** 2, 3 * v * v * (1 - v), v**3], axis=1
            )
        )
        f, yp = self.features(self.grid), self.derivative(self.grid)
        x = (1 + self.grid)[:, None]
        left = 4 * f - x * yp
        right = 6 * f - x * yp
        right[:, 0] -= 3 * d * x[:, 0] ** 3
        self.L = self.controls(left)
        self.V = self.controls(right)
        self.T = self.controls(f)

    def controls(self, F):
        return (self.to_controls @ F.reshape(self.cells, 4, -1)).reshape(len(F), -1)

    def features(self, z):
        z = np.atleast_1d(z)
        return np.c_[1 + self.d * ((1 + z) ** 3 - 1), self.I(z)]

    def derivative(self, z):
        z = np.atleast_1d(z)
        return np.c_[3 * self.d * (1 + z) ** 2, self.b(z)]

    def kinetic(self, z, t):
        return self.b(z) @ t[1:]

    def radial(self, z):
        F = self.features(z)
        return lambda t: power(F, t)

    def operator(self, z, n=8):
        z = np.asarray(z)
        if z.ndim != 1 or min(z) < 0 or max(z) > Z:
            raise ValueError("outside spline support")
        k = np.searchsorted(self.edges, z, side="right") - 1
        edges = np.r_[np.arange(self.cells), k]
        a = self.edges[edges]
        h = np.r_[self.edges[1:], z] - a
        u, w = rule(n)
        weights = w * h[:, None]
        M = self.features((a[:, None] + u * h[:, None]).ravel())
        rad = self.radial(z)

        def evaluate(t):
            r, J = rad(t)
            y = self.integrate(M, weights, k, t)
            return r, y[:, 0], J, y[:, 1:]

        return evaluate

    def integrate(self, M, weights, k, t):
        h, g = power(M, t)
        total = (weights[:, None, :] @ np.c_[h, g].reshape(*weights.shape, -1))[:, 0]
        prior = np.cumsum(
            np.vstack([np.zeros(total.shape[1]), total[: self.cells]]), axis=0
        )
        return prior[k] + total[self.cells :]

    def evaluate(self, z, t):
        f, g, _, _ = self.operator(z, 14)(t)
        return f, g


class Training:
    def __init__(self, m, p, n=6):
        self.sn = p.sn
        if self.sn.ladder:
            raise ValueError("requires unanchored candles")
        self.snfit = m.operator(p.sn.sn.z, n)
        self.clock = p.cc
        self.rate = m.radial(p.cc.z)

    def __call__(self, t):
        p = self.sn
        _, D, _, J = self.snfit(t)
        diff = p.wy - p.sn.W @ (MAG * np.log(D / p.sn.z))
        beta = p.proj @ diff
        res = p.WX @ beta - diff
        sn = res @ res
        grad = 2 * MAG * ((res @ p.sn.W) / D) @ J
        c = self.clock
        r, g = self.rate(t)
        h = t[0] / r
        e = c.W @ (h - c.y)
        cc = e @ e
        dh = -(h / r)[:, None] * g
        dh[:, 0] = 1 / r
        return sn, cc, grad + 2 * (e @ c.W) @ dh, beta


def velocities(m, x, v):
    lo, hi, vel, sigma = v.T
    sd = np.hypot(250, sigma)
    t, res = x[:-6], x[-5:]
    z = (vel + sd * res) / C
    r, y, _, dy = m.operator(z)(t)
    scale = C / (t[0] * (1 + z))
    da = scale * y
    J = np.zeros((5, len(x)))
    J[:, :-6] = scale[:, None] * dy
    J[:, 0] -= da / t[0]
    J[:, -5:] = np.diag(sd / C * scale * (r - y / (1 + z)))
    return np.r_[da - lo, hi - da], np.vstack([J, -J])
