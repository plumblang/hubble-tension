"""Profile nuisance amplitudes on each training panel with full released covariance."""

from dataclasses import dataclass
from functools import cached_property

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import least_squares

from histories import Evaluator, ZMAX
from observations import C

MAG = 5 / np.log(10)


def cardinal(z, n):
    # Barycentric cardinal functions at interior Chebyshev nodes in log(1+z).
    angles = (np.arange(n) + 0.5) * np.pi / n
    x = np.cos(angles)
    nodes = np.expm1((1 + x) * np.log1p(ZMAX) / 2)
    obs = 2 * np.log1p(z) / np.log1p(ZMAX) - 1
    delta = obs[:, None] - x
    hit = delta == 0
    w = (-1.0) ** np.arange(n) * np.sin(angles) / np.where(hit, 1, delta)
    w[hit.any(axis=1)] = hit[hit.any(axis=1)]
    return nodes, w / w.sum(axis=1, keepdims=True)


class Photometry:
    def __init__(self, sn, step=False, nodes=80, additional=()):
        self.sn = sn
        self.step = step
        self.n = len(sn.z)
        self.ladder = bool(sn.cal.any())
        self.k = 1 + int(step) + len(additional)
        flow = ~sn.cal
        self.X = np.column_stack(
            [np.ones(self.n), *([sn.step] if step else []), *additional]
        )
        if self.k > 1 and np.linalg.matrix_rank(self.X) != self.k:
            raise ValueError("rank-deficient photometry design")
        self.y = sn.y.copy()
        self.y[flow] -= MAG * np.log((1 + sn.hel[flow]) * sn.z[flow])
        self.WX = sn.W @ self.X
        self.wy = sn.W @ self.y
        self.proj = np.linalg.pinv(self.WX)
        self.z, interp = cardinal(sn.z, nodes)
        interp[sn.cal] = 0
        # QR only changes coordinates. No redshift binning and no noise truncation.
        matrix = np.column_stack(
            [self.WX, sn.W @ interp, sn.W @ (flow * self.ladder), self.wy]
        )
        R = np.linalg.qr(matrix, mode="r")
        k = self.k
        self.A = R[k:, k:-1]
        self.yw = R[k:, -1]
        self.nuis = solve_triangular(R[:k, :k], R[:k, k:])

    def direct(self, model, theta):
        flow = ~self.sn.cal
        _, distance = model.evaluate(self.sn.z[flow], theta)
        pred = np.zeros(self.n)
        pred[flow] = MAG * np.log(distance / self.sn.z[flow])
        if self.ladder:
            pred[flow] += 25 + MAG * np.log(C / theta[0])
        diff = self.wy - self.sn.W @ pred
        beta = self.proj @ diff
        res = self.WX @ beta - diff
        return res @ res, beta

    def transform(self, theta, integral, jac):
        b = np.r_[
            MAG * np.log(integral / self.z),
            25 + MAG * np.log(C / theta[0]) if self.ladder else 0.0,
        ]
        J = np.zeros((len(b), len(theta)))
        J[:-1] = MAG * jac / integral[:, None]
        if self.ladder:
            J[-1, 0] = -MAG / theta[0]
        return self.A @ b, self.A @ J, self.nuis[:, -1] - self.nuis[:, :-1] @ b


class Rulers:
    def __init__(self, data, mode="common"):
        if mode not in ["common", "ap"]:
            raise ValueError(mode)
        self.mode = mode
        self.block = data
        self.yw = data.W @ data.y
        self.h = data.role == "bao.d_h_over_r_d"
        self.m = data.role == "bao.d_m_over_r_d"
        self.v = data.role == "bao.d_v_over_r_d"
        if not (self.h | self.m | self.v).all():
            raise ValueError("unknown BAO axis")
        self.z = data.z
        uz = np.unique(self.z)
        self.design = (
            np.ones((len(data.z), 1))
            if mode == "common"
            else (self.z[:, None] == uz).astype(float)
        )

    def prediction(self, r, distance, dr, dI):
        g = np.where(self.h, r, distance)
        jac = np.where(self.h[:, None], dr, dI)
        idx = self.v
        if idx.any():
            g[idx] = np.cbrt(self.z[idx] * distance[idx] ** 2 * r[idx])
            jac[idx] = (g[idx] / 3)[:, None] * (
                dr[idx] / r[idx, None] + 2 * dI[idx] / distance[idx, None]
            )
        return g, jac

    def profile(self, g, jac, y):
        W = self.block.W
        if self.mode == "common":
            v = W @ g
            j = W @ jac
            norm = v @ v
            amp = (y @ v) / norm
            a_grad = ((y - 2 * amp * v) @ j) / norm
            return amp * v, amp * j + np.outer(v, a_grad), np.atleast_1d(amp)
        # Give each redshift an unrelated amplitude, including the single DV.
        # Preserve all covariances and use both radial and transverse errors.
        V = W @ (g[:, None] * self.design)
        gram = V.T @ V
        a = np.linalg.solve(gram, V.T @ y)
        r = V @ a - y
        fixed = W @ ((self.design @ a)[:, None] * jac)
        grad = -np.linalg.solve(
            gram, V.T @ fixed + self.design.T @ ((W.T @ r)[:, None] * jac)
        )
        return V @ a, fixed + V @ grad, a


@dataclass
class Result:
    model: object
    theta: np.ndarray
    sn: float
    clocks: float
    bao: float
    intercept: float
    offset: float
    amp: np.ndarray
    gradient: float
    nfev: int
    ok: bool

    @property
    def chi(self):
        return float(self.sn + self.clocks + self.bao)

    @property
    def score(self):
        return self.chi + 2 * len(self.theta) + 2 * self.model.code()

    @cached_property
    def active(self):
        low, high, _ = self.model.box()
        return np.flatnonzero((self.theta - low < 1e-5) | (high - self.theta < 1e-5))

    @cached_property
    def physical(self):
        # Numerical screen. Positivity of Bernstein coefficients is structural.
        z = np.linspace(0, ZMAX, 2001)
        r, _ = self.model.evaluate(z, self.theta)
        h = self.theta[0] / r
        return np.diff(h).min() >= -1e-10, h.min(), h.max()


class Panel:
    def __init__(self, sn, cc, bao=None):
        self.sn, self.cc, self.bao = sn, cc, bao
        nz = len(sn.z)
        self.s = slice(0, nz)
        self.c = slice(nz, nz + len(cc.z))
        self.b = slice(nz + len(cc.z), None)
        self.pool = Evaluator(np.concatenate([sn.z, cc.z, bao.z if bao else []]))
        self.data = (sn.yw, cc.W @ cc.y, bao.yw if bao else np.empty(0))

    def predictor(self, model, data=None):
        evaluate = self.pool.at(model)
        sn, cc, bao = self.sn, self.cc, self.bao
        obs = data if data is not None else self.data

        def residual(theta, info=False):
            r, distance, dr, dI = evaluate(theta)
            s, sj, mag = sn.transform(theta, distance[self.s], dI[self.s])
            if hasattr(cc, "intervals"):
                c, cj = cc.intervals(theta, r[self.c], dr[self.c])
            else:
                h = theta[0] / r[self.c]
                j = -dr[self.c] * (h / r[self.c])[:, None]
                j[:, 0] += 1 / r[self.c]
                cj = cc.W @ j
                c = cc.W @ h
            if bao:
                g, dg = bao.prediction(
                    r[self.b], distance[self.b], dr[self.b], dI[self.b]
                )
                b, bj, amp = bao.profile(g, dg, obs[2])
            else:
                b = np.empty(0)
                bj = np.empty((0, len(theta)))
                amp = np.empty(0)
            vals = (s, c, b)
            diffs = tuple(v - y for v, y in zip(vals, obs, strict=True))
            if info:
                return vals, diffs, mag, amp
            return np.concatenate(diffs), np.vstack([sj, cj, bj])

        return residual

    def result(self, model, t, data=None, gradient=0.0, nfev=0, ok=True):
        _, diffs, mags, amp = self.predictor(model, data)(t, True)
        return Result(
            model,
            t,
            *(r @ r for r in diffs),
            mags[0],
            mags[1] if self.sn.step else 0.0,
            amp,
            gradient,
            nfev,
            ok and bool((amp > 0).all()),
        )

    def fit(self, model, start=None, data=None, limit=250):
        low, high, initial = model.box()
        t0 = initial if start is None else np.asarray(start, dtype=float)
        function = self.predictor(model, data)
        state = None

        def cached(theta):
            nonlocal state
            if state is None or not np.array_equal(theta, state[0]):
                state = (theta.copy(), *function(theta))
            return state

        opt = least_squares(
            lambda t: cached(t)[1],
            t0,
            jac=lambda t: cached(t)[2],
            bounds=(low, high),
            ftol=1e-12,
            xtol=1e-11,
            gtol=1e-10,
            x_scale="jac",
            max_nfev=limit,
        )
        return self.result(model, opt.x, data, opt.optimality, opt.nfev, opt.success)

    def simulate(self, result, rng):
        vals = self.predictor(result.model)(result.theta, True)[0]
        return tuple(v + rng.standard_normal(len(v)) for v in vals)
