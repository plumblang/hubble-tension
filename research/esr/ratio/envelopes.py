"""Equation-free conditional profiles. The shape constraint is 0 <= d log H / d log(1+z) <= 2.

Take U = c/(r_d H). For a cell [x,y] in 1+z with endpoint values u,v,
the two extremal profiles are max(v,u*x²/t²) and min(u,v*y²/t²). Every
intermediate area is attainable by mixing them. This gives a finite
second-order cone representation with no interior redshift mesh.
"""

from dataclasses import dataclass

import clarabel as cb
import numpy as np
from scipy.sparse import csc_matrix
from scipy.stats import chi2

from geometry import eboss, panels
from releases import DH, DM, FOCUS, TARGET, basis, options, prior, write


def areas(z, u):
    x, y = 1 + z[:-1], 1 + z[1:]
    a, b = u[:-1], u[1:]
    root = np.sqrt(a * b)
    return x * a + y * b - 2 * x * root, 2 * y * root - x * a - y * b


def conditions(b):
    z = np.unique(np.r_[0.0, TARGET, b.z])
    if not (b.role == DH).any() or not np.isin(b.role, [DH, DM]).all():
        raise ValueError("only radial and transverse distances with a radial scale")
    if z[-1] > 2.5 or np.min(b.z) <= 0:
        raise ValueError("domain")
    return z


@dataclass
class Witness:
    z: np.ndarray
    u: np.ndarray
    I: np.ndarray
    fraction: np.ndarray
    chi: float
    ratio: float
    dual: float
    gap: float


def solve(block, *, budget=None, sign=None, fixed=None):
    z = conditions(block)
    i, j = np.searchsorted(z, TARGET)
    n = len(z)
    end = budget is not None
    if end != (sign in [-1, 1]) or (end and fixed is not None):
        raise ValueError("choose fit or endpoint")
    # Variables: U, cumulative distances from zero, lower surrogates for sqrt(u*v),
    # and either the residual norm or the inverse normalization.
    d = 3 * n - 1
    eye = np.eye(d)
    U = eye[:n]
    I = np.vstack((np.zeros(d), eye[n : 2 * n - 1]))
    G = eye[2 * n - 1 : -1]
    t = eye[-1]
    P = np.where(
        (block.role == DH)[:, None],
        U[np.searchsorted(z, block.z)],
        I[np.searchsorted(z, block.z)],
    )
    A, B, cones = [], [], []

    def add(rows, b, cone):
        rows = np.atleast_2d(rows)
        A.append(-rows)
        B.append(np.broadcast_to(b, len(rows)))
        cones.append(cone(len(rows)))

    if end:
        add(U[i], -1, cb.ZeroConeT)
    if fixed is not None:
        add(U[j] - fixed * U[i], 0.0, cb.ZeroConeT)
    x, y = 1 + z[:-1, None], 1 + z[1:, None]
    a, b = U[:-1], U[1:]
    m = x * a + y * b
    # A single G <= sqrt(a*b) suffices for the two area constraints.
    add(
        np.vstack(
            [
                U,
                a - b,
                y * y * b - x * x * a,
                np.diff(I, axis=0) - m + 2 * x * G,
                2 * y * G - m - np.diff(I, axis=0),
            ]
        ),
        0.0,
        cb.NonnegativeConeT,
    )
    for k in range(n - 1):
        add([a[k] + b[k], a[k] - b[k], 2 * G[k]], 0.0, cb.SecondOrderConeT)
    if end:
        J = P - np.outer(block.y, t)
        add(np.vstack([np.sqrt(budget) * t, block.W @ J]), 0.0, cb.SecondOrderConeT)
        q = sign * U[j]
    else:
        add(
            np.vstack([t, block.W @ P]),
            np.r_[0.0, -block.W @ block.y],
            cb.SecondOrderConeT,
        )
        q = t
    A = np.vstack(A)
    B = np.concatenate(B)
    opts = cb.DefaultSettings()
    opts.verbose = False
    opts.max_threads = 1
    opts.max_iter = 300
    opts.tol_feas = opts.tol_gap_abs = opts.tol_gap_rel = 1e-10
    opt = cb.DefaultSolver(csc_matrix((d, d)), q, csc_matrix(A), B, cones, opts).solve()
    if str(opt.status) not in ("Solved", "AlmostSolved"):
        raise ValueError(opt.status)
    xhat = np.array(opt.x)
    norm = xhat[-1] if end else 1.0
    if norm <= 0:
        raise ValueError("infeasible normalization")
    u = xhat[:n] / norm
    for k in range(1, n):
        u[k] = np.clip(u[k], u[k - 1] * ((1 + z[k - 1]) / (1 + z[k])) ** 2, u[k - 1])
    lo, hi = areas(z, u)
    diff = np.diff(I @ xhat) / norm
    width = hi - lo
    fraction = np.clip(
        np.divide(diff - lo, width, out=np.zeros_like(width), where=width > 1e-13), 0, 1
    )
    actual = np.r_[0.0, np.cumsum(lo + fraction * width)]
    idx = np.searchsorted(z, block.z)
    fitted = np.where(block.role == DH, u[idx], actual[idx])
    residual = block.W @ (fitted - block.y)
    cost = residual @ residual
    r = u[j] / u[i]
    test = sign * r if end else np.sqrt(cost)
    if (
        u.min() <= 0
        or not np.all(np.isfinite(u))
        or abs(test - opt.obj_val_dual) > 2e-5
        or (end and abs(cost - budget) > 2e-5)
        or (fixed is not None and abs(r - fixed) > 1e-7)
    ):
        raise ValueError(
            (opt.status, "failed witness", test, opt.obj_val_dual, cost, budget)
        )
    return Witness(
        z, u, actual, fraction, cost, r, opt.obj_val_dual, test - opt.obj_val_dual
    )


def sets(args):
    d, _, _, _, e = basis(args)
    choices = panels(args, d)
    for name in [
        "official",
        "unified",
        "narrow",
        "narrow_mask",
        "narrow_split",
        "expanded",
    ]:
        b = choices[name]
        if name in ("official", "narrow", "expanded"):
            yield name, "radial", b.subset(b.role == DH)
        yield name, "flat", b.subset(np.isin(b.role, [DM, DH]))
    for name, item in e.items():
        yield "dr16_" + name, "flat", eboss(item)


def run(args):
    fits = prior("des_step")
    rows, knots, costs = [], [], []

    def path(label, rule, point, tag):
        for z, u, I, f in zip(
            point.z, point.u, point.I, [*point.fraction, ""], strict=True
        ):
            knots.append([label, rule, tag, z, u, I, f])

    for label, rule, b in sets(args):
        fit = solve(b)
        path(label, rule, fit, "minimum")
        print(label, rule, len(b.z), round(fit.chi, 5), end=" ")
        for tag, limit in [
            ("plus1", fit.chi + 1),
            ("plus3.84", fit.chi + chi2.ppf(0.95, 1)),
            ("joint95", chi2.ppf(0.95, len(b.z))),
        ]:
            if fit.chi >= limit:
                raise ValueError((label, "infeasible joint set"))
            low, high = [solve(b, budget=limit, sign=s) for s in (1, -1)]
            for w, direction in zip((low, high), ("low", "high"), strict=True):
                path(label, rule, w, tag + "_" + direction)
            rows.append(
                [
                    label,
                    rule,
                    len(b.z),
                    fit.chi,
                    tag,
                    limit,
                    low.ratio,
                    high.ratio,
                    low.chi,
                    high.chi,
                    fit.gap,
                    low.gap,
                    high.gap,
                ]
            )
            print(f"{low.ratio:.5f}-{high.ratio:.5f}", end=" ")
        print()
        for k in FOCUS[:7]:
            ratio = fits[k].ratio()
            w = solve(b, fixed=ratio)
            path(label, rule, w, k)
            costs.append(
                [label, rule, k, ratio, w.ratio, w.chi, w.chi - fit.chi, w.gap]
            )
    write(
        args.out / "envelopes.csv",
        "data assumption n chi2 tag ceiling lower upper lo_chi2 hi_chi2 gap_norm gap_lo gap_hi",
        rows,
    )
    write(args.out / "knots.csv", "data assumption tag z DH DM fraction_to_next", knots)
    write(
        args.out / "constrained.csv",
        "data assumption model target_R achieved_R chi2 excess gap_norm",
        costs,
    )


if __name__ == "__main__":
    run(options())
