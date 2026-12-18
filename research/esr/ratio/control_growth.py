"""Predict conditional velocities using late-time dynamics and one BOSS amplitude."""

from types import SimpleNamespace

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp

from cluster_fit import table
from joint import MAIN
from menu_summary import snapshot
from published_field import fits
from pv_data import DATA
from quintic_field import wiggle_growth
from releases import MODELS, Library, options, write
from tracers import wiggle_cov

# isort: split
from growth import BOSS, COORDS, LRG, QSO, START, Background, quasar, test
from observations import C
from physics import rates

ZAT = np.unique(np.r_[COORDS, [r[4] for r in DATA]])
SAMPLE = np.searchsorted(ZAT, COORDS)


class Field(Background):
    def derivatives(self, N, mass):
        _h, a, *q = self.r.theta
        if self.r.model.name == "fluid":
            n = q[0]
            u = a * np.exp(-n * N)
            F = 1 - a + u
            d1 = -n * u
            d2 = -n * d1
            d3 = -n * d2
        elif self.r.model.name == "cpl":
            w, v = q
            u = (1 - a) * np.exp(-3 * (1 + w + v) * N + 3 * v * np.expm1(N))
            F = mass + u
            t = 3 * v * np.exp(N)
            l = t - 3 * (1 + w + v)
            d1 = -3 * mass + u * l
            d2 = 9 * mass + u * (l * l + t)
            d3 = -27 * mass + u * (l**3 + 3 * l * t + t)
        else:
            raise ValueError("unspecified field")
        return F, d1, d2, d3

    def coefficients(self, N):
        N = np.asarray(N)
        mass = self.om * np.exp(-3 * N)
        F, d1, d2, d3 = self.derivatives(N, mass)
        J = -d1 / 3 - mass
        if np.min(J) <= 0 or np.min(F - mass) <= 0:
            raise ValueError("noncanonical")
        y = np.sqrt(3 * J / F)
        slope = -d1 / (2 * F)
        frac = 0.5 * ((-d2 / 3 + 3 * mass) / J - d1 / F)
        V = F + d1 / 6 - mass / 2
        V1 = d1 + d2 / 6 + 1.5 * mass
        V2 = d2 + d3 / 6 - 4.5 * mass
        force = 3 * V1 / (y * F)
        mu = 3 * (V2 - V1 * frac) / (F * y**2)
        if np.max(np.abs((frac + 3 - slope) * y + force)) > 1.0e-7:
            raise ValueError("field equation")
        return np.stack([F, mass / F, slope, y, force, mu, V, J], axis=-1)


def controls(out):
    for r in table(out / "control_fit.csv"):
        t = np.array([float(r[k]) for k in ["h", "p1", "p2", "p3"] if r[k]])
        yield r["law"], r["sample"], r["model"], t, float(r["amplitude"])


def histories(a):
    for case, s, k, t, A in snapshot(a):
        if case == "continued" and k == "lcdm":
            r = SimpleNamespace(model=MODELS[k], theta=t, amp=[A])
            yield s, k, "dust", Background(k, r, t[1])
    for tag, s, k, t, A in controls(a.out):
        d = t[1] if k == "cpl" else {"dust025": 0.25, "dust030": 0.30}[tag]
        yield (
            s,
            k,
            tag,
            Field(tag, SimpleNamespace(model=MODELS[k], theta=t, amp=[A]), d),
        )
    for bg in fits(a.out):
        if bg.tag != "lcdm":
            yield MAIN[1], bg.tag, "prior025", bg


def derivatives(bg, k=0.0, tol=1.0e-9):
    # Evaluate the background directly in the adaptive solver. No smoothing
    # across a sharp kinetic minimum. Same matter and field equations as
    # expansion/growth.py. Basis columns propagate D'=0 and D=0 separately.
    def ode(N, y):
        F, omega, s, velocity, force, mu = bg.coefficients(N)[:6]
        d, f, u, v = y.reshape(2, 4).T
        dm = 1.5 * omega * d - (2 - s) * f + 2 * velocity * v - force * u
        freq = mu + (k * C / 100) ** 2 * np.exp(-2 * N) / F
        du = velocity * f - (3 - s) * v - freq * u if k else np.zeros_like(u)
        return np.stack([f, dm, v, du], axis=1).ravel()

    sol = solve_ivp(
        ode,
        (START, 0.0),
        [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0],
        rtol=tol,
        atol=tol * 1.0e-3,
        t_eval=-np.log1p(ZAT[::-1]),
        method="DOP853",
    )
    if not sol.success:
        raise ValueError(sol.message)
    for ini in (0.5, 1.0, 1.5):
        D, F = (sol.y[:2] + ini * sol.y[4:6])[:, ::-1]
        if min(D) <= 0 or (not k and min(F) <= 0):
            raise ValueError("mode")
        yield ini, F / D[0]


def run(a, cases=histories, prefix="control", check_rates=rates):
    lib = Library(a.std)
    obs = {k: lib.block(k) for k in (BOSS, LRG, QSO)}
    wiggle = wiggle_cov(a)
    fields, surveys, velocities, perturb = [], [], [], []
    N = np.linspace(-np.log1p(2.81), 0.0, 10001)
    for s, k, law, bg in cases(a):
        print(s, k, law, flush=True)
        # The two original simple equations are tested only within 2.5.
        n = N if law != "prior025" else np.linspace(START, 0, 10001)
        c = bg.coefficients(n)
        y = check_rates(bg.r.model, bg.r.theta, np.expm1(-n))
        if (
            max(abs(y[:, 0] - c[:, 0] * np.exp(3 * n))) > 1.0e-9
            or max(abs(1.5 * y[:, 1] / y[:, 0] - c[:, 2])) > 1.0e-9
        ):
            raise ValueError("background")
        rho = c[:, 0] * (1 - c[:, 1])
        phi = cumulative_trapezoid(c[:, 3], n, initial=0.0)
        fields.append(
            [
                s,
                k,
                law,
                bg.om,
                phi[-1],
                min(rho),
                min(c[:, 7]),
                min(c[:, 6]),
                min(c[:, 5]),
                max(c[:, 5]),
                min(c[:, 7] / rho) - 1,
                max(c[:, 7] / rho) - 1,
            ]
        )
        smooth = dict(derivatives(bg))
        for ini, fs in smooth.items():
            norm = test(bg, fs[SAMPLE], obs)
            q = quasar(bg, fs[SAMPLE], obs, norm)
            w = wiggle_growth(bg, ini, fs[SAMPLE], norm, wiggle)
            surveys.append([s, k, law, ini, *norm, *q, *w[4:]])
            for name, _, _, _, z, point, lower, upper, extra, *_ in DATA:
                r = fs[np.searchsorted(ZAT, z)]
                v = norm[0] * r
                sd = norm[1] * r
                dev = v - point
                err = upper if dev >= 0 else lower
                reduced = max(0.0, abs(dev) - extra)
                velocities.append(
                    [
                        s,
                        k,
                        law,
                        ini,
                        name,
                        z,
                        v,
                        sd,
                        dev,
                        dev / np.hypot(sd, err),
                        reduced / np.hypot(sd, err),
                        reduced / (sd + err),
                    ]
                )
        if k == "lcdm" or law == "prior025":
            continue
        for mode in (0.01, 0.1):
            coarse = dict(derivatives(bg, mode, tol=3.0e-7))
            for ini, fs in derivatives(bg, mode, tol=1.0e-9):
                diff = np.max(abs(fs - coarse[ini]))
                if diff > 1.0e-5:
                    raise ValueError(("convergence", diff))
                ref = smooth[ini]
                perturb.append(
                    [
                        s,
                        k,
                        law,
                        ini,
                        mode,
                        diff,
                        np.max(abs(fs / ref - 1)),
                        fs[0] / ref[0] - 1,
                        fs[np.searchsorted(ZAT, 0.07)] / ref[np.searchsorted(ZAT, 0.07)]
                        - 1,
                    ]
                )
    for name, header, rows in [
        (
            "fields",
            "dust excursion min_rho min_J min_V min_mass2 max_mass2 min_w max_w",
            fields,
        ),
        (
            "growth",
            "initial amplitude sigma boss boss_residual qso qso_residual lrg lrg_residual f_sigma8 shift observed conditional_sd normalization_sd pull fs044 fs060 fs073 geometry conditional joint with_amp integration_gap",
            surveys,
        ),
        (
            "velocities",
            "initial data z predicted norm_sd delta nominal_pull shifted_abs widest_abs",
            velocities,
        ),
        ("response", "initial k error max_gap gap0 gap07", perturb),
    ]:
        if len(rows[0]) != 3 + len(header.split()):
            raise ValueError(name)
        write(a.out / f"{prefix}_{name}.csv", "sample model law " + header, rows)


if __name__ == "__main__":
    run(options())
