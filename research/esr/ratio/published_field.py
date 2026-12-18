"""Flat-GR completions for the two surviving ESR equations. No fitted potential."""

from types import SimpleNamespace

import numpy as np
from scipy.integrate import cumulative_trapezoid

from cluster_fit import table
from joint import Bench
from published_shapes import NAMES, caps
from quintic_field import wiggle_growth
from releases import MODELS, options, write
from tracers import wiggle_cov

# isort: split
from growth import BOSS, LRG, QSO, START, Background, quasar, solutions, stability, test


class Scalar(Background):
    def coefficients(self, N):
        t = -np.asarray(N)
        p = self.r.theta[1]
        if self.tag == "exponential":
            u = p * np.exp(t)
            y, d, e, g = p * np.expm1(t), -u, u, -u
        elif self.tag == "indexpower":
            u = p * t
            v = np.exp(u)
            y, d, e, g = t * v, -(1 + u) * v, p * (2 + u) * v, -(p**2) * (3 + u) * v
        else:
            raise ValueError("unknown completion")
        F = np.exp(y)
        F1, F2, F3 = F * d, F * (d * d + e), F * (d**3 + 3 * d * e + g)
        M = self.om * np.exp(3 * t)
        J = -F1 / 3 - M
        if np.min(J) <= 0 or np.min(F - M) <= 0:
            raise ValueError("positive density and canonical motion required")
        speed = np.sqrt(3 * J / F)
        frac = 0.5 * ((-F2 / 3 + 3 * M) / J - d)
        V = F + F1 / 6 - M / 2
        V1 = F1 + F2 / 6 + 1.5 * M
        V2 = F2 + F3 / 6 - 4.5 * M
        force = 3 * V1 / (speed * F)
        mass = 3 * (V2 - V1 * frac) / (speed**2 * F)
        if np.max(abs((frac + 3 + d / 2) * speed + force)) > 1e-8:
            raise ValueError("Klein-Gordon equation")
        return np.stack([F, M / F, -d / 2, speed, force, mass, V, J], axis=-1)


def fits(out):
    for r in table(out / "menu_refit.csv"):
        k = r["model"]
        if r["sample"] != "des_step" or k not in NAMES:
            continue
        fit = SimpleNamespace(
            model=MODELS[k],
            theta=np.array([r["h"], r["p1"]], float),
            amp=[float(r["amplitude"])],
        )
        if k == "lcdm":
            yield Background(k, fit, fit.theta[1])
        else:
            yield Scalar(k, fit, 0.25)


def run(b):
    obs = {k: b.study.lib.block(k) for k in (BOSS, LRG, QSO)}
    aux = wiggle_cov(b.args)
    fields, summary, tests, wiggle, response, modes = [], [], [], [], [], []
    N = np.linspace(START, 0.0, 8193)
    for bg in fits(b.args.out):
        d = bg.om
        coeff = bg.coefficients(N)
        phi = cumulative_trapezoid(coeff[:, 3], N, initial=0.0)
        F, _, _, _, _, mass, V, J = coeff.T
        rho = F - d * np.exp(-3 * N)
        w = J / rho - 1
        for j in range(0, len(N), 16):
            fields.append(
                [
                    bg.tag,
                    np.expm1(-N[j]),
                    phi[j],
                    *coeff[j],
                    rho[j],
                    J[j] - rho[j],
                    w[j],
                ]
            )
        summary.append(
            [
                bg.tag,
                d,
                *caps(bg.tag, bg.r.theta[1]),
                min(rho),
                min(J),
                min(V),
                phi[-1],
                min(w),
                max(w),
                min(mass),
                max(mass),
            ]
        )
        for k, initial, _, fs, _ in solutions(bg):
            if k == 0:
                norm = test(bg, fs, obs)
                tests.append([bg.tag, initial, *norm, *quasar(bg, fs, obs, norm)])
                wiggle.append(wiggle_growth(bg, initial, fs, norm, aux))
                if initial == 1.0:
                    smooth = fs
            elif initial == 1.0:
                modes.append([bg.tag, k, np.max(abs(fs / smooth - 1.0))])
        if bg.tag != "lcdm":
            for k in [0.001, 0.01]:
                a = stability(bg, k)
                ref = stability(bg, k, 16385, 1e-10)
                gap = max(abs(np.array(a[4::2]) / np.array(ref[4::2]) - 1))
                if gap > 1e-5:
                    raise ValueError("mode convergence")
                response.append([*ref, gap])
    for label, cols, rows in [
        (
            "field",
            "model z phi F fraction s velocity force mass2 V J rho pressure w",
            fields,
        ),
        (
            "matter",
            "model dust rho_cap x_rho Jcap x_J min_rho min_J min_V excursion w_min w_max mass2_min mass2_max",
            summary,
        ),
        (
            "growth",
            "model initial amplitude sigma boss boss_residual qso qso_residual lrg lrg_residual f_sigma8 shift observed conditional_sd normalization_sd pull",
            tests,
        ),
        (
            "wiggle",
            "model initial amp sigma fs044 fs060 fs073 geometry conditional joint with_amp integration_gap",
            wiggle,
        ),
        (
            "response",
            "model k negative_duration max_field end_field max_matter end_matter mesh_gap",
            response,
        ),
        ("modes", "model k max_change", modes),
    ]:
        write(b.args.out / ("published_" + label + ".csv"), cols, rows)


if __name__ == "__main__":
    run(Bench(options()))
