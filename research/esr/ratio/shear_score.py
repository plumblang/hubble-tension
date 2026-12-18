"""Profile a common lens strength at each angle without dividing noisy shears."""

from dataclasses import dataclass

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.sparse import csr_matrix

from releases import options, write
from shear_data import BINS, load
from shear_inputs import VECTORS


def cost(y, c):
    a = solve_triangular(cholesky(c, lower=True), y, lower=True)
    return a @ a


def cuts(key, name):
    ends = BINS[key]
    if name == "small":
        return [np.arange(n) for n in ends]
    if name == "extra":
        return [np.arange(n + 1) for n in ends]
    if name == "less":
        return [np.arange(n - 1) for n in ends]
    if name == "outer":
        return [np.arange(n, 20) for n in ends]
    if name == "all":
        return [np.arange(20) for _ in ends]
    raise KeyError(name)


@dataclass
class Contrast:
    y: np.ndarray
    c: np.ndarray
    group: np.ndarray

    @classmethod
    def read(cls, d, name, only=None):
        g = []
        for k, mask in enumerate(cuts(d.key, name)):
            if only is None or k == only:
                g.extend(k * 80 + 2 * 20 + mask)
        idx = np.r_[g, np.array(g) + 20].astype(int)
        return cls(d.values[idx], d.cov[np.ix_(idx, idx)], np.array(g) // 80)

    def evaluate(self, r, vec=None):
        # D=[Id,-diag(r)]. D annihilates the unknown strength independently
        # at each angular bin, retaining all released cross-terms.
        n = len(self.group)
        v = self.y if vec is None else vec
        r = np.asarray(r)[self.group]
        u = v[:n] - r * v[n:]
        c = self.c
        cov = (c[:n, :n] - c[:n, n:] * r) - (c[n:, :n] - c[n:, n:] * r) * r[:, None]
        return cost(u, cov)

    def profile(self):
        start = np.array([0.9, 0.8])
        x = minimize(
            self.evaluate,
            start,
            method="Nelder-Mead",
            options={"xatol": 1.0e-10, "fatol": 1.0e-12},
        )
        if not x.success or np.max(abs(x.x - start)) > 0.7:
            raise ValueError(("profile", x))
        return x.x, x.fun

    def ranges(self, x, q, j):
        def solve(v):
            def f(w):
                r = x.copy()
                r[j], r[1 - j] = v, w
                return self.evaluate(r)

            y = minimize_scalar(
                f, bounds=(-2, 3), method="bounded", options={"xatol": 1.0e-9}
            )
            if not y.success or not -1.99 < y.x < 2.99:
                raise ValueError("edge in profile")
            return y.fun - q - 1

        return [brentq(solve, b, x[j]) for b in (-1.0, 2.0)]


def regular(d, nlens, subset):
    if subset == "all":
        return [(j, np.arange(20)) for j in range(nlens)]
    # A sensitivity cut with complete four-source rows, separate from Table II.
    return [(j, np.arange(10)) for j in range(nlens)]


def prepared(d, nlens, subset="all"):
    take = regular(d, nlens, subset)
    grid = np.arange(len(d.values)).reshape(-1, 4, 20)
    ix = np.concatenate([grid[j][:, sel].T for j, sel in take]).ravel()
    group = np.concatenate([np.repeat(j, len(sel)) for j, sel in take])
    return d.values[ix], d.cov[np.ix_(ix, ix)], group


def remove(data, response, extra=None):
    y, c, idx = data
    n = max(idx) + 1
    offsets = []
    for j in range(n):
        m = response[j, :, None]
        if extra is not None:
            m = np.column_stack([m, extra[j]])
        ortho, tri = np.linalg.qr(m, mode="complete")
        if np.min(abs(tri.diagonal())) < 1.0e-10:
            raise ValueError("dependent lens templates")
        offsets.append(ortho[:, m.shape[1] :].T)
    # A null projection gives the same cost as a GLS fit, with no determinant
    # for a nuisance prior. The signed coefficients are unconstrained.
    p = np.array(offsets)[idx]
    k = p.shape[1]
    cols = 4 * np.arange(len(idx))[:, None, None] + np.arange(4)
    cols = np.broadcast_to(cols, p.shape)
    D = csr_matrix(
        (p.ravel(), cols.ravel(), np.arange(0, p.size + 1, 4)),
        shape=(len(idx) * k, len(y)),
    )
    return cost(D @ y, D @ (D @ c).T)


def profile(a):
    rows = []
    for key in VECTORS:
        data = load(a, key)
        for name in ("small", "outer", "all", "less", "extra"):
            panel = Contrast.read(data, name)
            x, q = panel.profile()
            for j, b in enumerate(cuts(key, name)):
                lo, hi = panel.ranges(x, q, j)
                one = Contrast.read(data, name, j)
                result = minimize_scalar(
                    lambda r, one=one: one.evaluate([r, r]),
                    bounds=(-1, 2),
                    method="bounded",
                )
                rows.append(
                    [
                        key,
                        name,
                        j + 1,
                        int(min(b)),
                        int(max(b)),
                        data.theta[min(b), 0],
                        data.theta[max(b), 2],
                        len(b),
                        x[j],
                        lo,
                        hi,
                        q,
                        len(panel.group) - 2,
                        result.x,
                        result.fun,
                        len(b) - 1,
                    ]
                )
    write(
        a.out / "shear_ratios.csv",
        "selection angles lens first last min_arcmin max_arcmin n best lower upper joint_cost joint_dof alone alone_cost alone_dof",
        rows,
    )


if __name__ == "__main__":
    profile(options())
