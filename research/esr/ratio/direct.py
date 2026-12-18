"""Scale-free ratios in the measured coordinates. One extraction at a time."""

from dataclasses import dataclass

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import brentq
from scipy.stats import chi2

from releases import (
    DH,
    DV,
    FOCUS,
    HDM,
    HIGH,
    LOW,
    TARGET,
    basis,
    options,
    paper,
    pick,
    prior,
    unified,
    write,
)
from tracers import dr14

P95 = chi2.ppf(0.95, 1)
BALL = chi2.ppf(0.95, 4)


def limits(z, lower=0.0, upper=2.0, target=TARGET):
    """Sharp transport enclosure using a local log-slope bound at either end."""
    if (
        lower > upper
        or max(target[0], z[0]) >= min(target[1], z[1])
        or min(*z, *target) < 0
    ):
        raise ValueError("ordered, disjoint endpoint corrections required")
    v = np.log1p(target) - np.log1p(z)
    v[1] *= -1
    return np.exp(
        [np.minimum(lower * v, upper * v).sum(), np.maximum(lower * v, upper * v).sum()]
    )


@dataclass
class Pair:
    name: str
    z: tuple
    y: np.ndarray
    c: np.ndarray
    covariance: str

    def __post_init__(self):
        if not (
            self.z[0] < self.z[1]
            and self.y.shape == (2,)
            and self.c.shape == (2, 2)
            and np.all(self.y > 0)
            and np.allclose(self.c, self.c.T)
        ):
            raise ValueError(self.name)
        np.linalg.cholesky(self.c)

    @property
    def value(self):
        return self.y[0] / self.y[1]

    @property
    def rho(self):
        return self.c[1, 0] / np.sqrt(self.c[0, 0] * self.c[1, 1])

    def cost(self, r):
        if r <= 0:
            raise ValueError("ratio must be positive")
        v = np.array([1.0, -r])
        return (v @ self.y) ** 2 / (v @ self.c @ v)

    def bounds(self, budget, rho=None):
        return fieller(self.y, self.c, budget, rho)


def fieller(y, c, budget, rho=None):
    # Invert the Gaussian contrast. Closed, positive finite cases only.
    a, b = y
    v, w = np.diag(c)
    cov = c[0, 1] if rho is None else rho * np.sqrt(v * w)
    A, B, C = b * b - budget * w, a * b - budget * cov, a * a - budget * v
    disc = B * B - A * C
    if (rho is not None and abs(rho) > 1) or min(A, B, C, disc, budget) <= 0:
        raise ValueError("Fieller set not a bounded positive interval")
    return np.array([C / (B + np.sqrt(disc)), (B + np.sqrt(disc)) / A])


class ShapePair:
    covariance = "between_tracers_zero"

    def __init__(self, name, b):
        self.name = name
        self.z = tuple(np.unique(b.z)[[2, 5]])
        block = pick(b, *[(z, role) for z in self.z for role in (DV, HDM)])
        self.y, self.c = block.y, block.cov
        if (
            np.any(self.c[2:, :2] != 0)
            or np.min(self.y - np.sqrt(BALL * np.diag(self.c))) <= 0
        ):
            raise ValueError("expected separate, well measured ShapeFit tracers")
        v, p, w, q = self.y
        self.value = w / v * np.cbrt((q / p) ** 2 * self.z[0] / self.z[1])

    def project(self, r):
        # For fixed ratio of AP coordinates, both remaining constraints are linear.
        # The squared residual is a rational function of u=(q/p * p_obs/q_obs)^(1/3).
        if r <= 0:
            raise ValueError("ratio must be positive")
        v, p, w, q = self.y
        k = r / self.value * w / v
        j = q / p
        u = Polynomial([0.0, 1.0])
        u2, u3 = u**2, u**3
        d1 = u2 * w - k * v
        d2 = Polynomial([q]) - j * p * u3
        a = self.c[0, 0] * k * k + self.c[2, 2] * u2**2
        b = self.c[0, 1] * k * j * u3 + self.c[2, 3] * u2
        c = self.c[1, 1] * j**2 * u3**2 + self.c[3, 3]
        top = c * d1**2 + a * d2**2 - 2 * b * d1 * d2
        bottom = a * c - b * b
        stat = top.deriv() * bottom - top * bottom.deriv()
        best = np.inf
        witness = None
        for x in stat.roots():
            if abs(x.imag) > 1e-8 or x.real <= 0:
                continue
            x = x.real
            mat = np.array([[-k, 0, x**2, 0], [0, -j * x**3, 0, 1.0]])
            d = mat @ self.y
            solved = np.linalg.solve(mat @ self.c @ mat.T, d)
            y = self.y - self.c @ mat.T @ solved
            value = d @ solved
            if value < best and np.min(y) > 0:
                best, witness = value, y
        boundary = np.min(self.y**2 / np.diag(self.c))
        if best >= boundary:
            raise ValueError("global interior projection not established")
        return best, witness

    def cost(self, r):
        return self.project(r)[0]

    def bounds(self, budget):
        def search(sign):
            def value(f):
                return self.cost(self.value * np.exp(sign * f)) - budget

            upper = 0.05
            while value(upper) < 0:
                upper *= 1.5
            return self.value * np.exp(sign * brentq(value, 0, upper, xtol=1e-13))

        return np.array([search(-1), search(1)])


def samples(args):
    d, cc, old, sets, eb = basis(args)
    s = pick(d, (HIGH, DH), (LOW, DH))
    yield Pair("dr2", (LOW, HIGH), s.y, s.cov, "released")
    # No new independent data. Same low bin, alternative high-z reductions.
    narrow = unified(args)["narrow"]
    n = pick(narrow, (1.49, DH)).with_block(pick(d, (LOW, DH)))
    yield Pair("dr2_narrow", (LOW, 1.49), n.y, n.cov, "between_bins_zero")
    yield Pair(
        "dr2_table_iv",
        (LOW, HIGH),
        np.array([12.817, 19.455]),
        np.diag(np.square([0.516, 0.330])),
        "between_bins_zero",
    )
    for tag, e in eb.items():
        yield Pair("dr16_" + tag, (0.698, 1.48), *e.radial(), "between_tracers_zero")
    for entry in dr14(args):
        yield Pair(*entry)
    for tag, b in sets.items():
        yield ShapePair(tag, b)
    s = pick(cc, (0.6797, "cc.bc03_rate"), (1.363, "cc.bc03_rate"))
    yield Pair("bc03", tuple(s.z), s.y, s.cov, "released")
    if "Simon et" not in paper(args, "2106.11317v2", [1]):
        raise ValueError("historical chronometer caveat")
    for z in [1.43, 1.53]:
        s = pick(cc, (0.6797, "cc.bc03_rate")).with_block(
            pick(old, (z, "cc.remaining"))
        )
        yield Pair(
            "cc_" + str(round(z * 100)), tuple(s.z), s.y, s.cov, "illustrative_zero"
        )


def run(args):
    rows, coordinates, transfers, correlations, tests = [], [], [], [], []
    fits = {tag: prior(tag) for tag in ("des", "des_step", "des_late", "des_late_step")}
    for p in samples(args):
        native = p.bounds(P95)
        shape = isinstance(p, ShapePair)
        rows.append(
            [
                p.name,
                *p.z,
                p.covariance,
                p.value,
                *p.bounds(1),
                *native,
                *limits(p.z) * native,
                *p.bounds(BALL if shape else P95),
            ]
        )
        for j, y in enumerate(p.y):
            coordinates.append([p.name, j, y, *p.c[j], *([""] * (4 - len(p.y)))])
        for a, b in [(0, 2), (-2, 2), (0, 1.5), (0, 3)]:
            t = limits(p.z, a, b)
            transfers.append([p.name, a, b, *t, *t * p.value, *t * native])
        if not shape:
            for rho in [-1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 0.99]:
                v = p.bounds(P95, rho)
                correlations.append([p.name, rho, *v, *v * limits(p.z)])
        for sample, results in fits.items():
            for k in FOCUS:
                point = results[k]
                actual = point.ratio(p.z)
                ratio = point.ratio()
                tests.append(
                    [
                        p.name,
                        sample,
                        k,
                        actual,
                        p.cost(actual),
                        ratio,
                        ratio / actual,
                        p.value * ratio / actual,
                        *(native * ratio / actual),
                    ]
                )
        print(f"{p.name:<14} {p.value:.6f} [{native[0]:.6f},{native[1]:.6f}]")
    write(
        args.out / "ratios.csv",
        "data z_low z_high covariance R lo1 hi1 lo95 hi95 target0to2_lo95 target0to2_hi95 projected_lo95 projected_hi95",
        rows,
    )
    write(args.out / "coordinates.csv", "data index y cov0 cov1 cov2 cov3", coordinates)
    write(
        args.out / "transport.csv",
        "data min_s max_s min_factor max_factor central_lo central_hi lo95 hi95",
        transfers,
    )
    write(
        args.out / "rho.csv", "data rho lo95 hi95 target_lo95 target_hi95", correlations
    )
    write(
        args.out / "points.csv",
        "data training model R_native chi2 R_target factor transported lo95 hi95",
        tests,
    )


if __name__ == "__main__":
    run(options())
