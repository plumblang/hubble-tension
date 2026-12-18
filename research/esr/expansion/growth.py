"""Conditional dust + canonical field completions on the late domain only."""

from dataclasses import dataclass
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import CubicSpline

from archive import runs
from observations import options, C, write
from render import powers
from physics import rates
from histories import ZMAX

COORDS = np.array([0.0, 0.38, 0.51, 0.61, 0.698, 1.48, 2.0, 2.5])
START = -np.log1p(ZMAX)
MODES = [0.001, 0.01, 0.02, 0.05, 0.1, 0.2]
BOSS = "boss_dr12_bao_rsd"
LRG = "eboss_lrg_dr16"
QSO = "eboss_dr16_qso_bao_rsd"
SHAPE = "desi_dr1_fs_lrg2"
BLOCKS = (BOSS, LRG, QSO, SHAPE)


@dataclass
class Background:
    tag: str
    r: object
    om: float

    def coefficients(self, N):
        # N=ln a, U=phi/M_Pl, V in rho_crit0, F=E^2. Derivatives wrt N.
        N = np.asarray(N)
        M = self.om * np.exp(-3 * N)
        m = self.r.model
        if m.name == "lcdm":
            F = M + 1 - self.om
            zero = np.zeros_like(F)
            return np.stack(
                [F, M / F, 1.5 * M / F, zero, zero, zero, 1 - self.om + zero, zero],
                axis=-1,
            )
        if m.p != 1 or m.n != 5:
            raise ValueError("the specified scalar uses p=1, degree five")
        q = np.polynomial.Polynomial(
            list(map(float, powers(m.coefficients(self.r.theta))))
        )
        u = 1.4 * (1 - np.exp(N))
        v = u - 1.4
        f = q(u)
        a = q.deriv()(u) * v / f
        b = q.deriv(2)(u) * v**2 / f + a
        c = q.deriv(3)(u) * v**3 / f + 3 * b - 2 * a
        d = -4 - 2 * a
        e = -2 * (b - a * a)
        g = -2 * (c - 3 * a * b + 2 * a**3)
        F = np.exp(-4 * N) / f**2
        F1 = d * F
        F2 = (d * d + e) * F
        F3 = (d**3 + 3 * d * e + g) * F
        K = -F1 / 3 - M
        if np.any(K <= 0):
            raise ValueError("noncanonical background")
        U1 = np.sqrt(3 * K / F)
        ratio = 0.5 * ((-F2 / 3 + 3 * M) / K - d)
        V = F + F1 / 6 - M / 2
        V1 = F1 + F2 / 6 + 1.5 * M
        V2 = F2 + F3 / 6 - 4.5 * M
        force = 3 * V1 / (U1 * F)
        mass = 3 * (V2 - V1 * ratio) / (U1**2 * F)
        if np.max(np.abs((ratio + 3 + d / 2) * U1 + force)) > 1e-8:
            raise ValueError("Klein-Gordon background equation")
        return np.stack([F, M / F, -d / 2, U1, force, mass, V, K], axis=-1)


def solutions(bg, count=4097, tolerance=2e-9):
    N = np.linspace(START, 0, count)
    coef = bg.coefficients(N)
    numeric = rates(bg.r.model, bg.r.theta, np.clip(np.expm1(-N), 0, 2.5))
    if not np.allclose(
        coef[:, 0], numeric[:, 0] * np.exp(-3 * N), rtol=1e-10
    ) or not np.allclose(coef[:, 2], 1.5 * numeric[:, 1] / numeric[:, 0], rtol=1e-10):
        raise ValueError("inconsistent background")
    grid = CubicSpline(N, coef)
    zi = -np.log1p(COORDS[::-1])
    start = np.array([1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0])
    modes = [0.0] if bg.tag == "lcdm" else [0.0, *MODES]
    for k in modes:

        def ode(n, y):
            F, omega, s, velocity, force, m2, _, _ = grid(n)
            # Synchronous gauge comoving with dust. Evolve two independent
            # matter solutions from a fixed zero scalar displacement and speed.
            d, f, u, w = y.reshape(2, 4).T
            mass2 = (k * C / 100) ** 2 * np.exp(-2 * n) / F + m2
            dm = 1.5 * omega * d - (2 - s) * f + 2 * velocity * w - force * u
            field = velocity * f - (3 - s) * w - mass2 * u if k else np.zeros_like(u)
            return np.stack([f, dm, w, field], axis=1).ravel()

        sol = solve_ivp(
            ode,
            (START, 0.0),
            start,
            rtol=tolerance,
            atol=tolerance * 1e-3,
            method="DOP853",
            t_eval=zi,
        )
        if not sol.success:
            raise ValueError(sol.message)
        for initial in (0.5, 1.0, 1.5):
            d, f, u, w = (sol.y[:4] + initial * sol.y[4:])[:, ::-1]
            if k == 0 and (np.min(d) <= 0 or np.min(f) <= 0):
                raise ValueError("smooth reference branch")
            if abs(d[0]) < 1e-6:
                raise ValueError("singular mode normalization")
            yield k, initial, d / d[0], f / d[0], u / d[0]


def cases(points):
    lookup = {p.tag: p.result for p in points}
    lcdm = lookup["des_lcdm"]
    return [
        Background("lcdm", lcdm, lcdm.theta[1]),
        Background("scalar025", lookup["des_b4_05_12345"], 0.25),
        Background("scalar030", lookup["restricted"], 0.30),
    ]


def vector(r, block):
    t, d = r.model.evaluate(block.z, r.theta)
    A = r.amp[0]
    coords = {
        "bao.d_m_over_r_d": d * A,
        "bao.d_h_over_r_d": t * A,
        "bao.boss_dm_scaled_mpc": d * A * 147.78,
        "bao.boss_h_scaled_km_s_mpc": C / (147.78 * t * A),
        "bao.d_v_over_r_d": np.cbrt(block.z * d * d * t) * A,
        "bao.d_h_over_d_m": t / d,
    }
    labels = block.role
    if not all(role in coords or role.startswith("growth.") for role in labels):
        raise ValueError(labels)
    return np.array(
        [coords[role][i] if role in coords else 0 for i, role in enumerate(labels)]
    )


def cost(b, x):
    return np.linalg.norm(b.W @ (x - b.y)) ** 2


def test(bg, fs, blocks):
    # Train sigma8(0) on BOSS. No shape or amplitude fitting on the QSO vector.
    # Geometry is already frozen at the primary DES fit, including A.
    def pred(name):
        b = blocks[name]
        if any((b.role != "growth.f_sigma8") & ~np.char.startswith(b.role, "bao.")):
            raise ValueError(name)
        return (
            b,
            vector(bg.r, b),
            np.array(
                [
                    fs[list(COORDS).index(z)] if k == "growth.f_sigma8" else 0.0
                    for z, k in zip(b.z, b.role, strict=True)
                ]
            ),
        )

    b, x, g = pred(BOSS)
    observed = b.W @ (b.y - x)
    direction = b.W @ g
    amplitude = (direction @ observed) / (direction @ direction)
    if amplitude <= 0:
        raise ValueError("normalization")
    result = [amplitude, 1 / np.linalg.norm(direction)]
    for name in (BOSS, QSO, LRG):
        b, x, g = pred(name)
        stat = cost(b, x + amplitude * g)
        mask = g == 0
        geometric = cost(b.subset(mask), x[mask])
        result.extend([stat, stat - geometric])
    return result


def quasar(bg, f, blocks, tested):
    # Conditional on the measured geometry, the innovation in the last
    # coordinate has mean shifted by C_fg C_gg^-1 (y_g - pred_g).
    b = blocks[QSO]
    if list(b.role) != ["bao.d_m_over_r_d", "bao.d_h_over_r_d", "growth.f_sigma8"]:
        raise ValueError("QSO axes")
    x = vector(bg.r, b)
    w = np.linalg.solve(b.cov[:2, :2], b.cov[:2, 2])
    shift = w @ (b.y[:2] - x[:2])
    var = b.cov[2, 2] - w @ b.cov[:2, 2]
    alpha, sd = tested[:2]
    fz = f[list(COORDS).index(1.48)]
    raw = alpha * fz
    diff = raw + shift - b.y[2]
    if abs(diff**2 / var - tested[5]) > 1e-7:
        raise ValueError("conditional growth likelihood")
    # This assumes no BOSS-QSO cross covariance. No geometry or initial-mode
    # uncertainty included. Never use the LRG vector in the normalization.
    total = var + (sd * fz) ** 2
    return [raw, shift, b.y[2], np.sqrt(var), sd * fz, diff / np.sqrt(total)]


def stability(bg, k=0.01, count=8193, tol=1e-9):
    # Linear homogeneous field modes at fixed initial dust solution. Report
    # the response per unit input. No prior on the actual fluctuation amplitude.
    N = np.linspace(START, 0, count)
    B = bg.coefficients(N)
    grid = CubicSpline(N, B)
    frequency = (k * C / 100) ** 2 * np.exp(-2 * N) / B[:, 0] + B[:, 5]
    dt = N[1] - N[0]

    def ode(n, y):
        F, omega, s, velocity, force, m2, _, _ = grid(n)
        d, f, u, w = y.reshape(2, 4).T
        nu = (k * C / 100) ** 2 * np.exp(-2 * n) / F + m2
        dm = 1.5 * omega * d - (2 - s) * f + 2 * velocity * w - force * u
        du = velocity * f - (3 - s) * w - nu * u
        return np.stack([f, dm, w, du], axis=1).ravel()

    initial_scale = np.sqrt(abs(frequency[0]))
    modes = [0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, initial_scale]
    sol = solve_ivp(
        ode, (START, 0.0), modes, rtol=tol, atol=tol * 1e-2, method="DOP853", t_eval=N
    )
    if not sol.success:
        raise ValueError(sol.message)
    onset = np.nonzero(frequency < 0)[0]
    width = dt * len(onset)
    field = np.hypot(sol.y[2], sol.y[6])
    matter = np.hypot(sol.y[1], sol.y[5])
    return [bg.tag, k, width, max(field), field[-1], max(matter), matter[-1]]


def main():
    from search import Study

    a = options()
    study = Study(a)
    points = runs(study)
    blocks = {k: study.lib.block(k) for k in BLOCKS}
    geometry = []
    perturbations = []
    fields = []
    checks = []
    trials = []
    qso = []
    sensitivity = []
    for p in points:
        if p.group not in ("des", "des_step", "pp", "restricted"):
            continue
        for name, b in blocks.items():
            use = np.char.startswith(b.role, "bao.")
            x = vector(p.result, b)
            geometry.append(
                [
                    p.tag,
                    name,
                    sum(use),
                    cost(b.subset(use), x[use]),
                    "|".join(f"{v:.10g}" for v in x[use]),
                ]
            )
    for bg in cases(points):
        N = np.linspace(START, 0, 8193)
        arr = bg.coefficients(N)
        field = cumulative_trapezoid(arr[:, 3], N, initial=0.0)
        mass2 = arr[:, 5]
        z = np.expm1(-N)
        for i in range(0, len(z), 16):
            fields.append(
                [
                    bg.tag,
                    bg.om,
                    z[i],
                    field[i],
                    arr[i, 6],
                    arr[i, 7],
                    arr[i, 4],
                    mass2[i],
                ]
            )
        table = {}
        for k, initial, d, f, u in solutions(bg):
            table[k, initial] = f
            for i, x in enumerate(COORDS):
                perturbations.append(
                    [
                        bg.tag,
                        k,
                        initial,
                        x,
                        d[i],
                        f[i],
                        u[i],
                        f[i] / table[0.0, initial][i] - 1,
                    ]
                )
            if k == 0.0:
                result = test(bg, f, blocks)
                trials.append([bg.tag, initial, *result])
                qso.append([bg.tag, initial, *quasar(bg, f, blocks, result)])
        for k, initial, d, f, u in solutions(bg, 8193, 2e-10):
            if initial != 1.0:
                continue
            dev = max(abs(f / table[k, initial] - 1))
            if dev > 5e-6:
                raise ValueError(("perturbation integration", bg.tag, k, dev))
            q = (k * C / 100) ** 2 * np.exp(-2 * N) / arr[:, 0]
            changes = max(abs(table[k, initial] / table[0.0, initial] - 1))
            checks.append(
                [
                    bg.tag,
                    k,
                    z[mass2.argmin()],
                    min(mass2),
                    max(mass2),
                    min(q + mass2),
                    changes,
                    dev,
                ]
            )
        if bg.tag != "lcdm":
            for k in [0.001, 0.01, 0.02, 0.05, 0.1]:
                fast = stability(bg, k)
                slow = stability(bg, k, 16385, 1e-10)
                change = max(abs(np.array(fast[4::2]) / np.array(slow[4::2]) - 1))
                if change > 1e-5:
                    raise ValueError("long-mode response")
                sensitivity.append([*slow, change])
        print(bg.tag, checks[-1], flush=True)
    write(a.out / "marginal_geometry.csv", "tag sample n chi2 predictions", geometry)
    write(
        a.out / "growth.csv",
        "completion k_h_Mpc initial_f z D Dprime delta_phi relative_change",
        perturbations,
    )
    write(a.out / "field.csv", "completion omega z phi V enthalpy force m2_H2", fields)
    write(
        a.out / "perturbations.csv",
        "completion k_h_Mpc z_most_negative min_m2_H2 max_m2_H2 min_frequency2_H2 vs_smooth convergence",
        checks,
    )
    write(
        a.out / "quasar.csv",
        "completion initial_f predicted shift measured conditional_sd normalization_sd pull",
        qso,
    )
    write(
        a.out / "mode_response.csv",
        "completion k_h_Mpc negative_duration_ln_a max_field final_field max_dust_derivative final_dust_derivative convergence",
        sensitivity,
    )
    write(
        a.out / "growth_checks.csv",
        "completion initial_f s8 sigma_s8 boss_total boss_growth qso_total qso_growth lrg_total lrg_growth",
        trials,
    )


if __name__ == "__main__":
    main()
