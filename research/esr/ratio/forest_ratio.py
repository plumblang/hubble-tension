"""A model-specific rate-ratio bound from anisotropy at a different redshift."""

from dataclasses import dataclass

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from direct import P95, fieller
from heritage import surveys
from releases import DH, DM, TARGET, Library, forest, options, pick, write

Z = 2.33
COMMON = 0.634377898
FLEX = 0.6521179459


def C(z):
    return (1 + np.asarray(z)) ** 3 - 1


def rate(omega, z=TARGET):
    l, h = C(z)
    return np.sqrt((1 + omega * l) / (1 + omega * h))


def omega(value, z=TARGET):
    l, h = C(z)
    return (1 - value**2) / (value**2 * h - l)


def aspect(w):
    return quad(
        lambda t: np.sqrt((1 + w * C(Z)) / (1 + w * C(t))),
        0,
        Z,
        epsabs=5e-13,
        epsrel=5e-13,
    )[0]


def invert(f):
    return brentq(lambda o: aspect(o) - f, 0, 1, xtol=5e-15)


@dataclass
class Reduction:
    name: str
    y: np.ndarray
    cov: np.ndarray
    worst: bool = False

    def bounds(self, z):
        if len(self.y) == 1:
            return self.y[0] + np.array([-1, 1]) * z * np.sqrt(self.cov[0, 0])
        return fieller(self.y, self.cov, z**2, rho=-1.0 if self.worst else None)

    def contrast(self, w):
        v = np.array([1, -aspect(w)]) if len(self.y) == 2 else np.ones(1)
        residual = v @ self.y if len(self.y) == 2 else self.y[0] - aspect(w)
        sigma = (
            (np.abs(v) @ np.sqrt(np.diag(self.cov)))
            if self.worst
            else np.sqrt(v @ self.cov @ v)
        )
        return residual / sigma


def cases(args):
    f = forest(args)
    for name in ("combined", "smooth"):
        g = f[name]
        yield Reduction(name, g.y, g.cov)
    for key, data in [
        ("dr1", surveys(args)[0]),
        ("dr2", Library(args.std).block("desi_dr2_bao")),
        ("full", f["full"]),
    ]:
        g = pick(data, (Z, DM), (Z, DH))
        yield Reduction(key, g.y, g.cov)
        yield Reduction(key + "_any", g.y, g.cov, True)


def run(args):
    curves, limits = [], []
    for d in cases(args):
        for name, z, R in [
            ("reference", TARGET, COMMON),
            ("quintic", TARGET, FLEX),
            ("narrow_mean", (0.706, 1.49), 13.029 / 19.45534918),
        ]:
            w = omega(R, z)
            curves.append([d.name, name, *z, R, w, aspect(w), d.contrast(w)])
        for label, k in [
            ("unit", 1),
            ("95", np.sqrt(P95)),
            ("three", 3),
            ("sensitivity", 4.2),
        ]:
            l, h = d.bounds(k)
            lower, upper = invert(l), invert(min(h, aspect(1.0)))
            lo, hi = rate(upper), rate(lower)
            limits.append(
                [
                    d.name,
                    label,
                    k,
                    l,
                    h,
                    lower,
                    upper,
                    lo,
                    hi,
                    rate(lower, (0.706, 1.490)),
                    max(0, (FLEX - hi) / k),
                ]
            )
    write(
        args.out / "forest_limits.csv",
        "data rule k F_lo F_hi omega_lo omega_hi R_lo R_hi near_hi sigma_if_quintic",
        limits,
    )
    write(
        args.out / "forest_required.csv",
        "data target z_low z_high R omega F deficit",
        curves,
    )


if __name__ == "__main__":
    run(options())
