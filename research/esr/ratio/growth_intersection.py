"""Minimax consistency of six overlapping reductions with one growth normalization."""

from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.stats import chi2

from cluster_fit import table
from control_growth import histories
from pv_data import DATA
from releases import Library, options, write
from tracers import wiggle_cov
from window_growth import histories as future

# isort: split
from growth import BOSS, LRG, QSO, START, vector

IDS = {"boss": BOSS, "qso": QSO, "lrg": LRG}
CUTS = {
    "boss": 16.919,
    "qso": 7.815,
    "lrg": 7.815,
    "wiggle": 12.592,
    "desi": 3.841,
    "said": 3.841,
}
PV = {r[0]: r[4:7] for r in DATA if r[0] in ("desi", "said")}
Z = np.array([0.0, 0.035, 0.07, 0.38, 0.44, 0.51, 0.60, 0.61, 0.698, 0.73, 1.48])


def modes(bg, start=START):
    # D and D'=dD/dln(a). The ratio of initial components is free.
    # For a smooth positive dust density a nonnegative initial pair cannot
    # give a negative D or D' on the forward interval.
    def rhs(n, y):
        _, om, s = bg.coefficients(n)[:3]
        d, v = y.reshape(2, 2)
        return np.r_[v, 1.5 * om * d - (2 - s) * v]

    sol = solve_ivp(
        rhs,
        (start, 0),
        [1.0, 0.0, 0.0, 1.0],
        rtol=1.0e-11,
        atol=1.0e-13,
        method="DOP853",
        t_eval=-np.log1p(Z[::-1]),
    )
    if not sol.success or np.min(sol.y) <= 0:
        raise ValueError("fundamental matrix")
    vals = sol.y[:, ::-1]
    return vals[:2, 0], vals[2:].T


def design(bg, obs, w, start=START, *, response=None):
    now, y = modes(bg, start) if response is None else response

    def get(z):
        i = np.searchsorted(Z, z)
        if not np.array_equal(Z[i], z):
            raise ValueError("redshift")
        return y[i]

    blocks = {}
    for name, g in obs.items():
        j = g.role == "growth.f_sigma8"
        x = vector(bg.r, g)
        M = np.zeros((len(x), 2))
        M[j] = get(g.z[j])
        blocks[name] = g.W @ np.column_stack([M, x - g.y])
    z, b, c = w
    r, d = bg.r.model.evaluate(z, bg.r.theta)
    b0 = np.column_stack(
        [np.vstack([np.zeros((3, 2)), get(z)]), np.r_[d / r, np.zeros(3)] - b[3:]]
    )
    blocks["wiggle"] = np.linalg.solve(np.linalg.cholesky(c[3:, 3:]), b0)
    for name, (z, mean, sd) in PV.items():
        blocks[name] = np.array([np.r_[get(z), -mean] / sd])
    return now, y, blocks


@dataclass
class Fit:
    initial: np.ndarray
    chi: np.ndarray
    budget: np.ndarray
    maximum: float
    lower: float
    weights: np.ndarray
    tilt: np.ndarray


def dual(H, x, lam):
    # A convex combination of normalized costs, minus a nonnegative
    # linear function on the admissible cone, bounds their maximum below.
    lam = np.maximum(0, lam)
    lam[0] += 1.0e-8
    lam /= sum(lam)
    V = np.tensordot(lam, H, axes=1)
    a, b, c = V[:2, :2], V[:2, 2], V[2, 2]
    if min(np.linalg.eigvalsh(a)) <= 0:
        raise ValueError("singular certificate")
    tilt = np.maximum(0, a @ x + b)
    lower = c - (b - tilt) @ np.linalg.solve(a, b - tilt)
    return lower, lam, tilt


def solve(blocks, wide=False, expanded=False, cone=(0.5, 1.5)):
    names = list(blocks)
    budget = np.array(
        [chi2.isf(0.0027 / 6, len(blocks[k])) if wide else CUTS[k] for k in names]
    )
    gram = np.array([M.T @ M for M in blocks.values()])
    T = np.eye(3)
    if not expanded:
        if not 0 <= cone[0] < cone[1]:
            raise ValueError("initial growth bounds")
        T[:2, :2] = np.array([[1, 1], cone])
    H = (T.T @ gram @ T) / budget[:, None, None]

    def cost(x):
        p = np.r_[x[:2], 1]
        return H @ p @ p

    def slack(x):
        return x[-1] - cost(x)

    def gradient(x):
        return np.column_stack([-2 * (H @ np.r_[x[:2], 1])[:, :2], np.ones(len(H))])

    aims = []
    for u in ([0.12, 0.12], [0.4, 0.15]):
        res = minimize(
            lambda v: v[2],
            np.r_[u, max(cost(u))],
            jac=lambda x: np.array([0.0, 0.0, 1.0]),
            method="SLSQP",
            bounds=[(0.0, None)] * 3,
            constraints={"type": "ineq", "fun": slack, "jac": gradient},
            options={"maxiter": 250, "ftol": 1.0e-12},
        )
        x = np.maximum(res.x[:2], 0)
        p = T @ np.r_[x, 1.0]
        lower, lam, tilt = dual(H, x, res.multipliers)
        chi = np.array([np.linalg.norm(m @ p) ** 2 for m in blocks.values()])
        high = max(chi / budget)
        if lower > high + 1.0e-7:
            raise ValueError("weak duality")
        aims.append(Fit(p[:2], chi, budget, high, lower, lam, tilt))
        if high - lower < 1.0e-6:
            break
    result = min(aims, key=lambda r: r.maximum - r.lower)
    if result.maximum - result.lower > 2.0e-5 or not any(result.initial):
        raise ValueError(("unresolved", names, result))
    return result


def cases(a):
    for name, fn in [("control", histories), ("window", future)]:
        for s, k, law, bg in fn(a):
            yield name, s, k, law, bg


def run(a, groups=cases, tags=("control", "window"), prefix="growth"):
    results, matrices, fits, traces = [], [], [], []
    lib = Library(a.std)
    obs = {k: lib.block(name) for k, name in IDS.items()}
    w = wiggle_cov(a)
    training = {
        (tag, r["sample"], r["model"], r["law"]): r
        for tag in tags
        for r in table(a.out / (tag + "_growth.csv"))
        if r["initial"] == "1"
    }
    for tag, s, k, law, bg in groups(a):
        now, y, blocks = design(bg, obs, w)
        key = [tag, s, k, law]
        old = training[tuple(key)]
        vec = np.r_[np.ones(2) * float(old["amplitude"]) / sum(now), 1.0]
        for name, A in blocks.items():
            if name in (*IDS, "wiggle"):
                val = float(old["joint" if name == "wiggle" else name])
                if abs(np.linalg.norm(A @ vec) ** 2 - val) > 2.0e-5:
                    raise ValueError(("prediction parity", key, name))
            for i, row in enumerate(A):
                matrices.append([*key, name, i, *[format(u, ".17g") for u in row]])
        for choice in ["all", "wide", "expanded", *("omit_" + n for n in blocks)]:
            tests = {n: d for n, d in blocks.items() if "omit_" + n != choice}
            fit = solve(tests, wide=choice == "wide", expanded=choice == "expanded")
            c = fit.initial
            outcome = (
                "inside"
                if fit.maximum < 1
                else "conflict"
                if fit.lower > 1
                else "unresolved"
            )
            tight = "|".join(
                n
                for n, u in zip(tests, fit.chi / fit.budget, strict=True)
                if u > fit.maximum - 1.0e-6
            )
            results.append(
                [
                    *key,
                    choice,
                    outcome,
                    fit.maximum,
                    fit.lower,
                    tight,
                    c[1] / c[0] if c[0] > 1.0e-12 else "",
                    now @ c,
                    *[format(q, ".17g") for q in [*c, *fit.tilt]],
                ]
            )
            for name, q, limit, lam in zip(
                tests, fit.chi, fit.budget, fit.weights, strict=True
            ):
                fits.append(
                    [*key, choice, name, q, format(limit, ".17g"), format(lam, ".17g")]
                )
            if choice in ("all", "wide", "expanded"):
                for z, t in zip(Z, y @ c, strict=True):
                    traces.append([*key, choice, z, t])
    cols = "stage sample model law "
    for name, h, rows in [
        (
            "common",
            "choice result upper lower tight initial amplitude displacement velocity tilt1 tilt2",
            results,
        ),
        ("design", "data row D F constant", matrices),
        ("budgets", "choice data chi cut weight", fits),
        ("predictions", "choice z f_sigma8", traces),
    ]:
        write(a.out / f"{prefix}_{name}.csv", cols + h, rows)


if __name__ == "__main__":
    run(options())
