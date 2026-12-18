"""Conditional rate ratio from candle data. Vary both interpolation and intercepts."""

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import Bounds, least_squares, minimize
from scipy.special import exprel
from scipy.stats import norm, qmc

from joint import MAIN, Bench, load_results, ratio
from releases import FOCUS, TARGET, options, paper, write

MAG = 5 / np.log(10)
GRIDS = {
    "coarse": [0.0, 0.2, 0.4, 0.7, 1.1, 1.5, 2.5],
    "anchors": [0.0, 0.07, 0.2, 0.35, 0.55, 0.7, 0.9, 1.2, 1.5, 2.5],
    "fine": [
        0.0,
        0.05,
        0.10,
        0.15,
        0.20,
        0.25,
        0.3,
        0.35,
        0.4,
        0.45,
        0.5,
        0.55,
        0.6,
        0.65,
        0.7,
        0.75,
        0.8,
        0.9,
        1.0,
        1.1,
        1.2,
        1.3,
        1.4,
        1.5,
        1.7,
        2.0,
        2.5,
    ],
}


def riess(args):
    # Riess et al. (2018), Table 6. The published Gaussian is for E^-1, not E.
    z = np.array([0.0, 0.07, 0.2, 0.35, 0.55, 0.9, 1.5])
    y = np.array([1.003, 0.901, 0.887, 0.732, 0.656, 0.342])
    s = np.array([0.023, 0.017, 0.029, 0.033, 0.052, 0.079])
    r = np.eye(6)
    r[np.tril_indices(6, -1)] = [
        0.39,
        0.53,
        -0.14,
        0.37,
        0.37,
        -0.16,
        0.01,
        -0.08,
        0.17,
        -0.39,
        -0.02,
        -0.08,
        -0.07,
        0.15,
        -0.19,
    ]
    txt = " ".join(paper(args, "1710.00844v1", [8]).split())
    for i in range(len(s)):
        row = f"{z[i + 1]} {y[i]:.3f} ± {s[i]:.3f} " + " ".join(
            f"{v:.2f}" for v in r[i, : i + 1]
        )
        if row not in txt:
            raise ValueError(("Table 6", row))
    cov = (r + r.T - np.eye(6)) * np.outer(s, s)
    u = qmc.Sobol(6, seed=171000844).random_base2(17)
    inv = norm.ppf(u) @ np.linalg.cholesky(cov).T + y
    keep = (inv > 0).all(axis=1)
    x = np.vstack([y, inv[keep]])
    x = np.column_stack([np.ones(len(x)), x])
    result = []
    for method in ("PCHIP_E", "PCHIP_inverse", "linear_inverse", "linear_E"):
        invvar = method.endswith("inverse")
        v = x if invvar else 1 / x
        if method.startswith("PCHIP"):
            low = PchipInterpolator(z, v, axis=1)(TARGET[0])
        else:
            t = (TARGET[0] - 0.55) / (0.9 - 0.55)
            low = (1 - t) * v[:, 4] + t * v[:, 5]
        R = x[:, -1] / low if invvar else x[:, -1] * low
        result.append(
            [
                method,
                len(u),
                len(x) - 1,
                R[0],
                *np.quantile(R[1:], [0.025, 0.16, 0.5, 0.84, 0.975]),
            ]
        )
    write(
        args.out / "mct.csv",
        "interpolation draws positive plugin q025 q16 q50 q84 q975",
        result,
    )


class Grid:
    """s_j = d ln H / d ln(1+z) is constant in each cell."""

    def __init__(self, knots, z):
        self.knots = np.array(knots)
        self.width = np.diff(np.log1p(self.knots))
        self.n = len(self.width)
        self.length = np.clip(
            np.log1p(z)[:, None] - np.log1p(self.knots[:-1]), 0.0, self.width
        )
        if np.any(z <= 0) or np.any(z > self.knots[-1]):
            raise ValueError("redshift support")
        lo, hi = (knots.index(v) for v in TARGET)
        self.logratio = np.zeros(self.n)
        self.logratio[lo:hi] = -self.width[lo:hi]

    def integral(self, s):
        p = 1.0 - s
        scale = np.exp(np.r_[0.0, np.cumsum(self.width * p)[:-1]])
        v = self.length * p
        mass = self.length * exprel(v) * scale
        # Exact integral of exp(p t) over a cell. Use its logarithmic derivative
        # expanded at p=0 to keep the coasting case regular.
        small = abs(v) < 1e-3
        x = np.where(small, 1.0, v)
        h = np.where(
            small, 0.5 + v / 12 - v**3 / 720 + v**5 / 30240, -1 / np.expm1(-x) - 1 / x
        )
        after = np.cumsum(mass[:, ::-1], axis=1)[:, ::-1] - mass
        return mass.sum(axis=1), -self.width * after - self.length * h * mass


class Diagram:
    def __init__(self, sn, grid, free=False):
        self.grid = Grid(GRIDS[grid], sn.z)
        self.sn = sn
        if np.any(sn.cal) or sn.z.max() <= TARGET[1]:
            raise ValueError("no ladder and require high-side coverage")
        X = (
            (sn.survey[:, None] == np.unique(sn.survey))
            if free
            else np.ones((len(sn.z), 1))
        )
        WX = sn.W @ X
        if np.linalg.matrix_rank(WX) != X.shape[1]:
            raise ValueError("offset degeneracy")
        self.nuisance = X.shape[1]
        self.Q = np.linalg.qr(WX, mode="reduced")[0]
        self.d = sn.y - MAG * np.log1p(sn.hel)

    def white(self, x):
        v = self.sn.W @ x
        return v - self.Q @ (self.Q.T @ v)

    def system(self, s):
        I, J = self.grid.integral(s)
        return MAG * np.log(I), MAG * J / I[:, None]

    def solve(self, box, truth=None):
        def fun(s):
            y = self.system(s)[0]
            return self.white(y - d)

        def jac(s):
            return self.white(self.system(s)[1])

        def cost(s):
            y, A = self.system(s)
            r = self.white(y - d)
            return r @ r, 2 * ((self.sn.W.T @ r) @ A)

        d = self.d if truth is None else truth
        lo, hi = box
        seed = np.ones(self.grid.n)
        f = least_squares(
            fun,
            seed,
            jac=jac,
            bounds=box,
            ftol=1e-12,
            xtol=1e-12,
            gtol=1e-10,
            max_nfev=1000,
        )
        s = f.x
        value = 2 * f.cost
        if not f.success:
            # Some knot vectors are underdetermined by the 22-node compression.
            opt = minimize(
                cost,
                s,
                jac=True,
                method="SLSQP",
                bounds=[box] * len(s),
                options={"ftol": 1e-12, "maxiter": 2500},
            )
            if not opt.success or opt.fun > value + 1e-8:
                raise ValueError((f.message, opt.message))
            s, value = opt.x, opt.fun
        g = self.grid.logratio
        centre = np.exp(g @ s)
        if truth is not None:
            return centre, value
        witness = []
        for budget in [1.0, 3.841458820694124]:
            for side in [1.0, -1.0]:

                def c(t, budget=budget):
                    return value + budget - cost(t)[0]

                def grad(t):
                    return -cost(t)[1]

                init = s
                for tol in [1e-11, 1e-9, 1e-8]:
                    opt = minimize(
                        lambda t, side=side: side * (t @ g),
                        init,
                        jac=lambda t, side=side: side * g,
                        bounds=Bounds(np.full(len(s), lo), np.full(len(s), hi)),
                        method="SLSQP",
                        constraints=[{"type": "ineq", "fun": c, "jac": grad}],
                        options={"ftol": tol, "maxiter": 700},
                    )
                    init = opt.x
                    if opt.success:
                        break
                if not opt.success or c(init) < -1e-6 or side * g @ (init - s) > 1e-8:
                    raise ValueError((side, budget, c(init), opt))
                if (
                    abs(c(init)) > 1e-5
                    and abs(init @ g - np.sum(g) * (hi if side > 0 else lo)) > 1e-7
                ):
                    raise ValueError(("inactive", c(init)))
                witness.append(
                    [
                        budget,
                        "lo" if side > 0 else "hi",
                        np.exp(g @ init),
                        cost(init)[0],
                        *init,
                    ]
                )
        return [[0.0, "centre", centre, value, *s], *witness]


def run(b):
    args = b.args
    riess(args)
    curves = {
        k: load_results(args.out, k, "expanded", b.panel(k, "expanded")) for k in MAIN
    }
    results, solutions, injections = [], [], []
    n = max(len(k) for k in GRIDS.values()) - 1
    for name in ("pp", "hoyt", "union15", "union17", "union18"):
        sn = b.sn[name]
        for free in [False, True] if name in ("pp", "hoyt") else [False]:
            for grid in GRIDS:
                d = Diagram(sn, grid, free)
                for box in [(0.0, 2.0), (-4.0, 6.0)]:
                    key = [name, d.nuisance, grid, *box]
                    rows = d.solve(box)
                    if rows[0][3] + 1e-6 > min(row[3] for row in rows[1:]) + 1e-5:
                        raise ValueError(("profile minimum", key))
                    dest = [
                        *key,
                        len(sn.z),
                        np.sum(sn.z >= 1.48),
                        rows[0][3],
                        *[v[2] for v in rows],
                    ]
                    results.append(dest)
                    for row in rows:
                        solutions.append([*key, *row, *([""] * (n - d.grid.n))])
                    if box[0] == 0.0:
                        print(
                            name, d.nuisance, grid, np.round(dest[-5:], 4), flush=True
                        )
                if name not in ("pp", "union18"):
                    continue
                for s, items in curves.items():
                    for k in FOCUS:
                        m, t = items[k].model, items[k].theta
                        pred = MAG * np.log(m.evaluate(sn.z, t)[1])
                        true = ratio(m, t)
                        rec, loss = d.solve((0.0, 2.0), pred)
                        injections.append(
                            [name, d.nuisance, grid, s, k, true, rec, rec - true, loss]
                        )
    key = "data intercepts grid s_min s_max "
    write(
        args.out / "candles.csv",
        key + "n n_ge_1p48 chi2 R lo1 hi1 lo3p84 hi3p84",
        results,
    )
    write(
        args.out / "candle_knots.csv",
        key + "budget end R chi2 " + " ".join(f"s{j}" for j in range(n)),
        solutions,
    )
    write(
        args.out / "candle_injections.csv",
        "data intercepts grid sample model truth recovered shift prediction_loss",
        injections,
    )


if __name__ == "__main__":
    run(Bench(options()))
