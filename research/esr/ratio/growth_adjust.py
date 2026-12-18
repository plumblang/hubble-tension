"""Refit the five failed fixed growth points, keeping every earlier inequality."""

from functools import lru_cache
from types import SimpleNamespace

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

from accommodate import GUARD
from cluster_fit import table
from control_fit import Physical
from control_growth import Field
from growth_intersection import CUTS, IDS, PV, Z, cases, design
from high_fit import Extension
from high_forest import variants
from joint import Bench, check, ratio
from local_disks import hosts
from menu_refit import AllLimits
from releases import MODELS, Library, options, write
from reserve import NONE
from tracers import wiggle_cov
from window_recovery import observable, target

# isort: split
from disk_refit import CUT, cost
from growth import START, Background
from observations import C

T, W = np.polynomial.legendre.leggauss(48)
T, W = (1 + T) / 2, W / 2
FIDS = 147.78


def expansion(k, t, log):
    x3 = np.exp(3 * log)
    a = t[1]
    if k == "lcdm":
        return 1 - a + a * x3, 3 * a * x3, a
    if k == "fluid":
        v = a * np.exp(t[2] * log)
        return 1 - a + v, t[2] * v, 0.30
    if k == "cpl":
        w, b = t[2:4]
        v = (1 - a) * np.exp(3 * (1 + w + b) * log + 3 * b * np.expm1(-log))
        return a * x3 + v, 3 * a * x3 + v * 3 * (1 + w - b * np.expm1(-log)), a
    raise ValueError(k)


def evaluate(k, obs, wiggle, params, *, initial_time=START, background=expansion):
    # Simultaneous complex steps in the matter ODE for shape derivatives.
    rows = np.vstack([params, params + 1.0e-17j * np.eye(len(params))])
    t = rows[:, :-3].T
    A, f, amp = rows[:, -3:].T

    def rhs(n, vec):
        d, v = vec.reshape(2, -1)
        F, h, m = background(k, t, -n)
        return np.r_[v, 1.5 * m * np.exp(-3 * n) / F * d - (2 - h / (2 * F)) * v]

    sol = solve_ivp(
        rhs,
        (initial_time, 0),
        np.r_[np.ones_like(f), f],
        t_eval=-np.log1p(Z[::-1]),
        method="DOP853",
        rtol=2.0e-10,
        atol=2.0e-13,
    )
    if not sol.success:
        raise ValueError("integration")
    D, d = sol.y[:, ::-1].reshape(2, len(f), len(Z))
    growth = amp * d.T / D[:, 0]

    def rate(z):
        return 1 / np.sqrt(background(k, t, np.log1p(z[..., None]))[0])

    return observation_costs(obs, wiggle, A, growth, rate)


def observation_costs(obs, wiggle, A, growth, rate, local=PV["said"]):
    r = rate(Z)
    dist = np.einsum("i,jik->jk", W, rate(Z[:, None] * T)) * Z[:, None]
    values = {
        "bao.d_m_over_r_d": A * dist,
        "bao.d_h_over_r_d": A * r,
        "bao.boss_dm_scaled_mpc": A * dist * FIDS,
        "bao.boss_h_scaled_km_s_mpc": C / (FIDS * A * r),
        "growth.f_sigma8": growth,
    }
    stats = []
    for g in obs.values():
        pred = np.stack(
            [
                values[role][np.searchsorted(Z, z)]
                for z, role in zip(g.z, g.role, strict=True)
            ]
        )
        stats.append(np.sum((g.W @ (pred - g.y[:, None])) ** 2, axis=0))
    z, y, c = wiggle
    ids = np.searchsorted(Z, z)
    vec = np.vstack([dist[ids] / r[ids], growth[ids]]) - y[3:, None]
    stats.append(np.sum(vec * np.linalg.solve(c[3:, 3:], vec), axis=0))
    for z, y, sd in (PV["desi"], local):
        if z not in Z:
            raise ValueError("unknown growth redshift")
        stats.append(((growth[np.searchsorted(Z, z)] - y) / sd) ** 2)
    chi = np.stack(stats)
    return chi[:, 0].real, chi[:, 1:].imag / 1.0e-17


def initial(candidate):
    bg, prior = candidate
    return np.r_[
        bg.r.theta, bg.r.amp, float(prior["initial"]), float(prior["amplitude"])
    ]


def find(panel, box, k, obs, wiggle, start, fix, ref):
    m = MODELS[k]
    bounds = np.array(m.box()[:2])
    lo = np.r_[bounds[0], 0.01, 0.5, 0.001]
    hi = np.r_[bounds[1], 100.0, 1.5, 100.0]
    scale = np.r_[8.0, np.full(len(lo) - 4, 0.1), 1.0, 0.5, 0.25]
    pred = panel.predictor(m)
    fn = box.pool.at(m)
    cuts = np.array(list(CUTS.values()))

    @lru_cache(maxsize=1)
    def slack(key):
        x = np.frombuffer(key) * scale
        base, db = box.scores(x[:-2], fn)
        chi, J = evaluate(k, obs, wiggle, x)
        return np.r_[base, 1 - chi / cuts] - GUARD, np.vstack(
            [np.c_[db, np.zeros((len(base), 2))], -J / cuts[:, None]]
        ) * scale

    def objective(y):
        r, M = pred((y * scale)[:-3])
        return r @ r / 10, np.r_[r @ M, np.zeros(3)] * scale / 5

    cons = [
        {
            "type": "ineq",
            "fun": lambda v: slack(v.tobytes())[0],
            "jac": lambda v: slack(v.tobytes())[1],
        }
    ]
    if fix:
        cons.append(
            {
                "type": "eq",
                "fun": lambda v: v[1:-3] - start[1:-3] / scale[1:-3],
                "jac": lambda v: np.eye(len(v))[1:-3],
            }
        )
    if ref is not None:
        equality = target(m, ref, "same_ruler")
        cons.append(
            {
                "type": "eq",
                "fun": lambda v: equality((v * scale)[:-2])[0],
                "jac": lambda v: (
                    np.pad(equality((v * scale)[:-2])[1], ((0, 0), (0, 2))) * scale
                ),
            }
        )
    best = None
    trials = [("point", start)]
    if not fix:
        if k == "lcdm":
            trials.append(("lower", np.r_[start[0], 0.285, 30.0, 1.5, 0.74]))
        elif k == "fluid":
            trials.append(("nested", np.r_[start[0], 0.30, 3.0, 30.0, 1.5, 0.73]))
        else:
            trials.append(
                ("alternate", np.r_[start[0], 0.08, -0.84, 1.10, 29.6, 0.5, 1.55])
            )
    for label, t in trials:
        opt = minimize(
            objective,
            t / scale,
            jac=True,
            bounds=list(zip(lo / scale, hi / scale, strict=True)),
            method="SLSQP",
            constraints=cons,
            options={"maxiter": 140, "ftol": 1.0e-10},
        )
        x = np.clip(opt.x * scale, lo, hi)
        margin = slack((x / scale).tobytes())[0] + GUARD
        if min(margin) < GUARD / 2 or any(
            np.max(abs(c["fun"](x / scale))) > 5.0e-9 for c in cons[1:]
        ):
            continue
        r = panel.result(m, x[:-3])
        if best is None or r.chi < best[0].chi:
            box.confirm(m, x[:-2], margin[: -len(CUTS)])
            check(panel, r)
            chi = evaluate(k, obs, wiggle, x)[0]
            best = r, x, margin, label, chi
    return best


def run(b):
    a = b.args
    lib = Library(a.std)
    obs = {n: lib.block(key) for n, key in IDS.items()}
    wiggle = wiggle_cov(a)
    data = next(variants(a))
    base = AllLimits(b)
    disks = np.array([q for _, q in hosts(a)])
    seed = {(tag, s, k, l): bg for tag, s, k, l, bg in cases(a)}
    rows, detail = [], []
    for row in table(a.out / "growth_common.csv"):
        if row["choice"] != "all" or row["result"] != "conflict":
            continue
        key = tuple(row[j] for j in ["stage", "sample", "model", "law"])
        tag, s, k, law = key
        bg = seed[key]
        x = initial((bg, row))
        m = MODELS[k]
        panel = b.panel(s, NONE)
        old = panel.result(m, x[:-3])
        ref = None
        if tag == "window":
            q = seed["control", s, "lcdm", "dust"].r
            ref = observable(q.model, np.r_[q.theta, q.amp], 64)
        if k == "lcdm":
            box = Extension(base, data)
            box.use(m)
        else:
            box = Physical(base, data)
            box.select(m, 0.30 if k == "fluid" else 0.0)
        for level in ("scale", "shape"):
            out = find(panel, box, k, obs, wiggle, x, level == "scale", ref)
            if out is None:
                print(*key, level, "open", flush=True)
                rows.append([*key, level, "open", *([""] * 14)])
                continue
            f, v, g, label, chi = out
            t, A, ini, sig = v[:-3], *v[-3:]
            solution = SimpleNamespace(model=m, theta=t, amp=[A])
            check_bg = (Background if k == "lcdm" else Field)(
                law, solution, t[1] if k != "fluid" else 0.30
            )
            now, _y, blocks = design(check_bg, obs, wiggle)
            init = np.array([1.0, ini])
            u = np.r_[sig * init / (now @ init), 1.0]
            for i, (name, R) in enumerate(blocks.items()):
                cost2 = np.linalg.norm(R @ u) ** 2
                if abs(chi[i] - cost2) > 1.0e-5 or cost2 > CUTS[name]:
                    raise ValueError("inconsistent orbit")
                detail.append(
                    [*key, level, name, cost2, CUTS[name], abs(chi[i] - cost2)]
                )
            flow = cost(m, t, disks)
            err = "" if ref is None else max(abs(observable(m, v[:-2], 64) - ref))
            print(
                *key, level, round(f.chi - old.chi, 5), round(flow, 2), err, flush=True
            )
            rows.append(
                [
                    *key,
                    level,
                    label,
                    f.chi - old.chi,
                    f.offset,
                    ratio(m, t),
                    min(g),
                    flow,
                    "inside" if flow <= CUT else "conflict",
                    err,
                    *[format(d, ".17g") for d in (ini, sig, A, *t)],
                    *([""] * (4 - len(t))),
                ]
            )
    header = "stage sample model law freedom "
    cols = (
        header
        + "seed cost step R margin flow disks log_window initial sigma amplitude h p1 p2 p3"
    )
    if any(len(r) != len(cols.split()) for r in rows):
        raise ValueError("columns")
    write(a.out / "growth_adjust.csv", cols, rows)
    write(a.out / "growth_adjust_costs.csv", header + "data chi budget gap", detail)


if __name__ == "__main__":
    run(Bench(options()))
