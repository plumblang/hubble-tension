"""Stress the local histories at several wavelengths before using a growth summary."""

from math import exp, sqrt
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PPoly

from control_growth import Field
from growth_intersection import Z
from radial_dust import rational
from radial_local_proof import controls, curves
from radial_transfer import response
from releases import options, write

# isort: split
from growth import START
from observations import C


class Cubic(Field):
    def __init__(self, m, x):
        super().__init__(
            "local", SimpleNamespace(model=m, theta=x[:-1], amp=[x[-1]]), m.d
        )
        s = m.I
        p = PPoly.from_spline((s.t, s.c @ x[1:-1], s.k))
        self.edges = m.edges
        self.f = p.c[:, s.k : -s.k]
        self.base = 1 - self.om

    def derivatives(self, N, mass):
        z = np.expm1(-N)
        x = z + 1
        i = np.clip(
            np.searchsorted(self.edges, z, side="right") - 1, 0, len(self.edges) - 2
        )
        t = z - self.edges[i]
        a, b, c, d = self.f[:, i]
        F = mass + self.base + ((a * t + b) * t + c) * t + d
        l = 3 * mass + x * ((3 * a * t + 2 * b) * t + c)
        u = 6 * mass + x * x * (6 * a * t + 2 * b)
        v = 6 * mass + 6 * a * x**3
        return F, -l, l + u, -l - 3 * u - v


def background(a):
    for r, m, v in curves(a):
        if r["scope"] == "joint" and float(r["width"]) <= 1.34:
            yield r, Cubic(m, np.array(v, float))


def verify(bg, k):
    step = np.min(np.diff(np.log1p(bg.edges)))
    now, u = response(bg, k, 2e-8, grid=Z, max_step=step)
    a, b = response(bg, k, 5e-10, grid=Z, max_step=step * 0.5)
    y = np.vstack((a, b))
    gap = np.max(abs(y - np.vstack((now, u))) / np.maximum(1, abs(y)))
    low = gap
    if gap > 1.0e-5:
        h, j = response(bg, k, 1.0e-11, grid=Z, max_step=step * 0.125)
        gap = discrepancy(np.vstack((h, j)), y)
        a, b = h, j
    return a, b, low, gap


def pieces(bg):
    # Recover local residual density and velocity by exact integration of
    # the three quadratic Bernstein controls. No subtraction of dust terms.
    z = list(map(rational, bg.edges))
    data = list(controls(z, rational(bg.om), list(map(rational, bg.r.theta[1:]))))
    out = []
    for i in reversed(range(len(data))):
        a = max(START, -np.log1p(bg.edges[i + 1]))
        b = -np.log1p(bg.edges[i])
        if a >= b:
            continue
        r, (l, c, u) = data[i]
        h = z[i + 1] - z[i]
        y = map(float, (r[0], l, 2 * (c - l) / h, 2 * (l - 2 * c + u) / h**2))
        out.append((a, b, float(1 + z[i]), *y))
    return out


def integrate(bg, k, grid, initial=None, tol=1e-10):
    # Evolve directly in delta_phi and d delta_phi/d ln a, stopping at
    # every knot. V'' is piecewise continuous and jumps at cell edges.
    grid = -np.log1p(grid)
    start = np.eye(4, 2) if initial is None else initial
    state = start.ravel()
    cols = start.shape[1]
    out = np.full((len(grid), len(state)), np.nan)
    out[grid == START] = state
    for a, b, x0, base, l, q, w in pieces(bg):

        def rhs(N, y, x0=x0, base=base, l=l, q=q, w=w):
            x = exp(-N)
            h = x - x0
            mass = bg.om * x**3
            F = mass + base + h * (l + h * (q / 2 + h * w / 6))
            L = x * (l + h * (q + h * w / 2))
            U = x * x * (q + h * w)
            s = (3 * mass + L) / (2 * F)
            D, f, r, v = y.reshape(4, cols)
            dm = 1.5 * mass / F * D - (2 - s) * f
            if not k:
                return np.array([f, dm, v, v * 0]).ravel()
            Y = sqrt(L / F)
            slope = s - 0.5 - 0.5 * U / L
            V1 = (U - 5 * L) / 6
            V2 = (5 * L + 3 * U - w * x**3) / 6
            force = 3 * V1 / (Y * F)
            mu = 3 * (V2 - V1 * slope) / L
            if abs((slope + 3 - s) * Y + force) > 1e-7:
                raise ValueError("field equation")
            du = Y * f - (3 - s) * v - (mu + (C * k * x / 100) ** 2 / F) * r
            return np.array([f, dm + 2 * Y * v - force * r, v, du]).ravel()

        ii = np.flatnonzero((grid > a) & (grid <= b))
        sol = solve_ivp(
            rhs,
            (a, b),
            state,
            rtol=tol,
            atol=tol * 1e-4,
            dense_output=len(ii) > 0,
            method="DOP853",
        )
        if not sol.success:
            raise ValueError(sol.message)
        state = sol.y[:, -1]
        if len(ii):
            out[ii] = sol.sol(grid[ii]).T
    if not np.all(np.isfinite(out)):
        raise ValueError("integration grid")
    return out.reshape(len(grid), 4, cols)


def discrepancy(a, b):
    return np.max(abs(a - b) / np.maximum(1, abs(a)))


def run(a):
    summary, rows = [], []
    for r, bg in background(a):
        grid = np.unique(np.r_[Z, np.expm1(-np.linspace(START, 0, 2001))])
        ids = np.searchsorted(grid, Z)
        for k in (0.0, 0.01, 0.03, 0.1):
            n, v, loose, err = verify(bg, k)
            y = integrate(bg, k, grid)
            coarse = integrate(bg, k, grid, tol=2e-8)
            compare = np.vstack((y[0, 0], y[ids, 1]))
            test = discrepancy(compare, np.vstack((n, v)))
            gap = discrepancy(y[:, :2], coarse[:, :2])
            print(r["id"], k, loose, err, gap, test, y[0, 0], flush=True)
            if max(err, gap, test) > 1.0e-5:
                raise ValueError("unresolved growth calculation")
            key = [r["id"], k]
            for i, z in zip(ids, Z, strict=True):
                rows.append([*key, z, *[format(u, ".17g") for u in y[i, :2].ravel()]])
            for init in [0.5, 1.0, 1.5]:
                D, f = (y[:, :2] @ [1.0, init]).T
                j = np.argmax(abs(D))
                flip = np.flatnonzero(D <= 0)
                summary.append(
                    [
                        *key,
                        init,
                        loose,
                        err,
                        gap,
                        test,
                        D[0],
                        f[0],
                        grid[j],
                        D[j],
                        min(D),
                        min(f),
                        grid[flip[-1]] if len(flip) else "",
                    ]
                )
    write(
        a.out / "radial_local_modes.csv",
        "id k initial coarse transformed_gap direct_gap formulation_gap D0 F0 z_peak D_peak min_D min_velocity negative_z",
        summary,
    )
    write(a.out / "radial_local_columns.csv", "id k z D_d D_f F_d F_f", rows)


if __name__ == "__main__":
    run(options())
