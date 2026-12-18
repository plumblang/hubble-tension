"""One specified completion. Fix the dust fraction by the matter-dominated limit."""

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.stats import chi2

from growth_intersection import CUTS, IDS, Z, design
from local_summary import candidates
from pair_refit import BEGIN, make
from pair_verify import points
from pv_data import DATA
from regular import amplitude, regular
from releases import Library, options, write
from shear_degeneracy import LCDM
from tracers import wiggle_cov

# isort: split
from growth import COORDS, Background, quasar, test
from histories import T, W

GRID = np.unique(np.r_[Z, COORDS, 2.81, [r[4] for r in DATA]])


def terms(w, b, u):
    # u=sqrt(a). The distance integral is regular at the upper redshift limit.
    u = np.asarray(u)
    S = w + (1 - w) * u**6
    v = u[..., None] + (1 - u[..., None]) * T
    q = np.asarray(w)[..., None]
    I = 2 * (1 - u) * np.sum(W / np.sqrt(q + (1 - q) * v**6), axis=-1)
    L = 1 + b * I
    return S * L**4, w * L**4 + (4 * b / 3) * u * np.sqrt(S) * L**3, I, L


def mass(w, b):
    d, _, _, _ = terms(w, b, 0)
    return d


def trajectory(w, b, d, begin=-44.0):
    def rhs(n, v):
        y, c, _, _ = terms(w, b, np.exp(n / 2))
        f = v[0]
        return np.array([1.5 * d / y - f * f - (2 - 1.5 * c / y) * f, f])

    sol = solve_ivp(
        rhs,
        (begin, 0.0),
        [1.0, 0.0],
        method="DOP853",
        rtol=2.0e-12,
        atol=1.0e-14,
        t_eval=-np.log1p(GRID[::-1]),
    )
    if not sol.success:
        raise ValueError(sol.message)
    f, q = sol.y[:, ::-1]
    D = np.exp(q - q[0])
    return np.column_stack([f, D, f * D])


def shapes(a):
    for _, key, _, t, A in points(a.out):
        if key.startswith("both_"):
            yield key[5:], t, A
    for law, s, k, t, A in candidates(a):
        if law == "continued" and k == "lcdm":
            yield s + "_lcdm", np.r_[t, 0.0], A


def interval(name, g, ray):
    a = g[:, :2] @ ray
    c = g[:, 2]
    m = -(c @ a) / (a @ a)
    r = CUTS[name] - (m * a + c) @ (m * a + c)
    h = np.sqrt(r / (a @ a)) if r >= 0 else np.nan
    return m, h


def reduce(a):
    lib = Library(a.std)
    obs = {k: lib.block(v) for k, v in IDS.items()}
    groups = {v: obs[k] for k, v in IDS.items()}
    wig = wiggle_cov(a)
    for side, t, A in shapes(a):
        _h, w, b = t
        d = mass(w, b)
        if b > 0:
            raise ValueError("wrong branch")
        field = make(np.r_[t, A], d)
        if b == 0.0:
            # The exact cosmological constant has no scalar kinetic term.
            field.r.model = LCDM
            field.r.theta = t[:2]
            field = Background("dust", field.r, w)
        now, M, blocks = design(field, obs, wig, start=BEGIN)
        path = trajectory(w, b, d)
        if b == 0:
            D0 = regular(w, 0)[0]
            compare = np.array([regular(w, z) for z in GRID]) / D0
            if np.max(abs(compare - path[:, 1:])) > 1.0e-9:
                raise ValueError("LCDM")
        f = path[-1, 0]
        ray = np.array([1.0, f])
        ray /= now @ ray
        err = max(abs(M @ ray - path[np.searchsorted(GRID, Z), 2]))
        diff = np.max(abs(trajectory(w, b, d, -32) - path))
        if max(err, diff) > 1.0e-8:
            raise ValueError("initial solution")
        vel = path[np.searchsorted(GRID, COORDS), 2]
        norm = test(field, vel, groups)
        q = quasar(field, vel, groups, norm)
        v = blocks["boss"]
        u = v[:, :2] @ ray
        if abs(-(u @ v[:, 2]) / (u @ u) - norm[0]) > 1.0e-8:
            raise ValueError("BOSS scale")

        def i(t, w=w):
            return 2 / np.sqrt(w + (1 - w) * t**6)

        I = quad(i, 0.0, 1.0, epsabs=1.0e-13, epsrel=1.0e-13)[0]
        L = 1 + b * I
        if abs(w * L**4 - d) > 1.0e-12:
            raise ValueError("dust fraction")
        age = quad(
            lambda u, b=b: i(u) * u * u / (1 + b * quad(i, u, 1.0)[0]) ** 2, 0.0, 1.0
        )[0]
        yield side, t, A, d, I, L, age, err, diff, path, norm, q, ray, blocks


def run(a):
    rows, scores, survey, pv, traces, limits = [], [], [], [], [], []
    for s, t, A, d, I, L, age, err, diff, path, norm, q, ray, blocks in reduce(a):
        h, w, b = t
        sigma, se = norm[:2]
        for z, (f, D, G) in zip(GRID, path, strict=True):
            traces.append([s, z, f, D, G, sigma * G, se * G])
        y, c, _, _ = terms(w, b, 1 / np.sqrt(3.81))
        rows.append(
            [
                s,
                h,
                w,
                b,
                A,
                I,
                L,
                d,
                d / y,
                c - d,
                age,
                path[-1, 0],
                err,
                diff,
                sigma,
                se,
                *q,
            ]
        )
        for name, _, _, _, z, point, lower, upper, extra, *_ in DATA:
            G = path[np.searchsorted(GRID, z), 2]
            e = sigma * G - point
            sd = upper if e >= 0 else lower
            pull = e / np.hypot(sd, se * G)
            pv.append(
                [
                    s,
                    name,
                    z,
                    point,
                    sigma * G,
                    se * G,
                    pull,
                    max(0, abs(e) - extra) / (sd + se * G),
                ]
            )
        for name, g in blocks.items():
            m, r = interval(name, g, ray)
            v = g[:, :2] @ ray
            j = g[:, 2]
            best = -j @ v / (v @ v)
            a0 = np.linalg.norm(j + sigma * v) ** 2
            delta = sigma - best
            new = np.linalg.norm(j + best * v) ** 2 + delta**2 / (se**2 + 1 / (v @ v))
            if name in IDS and abs(a0 - norm[2 + 2 * list(IDS).index(name)]) > 1.0e-8:
                raise ValueError("test mismatch")
            if name == "qso" and abs(new - (norm[4] - norm[5]) - q[-1] ** 2) > 1.0e-8:
                raise ValueError("QSO conditioning")
            scores.append(
                [
                    s,
                    name,
                    m - r,
                    m + r,
                    a0,
                    CUTS[name],
                    int(a0 <= CUTS[name]),
                    "" if name == "boss" else new,
                ]
            )
        for mode in ("nominal", "wide", "omit_said", "omit_qso"):
            use = {k: v for k, v in blocks.items() if mode != "omit_" + k}
            cuts = (
                CUTS
                if mode != "wide"
                else {k: chi2.isf(0.0027 / 6, len(v)) for k, v in use.items()}
            )
            result = amplitude(use, ray, cuts)
            limits.append([s, mode, *result])
        survey.append([s, *norm])
        print(s, "d", d, "QSO", q[-1], "interval", limits[-4][2:], flush=True)
    for key, header, data in [
        (
            "limit",
            "h omega b scale I_infty L_infty dust mu281 kinetic281 H0_age initial integration_gap start_gap sigma8 sigma_error qso_prediction conditional_shift qso_measured conditional_sd amplitude_sd pull",
            rows,
        ),
        ("growth", "z f D G predicted calibration_sd", traces),
        ("panels", "data low high boss_cost cut within predictive_cost", scores),
        ("shared", "rule result low high lower_test upper_test", limits),
        ("velocity", "data z observed predicted calibration_sd pull widest", pv),
        (
            "fit",
            "sigma8 error boss boss_residual qso qso_residual lrg lrg_residual",
            survey,
        ),
    ]:
        write(a.out / f"matter_{key}.csv", "history " + header, data)


if __name__ == "__main__":
    run(options())
