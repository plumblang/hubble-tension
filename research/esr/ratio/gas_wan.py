"""Reconstruct the Wan et al. pressure-ratio likelihood and test the calibration integral."""

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, minimize_scalar
from scipy.special import gammaln, ndtr
from scipy.stats import nct, norm

from gas_data import pressure
from releases import options, write


def quadrature(n, edges):
    x, w = np.polynomial.legendre.leggauss(n)
    y = np.array(edges)
    t = (y[:-1] + y[1:]) / 2
    h = np.diff(y) / 2
    return (t[:, None] + h[:, None] * x).ravel(), (h[:, None] * w).ravel()


class Mixture:
    def __init__(self, p, n=20):
        # t = (N(0,1)+c) / r, r=sqrt(chi^2_nu/nu), h=ln r.
        t, w = quadrature(n, [-43, -23, -12, -6, -3, 0, 3, 6, 10])
        v = p.nu[:, None]
        h = t / np.sqrt(2 * v)
        log = (
            (v / 2) * np.log(v / 2)
            - gammaln(v / 2)
            + np.log(2)
            + v * (h - np.exp(2 * h) / 2)
            - 0.5 * np.log(2 * v)
        )
        self.w = np.exp(log) * w
        if max(abs(self.w.sum(axis=1) - 1)) > 1.0e-11:
            raise ValueError("mixture integration")
        self.sd = p.scale[:, None] / np.exp(h)
        self.mean = p.loc[:, None] + p.c[:, None] * self.sd

    def density(self, i, x, s):
        V = self.sd[i] ** 2 + s**2
        r = np.asarray(x)[..., None] - self.mean[i]
        return np.exp(-0.5 * r**2 / V) @ (self.w[i] / np.sqrt(2 * np.pi * V))

    def interpolant(self, s, x, keep):
        return [
            CubicSpline(x, np.log(self.density(i, x, s)), extrapolate=False)
            for i in keep
        ]


def policy(p, tag):
    if tag not in ("full", "clean", "fixed", "zero"):
        raise ValueError(tag)
    return [
        i
        for i, k in enumerate(p.names)
        if tag != "clean" or k not in ("a478", "pks0745")
    ]


def pressure_fit(p, mixture, D, ref, tag, s=0.13):
    ids = policy(p, tag)
    t = (
        np.log(p.measurement)
        + 0.5 * np.log(D / ref)
        - np.log1p(p.alpha * (0 if tag == "zero" else 0.09))
    )

    def loss(B):
        return -2 * sum(np.log(mixture.density(i, t[i] - B, s)) for i in ids)

    fit = minimize_scalar(
        loss, bounds=(-1, 1), method="bounded", options={"xatol": 1.0e-11}
    )
    if not fit.success or abs(fit.x) > 0.95:
        raise ValueError("normalization")
    return fit.fun, fit.x


def knots(p, tag, n):
    ii = policy(p, tag)
    if tag in ("full", "clean"):
        x, w = quadrature(n, [-7, -2, 2, 7])
        b = 0.09 + 0.13 * x
        w *= norm.pdf(x)
    else:
        b, w = np.array([0.09 if tag == "fixed" else 0.0]), np.ones(1)
    # B includes the mean temperature response. Integrate the calibration
    # bias b_f analytically after substituting A=.5 ln(H/70)+b_f.
    B, v = quadrature(n, [-2.0, -0.85, -0.5, *np.linspace(-0.3, 0.4, 8), 0.6, 0.8, 1.5])
    A = (B[:, None] - np.log1p(0.88 * b)).ravel()
    factors = np.outer(v, w).ravel() * np.exp(2 * A)
    y = np.array(
        [
            np.log(p.measurement[i]) - A - np.tile(np.log1p(p.alpha[i] * b), len(B))
            for i in ii
        ]
    )
    return ii, y, A, factors


def posterior(p, order, dx):
    m = Mixture(p, order)
    t = np.arange(-2.0, 3.0 + dx / 2, dx)
    cases = {tag: knots(p, tag, order) for tag in ("full", "clean", "fixed", "zero")}
    # Jeffreys prior has no normalizing integral at zero because the
    # noiseless-scatter likelihood is finite and positive. Show floors.
    J = np.log([1.0e-6, 0.001, 0.01, 0.04, 0.09, 0.18, 0.4, 1.0, 3.0])
    z, dz = quadrature(order, J)
    scales = np.exp(z)
    support = {key: [] for key in cases}
    for s in scales:
        interp = m.interpolant(s, t, range(len(p.z)))
        for key, (ids, y, _A, g) in cases.items():
            L = np.sum([interp[i](q) for i, q in zip(ids, y, strict=True)], axis=0)
            if not np.all(np.isfinite(L)):
                raise ValueError("density coverage")
            support[key].append(g * np.exp(L))
    for key, (_i, _y, A, _g) in cases.items():
        # p(H)dH gives exp(-2*b_f). Completing the square tilts N(.024,.026^2).
        q = (0.024 - 2 * 0.026**2 - A) / 0.026

        def prob(h, q=q):
            return ndtr(q + 0.5 * np.log(h / 70) / 0.026)

        hi = prob(200)
        for low, high in [(0.001, 1.0), (1.0e-6, 3.0), (0.01, 1.0)]:
            w = dz * (scales >= low) * (scales <= high)
            a = w @ np.array(support[key])
            b = w * (np.array(support[key]) @ hi)
            a /= b.sum()
            b /= b.sum()

            def quantile(g, a=a, prob=prob):
                return brentq(lambda h: a @ prob(h) - g, 0.001, 200.0)

            def neg_density(h, a=a, q=q):
                t = q + 0.5 * np.log(h / 70) / 0.026
                return -(a @ np.exp(-0.5 * t * t)) / (np.sqrt(2 * np.pi) * 0.052 * h)

            mode = minimize_scalar(neg_density, bounds=(25.0, 130.0), method="bounded")

            def interval(x, quantile=quantile):
                return quantile(x + 0.683) - quantile(x)

            shortest = minimize_scalar(
                interval,
                bounds=(0.0001, 0.3169),
                method="bounded",
                options={"xatol": 1e-8},
            )
            if not (mode.success and shortest.success):
                raise ValueError("marginal optimization")
            values = [quantile(g) for g in (0.1585, 0.5, 0.8415)]
            values.extend([mode.x, quantile(shortest.x), quantile(shortest.x + 0.683)])
            mean = b @ scales
            yield [
                key,
                order,
                dx,
                low,
                high,
                *values,
                mean,
                np.sqrt(b @ ((scales - mean) ** 2)),
                b[scales < 0.01].sum(),
            ]


def run(a):
    p = pressure(a)
    m = Mixture(p)
    tests = []
    for i, k in enumerate(p.names):
        for x in (-0.32, -0.08, 0.0, 0.17, 0.32):
            for s in (0.0, 0.13):

                def single(t, i=i, x=x, s=s):
                    return nct.pdf(
                        x - t * s, p.nu[i], p.c[i], loc=p.loc[i], scale=p.scale[i]
                    )

                val = (
                    quad(
                        lambda t, single=single: single(t) * norm.pdf(t),
                        -11,
                        11,
                        epsabs=2.0e-12,
                    )[0]
                    if s
                    else single(0)
                )
                approx = m.density(i, x, s)
                if not abs(approx - val) < 1.0e-8:
                    raise ValueError((k, x, s, val, approx))
                tests.append([k, x, s, approx, val, abs(val - approx)])
    rows = []
    for n, dx in [(16, 0.006), (24, 0.003)]:
        rows.extend(posterior(p, n, dx))
        print(n, rows[-12], flush=True)
    write(
        a.out / "gas_convolution.csv",
        "key residual scatter mixture independent gap",
        tests,
    )
    write(
        a.out / "gas_posterior.csv",
        "rule order spacing floor upper p1585 median p8415 mode shortest_lower shortest_upper mean_scatter scatter_sd below_001",
        rows,
    )


if __name__ == "__main__":
    run(options())
