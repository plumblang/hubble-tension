"""Mantz release X-ray likelihood without a baryon prior or lensing calibration."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize

from checks import points
from cluster_fit import table
from gas_data import MP, MU, PIVOT, RHO, G, gas
from joint import MAIN, ratio
from local_summary import candidates
from menu_verify import points as accommodated
from pair_verify import points as lens
from releases import MODELS, options, write
from reserve import NONE
from shear_degeneracy import Orbit

# isort: split
from observations import C

CENTER = np.array([0.39, 1.065, 0.0, 0.0, 0.0, 0.043])
SHAPES = {
    "reference": [70.0, 0.3, 0.0],
    "other": [72.0, 0.42, -0.055],
    "extreme": [63.0, 0.15, 0.21],
}
CHECKS = [
    (0.848, 0.0, 0.043, 0.39, 1.065, 0.0, 0.16, 0.95, 0.0),
    (0.81, 0.05, 0.09, 0.375, 1.048, -0.24, 0.13, 1.05, -0.03),
    (0.79, -0.05, 0.0, 0.432, 1.118, 0.15, 0.17, 0.84, 0.04),
]


def histories(a):
    for sample in MAIN:
        for k, r in points(a.out, sample, NONE).items():
            yield "no_ruler", sample, k, MODELS[k], r.theta
    for law, s, k, t, _ in accommodated(a.out):
        yield law, s, k, MODELS[k], t
    for law, s, k, t, _ in candidates(a):
        if law != "menu":
            yield law, s, k, MODELS[k], t
    for _, key, _, t, _ in lens(a.out):
        yield "transformed", key, "mapped", Orbit, t
    for r in table(a.out / "matter_refit.csv"):
        key = "_".join(r[k] for k in ("law", "branch", "metric"))
        t = np.array([float(r[k]) for k in ("h", "omega", "b")])
        yield "matter", key, "mapped", Orbit, t


def observables(m, t, z):
    v, D = m.evaluate(z, t)
    return t[0] / v, C * D / (t[0] * (1 + z))


def reference(g, H, D, q):
    U, u, s, eta, eta_m, slope, baryon, K, k = q
    total, conv = g.conversion(D)
    density = RHO * H**2
    ratio = D**2 * G * MP * MU * density / (g.distance**2 * g.reference)
    F = U * (1 + u * g.z) * baryon * ratio ** (0.5 * eta)
    P = (
        np.maximum(F, 0.001)
        * K
        * (1 + k * g.z)
        * conv
        * (g.mass / (total * PIVOT * ratio ** (0.5 * eta_m))) ** slope
    )
    var = s * s + g.err**2 + (slope * g.merr) ** 2 - 2 * slope * g.cor * g.err * g.merr
    return P, np.log(P / g.fraction) ** 2 / var + np.log(var)


def controls(a, g):
    result = []
    for name, t in SHAPES.items():
        H, D = observables(Orbit, t, g.z)
        B = Model(g, H, D)
        for j, q in enumerate(CHECKS):
            F, L = reference(g, H, D, q)
            U, u, s, eta, eta_m, slope, baryon, K, k = q
            b = np.log(U * K * baryon)
            x = np.array([eta, eta_m, slope, u, k, s])
            raw = B.log_residual(x) + b
            var = B.variance(x)
            if (
                max(abs(np.exp(raw) * g.fraction - F) / F) > 1e-11
                or max(abs(raw**2 / var + np.log(var) - L)) > 1e-9
            ):
                raise ValueError("release algebra")
            result.extend(
                [name, j, key, *[format(v, ".17g") for v in row]]
                for key, row in zip(g.names, zip(H, D, F, L, strict=True), strict=True)
            )
    write(
        a.out / "gas_control.csv",
        "shape nuisance key H D angular_prediction minus2logL",
        result,
    )


@dataclass
class Fit:
    cost: float
    chi: float
    scale: float
    x: np.ndarray
    score: float


class Model:
    def __init__(self, g, H, D):
        self.g = g
        total, conv = g.conversion(D)
        self.logmass = np.log(g.mass / (total * PIVOT))
        self.angle = np.log(
            D / g.distance * H * np.sqrt(G * MP * MU * RHO / g.reference)
        )
        self.base = np.log(conv / g.fraction)

    def log_residual(self, x):
        eta, M, b, u, k, _ = x
        z = self.g.z
        return (
            self.base
            + (eta - M * b) * self.angle
            + b * self.logmass
            + np.log1p(u * z)
            + np.log1p(k * z)
        )

    def variance(self, x):
        g = self.g
        b, s = x[2], x[-1]
        return s * s + g.err**2 + (b * g.merr) ** 2 - 2 * b * g.err * g.merr * g.cor

    def evaluate(self, x, *, squared=False):
        g = self.g
        eta, M, b, u, k, s = x
        z = g.z
        y, v = self.log_residual(x), self.variance(x)
        w = 1 / v
        c = -(w @ y) / w.sum()
        r = y + c
        parts = w * r * r
        penalty = ((eta - 0.39) / 0.024) ** 2 + ((M - 1.065) / 0.016) ** 2
        total = parts.sum() + np.log(v).sum() + penalty
        bias, spread = 2 * w * r, w * (1 - parts)
        de = self.angle @ bias
        gradient = np.array(
            [
                de + 2 * (eta - 0.39) / 0.024**2,
                -b * de + 2 * (M - 1.065) / 0.016**2,
                (self.logmass - M * self.angle) @ bias
                + 2 * (b * g.merr**2 - g.err * g.merr * g.cor) @ spread,
                (z / (1 + u * z)) @ bias,
                (z / (1 + k * z)) @ bias,
                spread.sum() if squared else 2 * s * spread.sum(),
            ]
        )
        return Fit(total, parts.sum(), np.exp(c), x, penalty), gradient

    def profile(self, mode):
        if mode == "fixed":
            return self.evaluate(CENTER)[0]
        bounds = np.array(
            [
                [0.0, 0.9],
                [0.0, 2.0],
                [-1.0, 1.0],
                [-0.05, 0.05],
                [-0.05, 0.05],
                [0.0, 0.25],
            ]
        )
        if mode == "constant":
            bounds[3:5] = 0.0
        elif mode != "flex":
            raise ValueError(mode)
        scale = np.array([0.024, 0.016, 0.06, 0.05, 0.05, 0.0016])

        origin = CENTER.copy()
        origin[-1] **= 2
        lo, hi = (bounds.T - origin) / scale

        def physical(x):
            z = x * scale + origin
            z[-1] = np.sqrt(max(0, z[-1]))
            return z

        def objective(x):
            q, d = self.evaluate(physical(x), squared=True)
            return q.cost, d * scale

        def norm(x):
            grad = objective(x)[1]
            return np.max(abs(x - np.clip(x - grad, lo, hi)))

        starts = [CENTER]
        if mode == "flex":
            starts.append(CENTER + np.array([0.0, 0.0, 0.0, 0.05, -0.05, 0.0]))
        best = None
        for start in starts:
            result = minimize(
                objective,
                (start - CENTER) / scale,
                jac=True,
                bounds=list(zip(lo, hi, strict=True)),
                method="L-BFGS-B",
                options={"ftol": 1e-13, "gtol": 1e-8, "maxls": 35},
            )
            if not result.success or norm(result.x) > 2.0e-4:
                result = minimize(
                    objective,
                    result.x,
                    jac=True,
                    bounds=list(zip(lo, hi, strict=True)),
                    method="SLSQP",
                    options={"ftol": 1.0e-13, "maxiter": 200},
                )
                if not result.success:
                    raise ValueError(result.message)
            if norm(result.x) > 2.0e-4:
                raise ValueError(("stationarity", norm(result.x), result.x))
            f = self.evaluate(physical(result.x))[0]
            if best is None or f.cost < best.cost:
                best = f
        return best


def run(a):
    g = gas(a)
    controls(a, g)
    refs = {}
    rows = []
    for law, s, k, m, t in histories(a):
        model = Model(g, *observables(m, t, g.z))
        for mode in ("fixed", "constant", "flex"):
            try:
                f = model.profile(mode)
            except ValueError as exc:
                raise ValueError((law, s, k, mode)) from exc
            rows.append(
                [
                    law,
                    s,
                    k,
                    mode,
                    ratio(m, t),
                    t[0],
                    f.chi,
                    f.cost,
                    f.score,
                    f.scale,
                    *f.x,
                ]
            )
            if k == "lcdm":
                refs[law, s, mode] = f.cost
    for r in rows:
        law, s, _, mode = r[:4]
        ref = (
            (law, s, mode)
            if (law, s, mode) in refs
            else ("continued", "des_step", mode)
        )
        r.extend([ref[0], ref[1], r[7] - refs[ref]])
    write(
        a.out / "gas_scan.csv",
        "stage sample model mode R h chi cost penalty amplitude eta eta_mass mass depletion calibration scatter ref_stage ref_sample delta",
        rows,
    )
    print(len(rows), "restricted profiles", flush=True)


if __name__ == "__main__":
    run(options())
