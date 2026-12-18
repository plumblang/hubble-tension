"""Use angular/radial anisotropy and a candle distance contrast to release the common ruler."""

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

from releases import DH, DM, HIGH, LOW, join, options, pick, unified, write
from unionsn import diagrams

# isort: split
from observations import get_data, read_sn

FACTOR = np.log(10) / 5


@dataclass
class Estimate:
    y: float
    sigma: float
    bias_min: float
    bias_max: float
    weight: np.ndarray
    idx: np.ndarray
    high: np.ndarray
    survey_l1: float


def distance(sn, z, radius, free=False):
    # Known fixed covariance. Cancel the global intercept and both local log slopes.
    dx = np.log(sn.z[:, None] / np.array(z))
    idx = np.where(np.min(abs(dx), axis=1) <= radius)[0]
    x = dx[idx]
    high = abs(x[:, 1]) < abs(x[:, 0])
    low = ~high
    if min(sum(high), sum(low)) < 2 or np.any(sn.cal[idx]):
        raise ValueError("need two uncalibrated redshift groups")
    delta = np.where(high, x[:, 1], x[:, 0])
    design = [low, high, delta * low, delta * high]
    ids = sn.survey[idx]
    tags = np.unique(ids)
    if free:
        design.extend(ids == s for s in tags[1:])
    X = np.column_stack(design)
    y = np.r_[-1.0, 1.0, np.zeros(X.shape[1] - 2)]
    # Subset the covariance, not the precision.
    E = np.zeros((len(sn.z), len(idx)))
    E[idx, np.arange(len(idx))] = 1
    # Inverse-Cholesky (PP) and precision-Cholesky (Union) have opposite triangles.
    B = np.linalg.solve(sn.W.T, E)
    if np.max(abs(sn.W.T @ B - E)) > 1e-10:
        raise ValueError("covariance projection")
    C = FACTOR**2 * (B.T @ B)
    if np.linalg.matrix_rank(X) < len(y):
        raise ValueError("unidentified survey offsets")
    U = np.linalg.solve(C, X)
    w = U @ np.linalg.solve(X.T @ U, y)
    if np.max(abs(w @ X - y)) > 1e-9:
        raise ValueError("failed response cancellation")
    v = w @ (FACTOR * sn.y[idx] - np.log1p(sn.hel[idx]))
    sigma = np.sqrt(w @ C @ w)
    # g=ln D_M versus ln z has slope p=z D_H/D_M in [1/(1+z),1].
    # g'' = p(1-p-s z/(1+z)), hence -2z/(1+z) <= g'' <= 1/4.
    zmax = np.maximum(sn.z[idx], np.where(high, z[1], z[0]))
    lower = -zmax / (1 + zmax) * delta**2
    upper = delta**2 / 8
    a = np.minimum(w * lower, w * upper).sum()
    b = np.maximum(w * lower, w * upper).sum()
    l1 = sum(abs(w[ids == s].sum()) for s in tags)
    return Estimate(v, sigma, a, b, w, idx, high, l1)


def projection(pair, p):
    # Invert two simultaneous contrasts at fixed log M and H distance ratios.
    t = np.exp(p[:2])
    d = pair.y[2:] - t * pair.y[:2]
    C = pair.cov[2:, 2:] + np.outer(t, t) * pair.cov[:2, :2]
    f = np.linalg.solve(C, d)
    grad = -2 * f * t * (pair.y[:2] + pair.cov[:2, :2] @ (t * f))
    return d @ f, grad


def endpoints(pair, e, mode, width, *, zero_bias=False):
    if (
        np.any(pair.cov[:2, 2:])
        or list(pair.role) != [DM, DH, DM, DH]
        or not np.array_equal(pair.z[::2], pair.z[1::2])
    ):
        raise ValueError("requires independent matched-coordinate bins")
    zero = np.r_[np.log(pair.y[2:] / pair.y[:2]), 0.0]
    # Marginal Gaussian intervals enclose every feasible ratio at these budgets.
    s = np.sqrt(max(width, 16.0) * np.diag(pair.cov))
    if np.any(pair.y <= s):
        raise ValueError("bounded log profile not available")
    low = np.log((pair.y[2:] - s[2:]) / (pair.y[:2] + s[:2]))
    high = np.log((pair.y[2:] + s[2:]) / (pair.y[:2] - s[:2]))
    limits = [*zip(low, high, strict=True), (-5.0, 5.0)]

    def residual(p):
        c, g = projection(pair, p)
        return c + p[2] ** 2, np.r_[g, 2 * p[2]]

    def slip(p):
        # log of r_d(low)/r_d(high).
        return p[0] - e.y - e.sigma * p[2]

    if mode == "common":

        def base(p):
            return p[1]

        vector = np.array([0.0, 1.0, 0.0])
    elif mode == "local":

        def base(p):
            return p[1] - slip(p)

        vector = np.array([-1.0, 1.0, e.sigma])
    elif mode == "ruler":
        base = slip
        vector = np.array([1.0, 0.0, -e.sigma])
    else:
        raise ValueError(mode)
    # SN error N(0,1) plus an unknown deterministic interpolation bias in [a,b].
    a, b = (0.0, 0.0) if zero_bias else (-e.bias_max, -e.bias_min)

    def restrict(p):
        return width - residual(p)[0]

    if mode == "common":
        constr = (
            [
                {
                    "type": "ineq",
                    "fun": lambda p: slip(p) - a,
                    "jac": lambda p: np.array([1.0, 0.0, -e.sigma]),
                },
                {
                    "type": "ineq",
                    "fun": lambda p: b - slip(p),
                    "jac": lambda p: np.array([-1.0, 0.0, e.sigma]),
                },
            ]
            if a != b
            else [
                {
                    "type": "eq",
                    "fun": slip,
                    "jac": lambda p: np.array([1.0, 0.0, -e.sigma]),
                }
            ]
        )
        sol = minimize(
            residual,
            zero,
            jac=True,
            method="SLSQP",
            bounds=limits,
            constraints=constr,
            options={"maxiter": 400, "ftol": 1e-12},
        )
        if not sol.success or not a - 1e-8 <= slip(sol.x) <= b + 1e-8:
            raise ValueError(sol)
        point = sol.x
    else:
        point = zero
        constr = []
    if not width:
        return np.exp(base(point)), residual(point)[0]
    if residual(point)[0] >= width:
        raise ValueError("empty confidence set")
    constr.append({"type": "ineq", "fun": restrict, "jac": lambda p: -residual(p)[1]})
    edges = []
    for sign in (1, -1):
        pos = point
        for tolerance in (1e-12, 1e-10, 1e-9):
            sol = minimize(
                lambda p, sign=sign: sign * base(p),
                pos,
                jac=lambda p, sign=sign: sign * vector,
                method="SLSQP",
                bounds=limits,
                constraints=constr,
                options={"maxiter": 500, "ftol": tolerance},
            )
            pos = sol.x
            if sol.success:
                break
        if (
            not sol.success
            or abs(restrict(pos)) > 1e-6
            or (mode == "common" and not a - 1e-7 <= slip(pos) <= b + 1e-7)
        ):
            raise ValueError((mode, sol))
        delta = {"local": (a, b), "ruler": (-b, -a), "common": (0.0, 0.0)}[mode]
        edges.append(np.exp(base(pos) + delta[int(sign < 0)]))
    return edges


def run(args):
    lib = get_data(args)
    sn = read_sn(args.cache)
    sn.update(diagrams(args))
    d = lib.block("desi_dr2_bao")
    n = unified(args)["narrow"]
    weights, profiles = [], []
    for name, h, survey in [("narrow", 1.49, n), ("official", HIGH, d)]:
        block = join(pick(d, (LOW, DM), (LOW, DH)), pick(survey, (h, DM), (h, DH)))
        for sample in ("pp", "hoyt", "union15", "union17", "union18"):
            data = sn[sample]
            choices = (
                [(0.2, False), (0.32, False), (0.43, False), (0.32, True)]
                if sample in ("pp", "hoyt")
                else [(0.43, False)]
            )
            for radius, free in choices:
                e = distance(data, (LOW, h), radius, free)
                key = [name, sample, radius, int(free)]
                for i, w, hi in zip(e.idx, e.weight, e.high, strict=True):
                    weights.append(
                        [
                            *key,
                            i,
                            data.cid[i],
                            data.survey[i],
                            data.z[i],
                            data.hel[i],
                            int(hi),
                            w,
                        ]
                    )
                for mode in ("common", "local", "ruler"):
                    centre, cost = endpoints(block, e, mode, 0, zero_bias=True)
                    _, best = endpoints(block, e, mode, 0)
                    # Exact contrast test at fixed true ratios and bias under the declared
                    # Gaussian model. Projecting a three-dimensional test is conservative.
                    one = endpoints(block, e, mode, 1.0 + best)
                    interval = endpoints(block, e, mode, chi2.ppf(0.95, 3))
                    profiles.append(
                        [
                            *key,
                            len(e.idx),
                            sum(e.high),
                            e.y,
                            e.sigma,
                            e.bias_min,
                            e.bias_max,
                            e.survey_l1,
                            mode,
                            centre,
                            cost,
                            best,
                            *one,
                            *interval,
                        ]
                    )
    write(
        args.out / "contrast_weights.csv",
        "pair sample log_radius cancel_surveys index id survey z hel high coefficient",
        weights,
    )
    write(
        args.out / "contrast.csv",
        "pair sample log_radius cancel_surveys n high lnD sigma bias_low bias_high survey_l1 mode centre chi2_at_zero_bias min_chi2 lo1 hi1 lo_joint95 hi_joint95",
        profiles,
    )


if __name__ == "__main__":
    run(options())
