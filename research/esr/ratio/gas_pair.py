"""Remove the distance between two same-cluster likelihoods. No independent stacking."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr
from scipy.stats import norm

from gas_data import Pressure, pressure
from gas_fraction import histories, observables
from gas_names import Match, match
from gas_wan import Mixture, quadrature
from releases import MODELS, options, write

TREATMENTS = ("numeric", "swaps", "printed", "omit", "ir_cut", "same_z")
FRACTION = 0.043
PRESSURE = 0.13
BASE = (0.39, 0.09, 0.0, 0.0, 0.0)
SENSITIVITY = {
    "reference": BASE,
    "cold": (0.39, -0.04, 0.0, 0.0, 0.0),
    "hot": (0.39, 0.22, 0.0, 0.0, 0.0),
    "shallow": (0.366, 0.09, 0.0, 0.0, 0.0),
    "steep": (0.414, 0.09, 0.0, 0.0, 0.0),
    "both_rise": (0.39, 0.09, 0.05, 0.05, 0.0),
    "both_fall": (0.39, 0.09, -0.05, -0.05, 0.0),
    "mass_rise": (0.39, 0.09, 0.0, 0.0, 0.06),
    "mass_fall": (0.39, 0.09, 0.0, 0.0, -0.06),
}


@dataclass
class Pairs:
    z: np.ndarray
    ztab: np.ndarray
    hr: np.ndarray
    dr: np.ndarray
    dw: np.ndarray
    obj: list
    swapped: np.ndarray
    p: Pressure
    m: Match

    def inputs(self, case):
        n = len(self.z)
        use = np.ones(n, bool)
        names = self.obj
        source = self.m.keys
        if case == "omit":
            use &= ~self.swapped
        elif case == "swaps":
            names = [self.m.assigned[k] for k in names]
        elif case == "printed":
            source = self.m.published
        elif case == "ir_cut":
            use &= np.array([k not in ("pks0745", "a478") for k in names])
        elif case == "same_z":
            use &= self.ztab == self.p.z
        elif case != "numeric":
            raise ValueError(case)
        x = np.array([source[k] for k in names])
        low = use & (self.p.z < 0.33)
        high = use & ~low
        if not low.any() or not high.any() or not np.all(x[:, 0] == self.ztab):
            raise ValueError(case)
        w = low / low.sum() - high / high.sum()
        return names, x, w

    def components(self, case, pars=BASE):
        names, x, w = self.inputs(case)
        eta, bt, u, k, b = pars
        e = eta - 1.065 * b
        if e <= 0:
            raise ValueError("zero or negative H response")
        K = 3 - 2 * b - 2 * e
        f = x[:, 1]
        rf = (
            np.log(f)
            - b * np.log(x[:, 3] / 3)
            - np.log1p(u * self.z)
            - np.log1p(k * self.z)
        )
        rp = (
            np.log(self.p.measurement)
            - 0.5 * np.log(self.dw / self.dr)
            - np.log1p(self.p.alpha * bt)
        )
        rate = np.log(self.hr / 70) + (rf - K * rp) / e
        return names, x, w, rf, rp, rate, e, K


def pairs(a):
    m = match(a)
    p = pressure(a)
    if set(p.names) - set(m.keys):
        raise ValueError("unmatched pressure")
    order = [m.data.names.index(k) for k in p.names]
    z = m.data.z[order]
    ztab = np.array([m.keys[k][0] for k in p.names])
    if not np.all(abs(z - p.z) < 0.0041):
        raise ValueError("redshift match")
    h, d = observables(MODELS["lcdm"], [70.0, 0.3], z)
    _, w = observables(MODELS["lcdm"], [70.0, 0.3], p.z)
    return Pairs(
        z, ztab, h, d, w, p.names, np.array([k in m.changed() for k in p.names]), p, m
    )


def quantiles(x, w, e, k, mix, rho, intrinsic, order):
    # Condition on each chi-square denominator. The two Gaussian
    # numerators have correlation rho. Scatter has its own correlation.
    if abs(rho) > 1 or abs(intrinsic) > 1 or abs(sum(w)) > 1e-12:
        raise ValueError("covariance or contrast")
    sg = x[:, 2] / x[:, 1]
    intrinsic_var = (FRACTION - k * PRESSURE) ** 2 + 2 * k * FRACTION * PRESSURE * (
        1 - intrinsic
    )
    a = w / e
    vmin = (a @ a) * intrinsic_var
    xmax = np.sqrt(70 / vmin)
    t, dt = quadrature(order, np.linspace(0, xmax, 9))
    phi = np.ones(t.size, complex)
    for i in np.flatnonzero(w):
        v = (
            (sg[i] - k * mix.sd[i]) ** 2
            + 2 * k * sg[i] * mix.sd[i] * (1 - rho)
            + intrinsic_var
        )
        s = a[i] * t[:, None]
        phi *= np.exp(-0.5 * s * s * v - 1j * s * k * mix.mean[i]) @ mix.w[i]

    def cdf(y):
        return 0.5 - (dt / t) @ np.imag(np.exp(-1j * t * y) * phi) / np.pi

    return np.array(
        [brentq(lambda y, p=p: cdf(y) - p, -6.0, 6.0) for p in (0.025, 0.5, 0.975)]
    )


def simulation(p, x, w, e, k, rho, intrinsic, seed=42379, n=131072):
    rng = np.random.default_rng(seed)
    error = np.zeros(n)
    for i in np.flatnonzero(w):
        r = np.sqrt(rng.chisquare(p.nu[i], n) / p.nu[i])
        t = rng.normal(size=n)
        f = rho * t + np.sqrt(1 - rho * rho) * rng.normal(size=n)
        v = rng.normal(size=n)
        u = intrinsic * v + np.sqrt(1 - intrinsic * intrinsic) * rng.normal(size=n)
        mp = p.loc[i] + p.scale[i] * (t + p.c[i]) / r + PRESSURE * v
        mg = f * x[i, 2] / x[i, 1] + FRACTION * u
        error += w[i] * (mg - k * mp) / e
    return np.quantile(error, [0.025, 0.5, 0.975])


def arbitrary(x, w, e, k, mix):
    # Bound each marginal separately. This needs no independence across
    # objects or between gas and pressure. The union spends 0.05 total.
    tail = 0.05 / (4 * np.count_nonzero(w))
    gas = norm.isf(tail) * np.hypot(x[:, 2] / x[:, 1], FRACTION)

    lo, hi = 0.0, 0.0
    for i in np.flatnonzero(w):

        def cdf(q, i=i):
            return mix.w[i] @ ndtr((q - mix.mean[i]) / np.hypot(mix.sd[i], PRESSURE))

        vals = []
        for sign in (-1, 1):
            u = tail if sign == -1 else 1 - tail
            h = brentq(lambda z, u=u, cdf=cdf: cdf(z) - u, -100.0, 100.0)
            vals.append(w[i] * (-sign * gas[i] - k * h) / e)
        lo += min(vals)
        hi += max(vals)
    return np.array([lo, hi])


def run(a):
    r = pairs(a)
    p = r.p
    m = Mixture(p, 24)
    alternate = Mixture(p, 32)
    members, point, noise, controls = [], [], [], []
    weights = {}
    for case in TREATMENTS:
        names, x, w, rf, rp, y, e, k = r.components(case)
        weights[case] = w
        for i, key in enumerate(p.names):
            members.append(
                [
                    case,
                    key,
                    names[i],
                    r.z[i],
                    p.z[i],
                    r.hr[i],
                    r.dr[i],
                    r.dw[i],
                    x[i, 1],
                    x[i, 2],
                    p.measurement[i],
                    p.alpha[i],
                    w[i],
                    rf[i],
                    rp[i],
                    y[i],
                    w[i] * y[i],
                ]
            )
        ell = w @ y
        for law, params in SENSITIVITY.items():
            yy, ee, kk = r.components(case, params)[5:]
            point.append(
                [
                    case,
                    law,
                    *params,
                    ee,
                    kk,
                    (w > 0).sum(),
                    (w < 0).sum(),
                    ell,
                    w @ yy,
                    np.exp(w @ yy),
                    np.exp(w @ np.log(r.hr)),
                ]
            )
        for rho, c in [
            (0.0, 0.0),
            (-1.0, -1.0),
            (1.0, 1.0),
            (-1.0, 0.0),
            (1.0, 0.0),
            (0.0, -1.0),
            (0.0, 1.0),
        ]:
            q = quantiles(x, w, e, k, m, rho, c, 20)
            alt = quantiles(x, w, e, k, alternate, rho, c, 32)
            diff = max(abs(q - alt))
            if diff > 0.00001:
                raise ValueError(("inversion", case, rho, c, diff, q, alt))
            estimates = np.exp(ell - q[::-1])
            noise.append([case, "paired", rho, c, np.exp(ell), *estimates, *q, diff])
            if case == "numeric" and rho == c:
                sim = simulation(p, x, w, e, k, rho, c)
                controls.append([case, rho, c, *q, *sim, max(abs(q - sim))])
        low, high = arbitrary(x, w, e, k, m)
        noise.append(
            [
                case,
                "any",
                "",
                "",
                np.exp(ell),
                np.exp(ell - high),
                "",
                np.exp(ell - low),
                low,
                "",
                high,
                "",
            ]
        )
    predictions = []
    for stage, sample, name, mod, t in histories(a):
        H, _ = observables(mod, t, r.z)
        predictions.append(
            [stage, sample, name, *[np.exp(w @ np.log(H)) for w in weights.values()]]
        )
    write(
        a.out / "gas_pairs.csv",
        "case key values_from z_g z_p H_ref D_g D_p f df pressure alpha weight U V log_H_up_to_constant term",
        members,
    )
    write(
        a.out / "gas_assumptions.csv",
        "case sensitivity eta temperature evolution calibration beta response power nlow nhigh original_log log_ratio ratio reference",
        point,
    )
    write(
        a.out / "gas_contrast.csv",
        "case errors rho intrinsic estimate lower center upper error025 error50 error975 precision",
        noise,
    )
    write(
        a.out / "gas_simulation.csv",
        "case rho intrinsic error025 error50 error975 sim025 sim50 sim975 max_gap",
        controls,
    )
    write(
        a.out / "gas_ratios.csv",
        "stage sample model " + " ".join(TREATMENTS),
        predictions,
    )
    print(len(predictions), "cluster ratio predictions")


if __name__ == "__main__":
    run(options())
