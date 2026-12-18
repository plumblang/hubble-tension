"""Calibration-free shape tests. Distinguish witnesses, strict lower bounds and open rows."""

import csv
from itertools import product
from math import ceil, floor

import numpy as np
from scipy.optimize import brentq, least_squares, nnls
from scipy.stats import chi2

from direct import Pair
from joint import PAIR_Z, Bench, ratio, starts
from predictions import TAIL
from releases import DH, MODELS, join, options, write
from supplement import recovered

# isort: split
from histories import basis
from monotone import Form, MixedPool, atoms

GRID = 10**8
PAIR = np.array(PAIR_Z)
PANELS = ("official", "narrow", "expanded", "chain")
FIXED = ("coast", "selfpower", "constant")


def pair_sets(b):
    g = b.blocks["narrow"]
    c = join(b.d.subset(b.d.z < 0.8), recovered(b.args.out))
    for label, block in [("table", g), ("chain", c)]:
        u = block.subset((block.role == DH) & np.isin(block.z, PAIR))
        for wide in [False, True]:
            name = label + ("_any" if wide else "")
            pair = Pair(name, PAIR_Z, u.y[::-1], u.cov[::-1, ::-1], "zero")
            lo, hi = pair.bounds(9.0, -1 if wide else 0)
            yield (
                name,
                pair,
                np.array([floor(lo * GRID) / GRID, ceil(hi * GRID) / GRID]),
            )


def matrix(m, z):
    if isinstance(m, Form):
        return np.column_stack([np.ones(len(z)), atoms(z)[:, m.support]])
    B = basis(z, m.p, m.n)[0]
    keep = np.ones(m.n + 1, bool)
    keep[list(m.support)] = False
    return np.column_stack([B[:, keep].sum(axis=1), B[:, m.support]])


def corners(m):
    lo, hi, _ = m.box()
    Q = np.array(list(product(*zip(lo[1:], hi[1:], strict=True)))).T
    return np.vstack([np.ones(Q.shape[1]), Q])


def pair_range(m):
    """Return exact-box extrema numerically for positive affine ratios or fixed ratios."""
    lo, hi, t = m.box()
    if isinstance(m, Form) or m.n:
        vs = corners(m)
        a, b = matrix(m, PAIR) @ vs
        rr = (a / b) ** (1 / m.root) if isinstance(m, Form) else b / a
        return min(rr), max(rr)
    if m.name in FIXED:
        r = ratio(m, t, PAIR)
        return r, r
    if m.name == "cubic":
        return ratio(m, lo, PAIR), ratio(m, hi, PAIR)
    # For the other controls a single interior witness suffices.
    if m.name == "stretch":
        t[1] = 0.2
    if m.name == "powerlaw":
        t[1] = 2.0
    if m.name == "indexpower":
        t[1] = 0.45
    r = ratio(m, t, PAIR)
    if not 0.605 < r < 0.739:
        raise ValueError((m, r))
    return r, r


def paired(b):
    sets = list(pair_sets(b))
    rows = []
    for k, m in MODELS.items():
        low, high = pair_range(m)
        flags = [-1 if high < l else 1 if low > u else 0 for _, _, (l, u) in sets]
        affine = isinstance(m, Form) or m.n or m.label in (*FIXED, "cubic")
        if not affine and any(flags):
            raise ValueError(k)
        rows.append([k, "range" if affine else "witness", low, high, *flags])
    write(
        b.args.out / "family_pair.csv",
        "model kind min max " + " ".join(a for a, *_ in sets),
        rows,
    )
    write(
        b.args.out / "family_limits.csv", "data low high", [[a, *v] for a, _, v in sets]
    )
    print("pair", np.count_nonzero(np.array([r[4:] for r in rows]), axis=0), flush=True)


def blocks(b):
    for name in PANELS:
        if name == "chain":
            g = join(b.d.subset(b.d.z < 0.8), recovered(b.args.out), b.forests["full"])
        else:
            g = b.blocks[name]
        h = g.subset(g.role == DH)
        if np.any(h.cov - np.diag(np.diag(h.cov))):
            raise ValueError("radial covariance is not diagonal")
        yield name, h


def fit(m, g, pool):
    if not isinstance(m, Form) and m.n:
        Q = corners(m)
        rays = matrix(m, g.z) @ Q
        coeff, res = nnls(g.W @ rays, g.W @ g.y, maxiter=2000)
        v = Q @ coeff
        t = np.r_[70.0, v[1:] / v[0]]
        a = v[0]
    else:
        lo, hi, st = m.box()
        fn = pool.at(m)

        def fun(t):
            y, _, J, _ = fn(t)
            z = g.W @ y
            D = g.W @ J
            d = g.W @ g.y
            a = (z @ d) / (z @ z)
            grad = (d - 2 * a * z) @ D / (z @ z)
            return a * z - d, a * D + np.outer(z, grad), a

        if m.label in FIXED:
            t = st
        else:
            sols = []
            # Free ruler amplitude removes H0 except in three ESR shapes.
            k = 0 if m.label in ("stretch", "cubic", "doubleexp") else 1

            def full(x):
                return np.r_[70.0, x] if k else x

            for seed in (st, *starts(m)):
                r = least_squares(
                    lambda u: fun(full(u))[0],
                    seed[k:],
                    jac=lambda u: fun(full(u))[1][:, k:],
                    bounds=(lo[k:], hi[k:]),
                    x_scale="jac",
                    ftol=1e-12,
                    xtol=1e-11,
                    gtol=1e-10,
                    max_nfev=900,
                )
                if r.success:
                    sols.append(r)
            if not sols:
                raise ValueError((m, r.message, r.optimality))
            t = full(min(sols, key=lambda v: v.cost).x)
        y, _, a = fun(t)
        res = np.linalg.norm(y)
    lo, hi, _ = m.box()
    if a <= 0 or np.any(t < lo - 1e-8) or np.any(t > hi + 1e-8):
        raise ValueError((m, t, a))
    t = np.clip(t, lo, hi)
    x = a * m.evaluate(g.z, t)[0]
    chi = np.linalg.norm(g.W @ (g.y - x)) ** 2
    if abs(res**2 - chi) > 1.0e-6:
        raise ValueError("replay")
    return t, a, x, chi


def support(m, B, w):
    x = w @ B
    lo, hi, _ = m.box()
    return x[0] + np.maximum(x[1:] * hi[1:], x[1:] * lo[1:]).sum()


def safe(m, B, w):
    # Shift the separating plane into the polar cone. This only decreases
    # the dual bound. The strict inequalities are checked again in Plumb.
    w = w.copy()
    err = max(0.0, support(m, B, w))
    w -= (err + 1e-10 * max(1.0, np.max(abs(w)))) / B[:, 0].sum()
    if support(m, B, w) >= 0:
        raise ValueError("separation")
    return w


def profile_term(y, s, p, w, k):
    # (x-y)^2 / s^2 + w / x^p. Below y*(p+1)/(p+2) any stationary
    # point is a maximum. Search the endpoints and the possible minimum.
    a, b = y - s * np.sqrt(k), y + s * np.sqrt(k)
    if a <= 0:
        raise ValueError("nonpositive marginal")

    def deriv(x):
        return 2 * (x - y) * x ** (p + 1) - w * p * s * s

    c = max(a, y * (p + 1) / (p + 2))
    candidates = [a, b]
    if deriv(c) < 0 < deriv(b):
        candidates.append(brentq(deriv, c, b))
    return min((((x - y) / s) ** 2 + w / x**p, x) for x in candidates)


def lower(m, g, x, chi, k):
    s = np.sqrt(np.diag(g.cov))
    if not isinstance(m, Form):
        w = (g.y - x) / (s * s * np.sqrt(chi))
        if m.n:
            w = safe(m, matrix(m, g.z), w)
        elif m.label in FIXED:
            w -= max(0, w @ x) / x.sum() + 1e-8
        else:
            return 0.0, None
        return max(0, w @ g.y) ** 2 / (w @ g.cov @ w), w
    p = m.root
    w = 2 * (x - g.y) * x ** (p + 1) / (p * s * s)
    w = safe(m, matrix(m, g.z), w)
    radius = k + 0.001
    v = sum(
        profile_term(y, u, p, d, radius)[0] for y, u, d in zip(g.y, s, w, strict=True)
    )
    # Outside the marginal box the cost is already above radius.
    return min(v, radius), w


def run(b):
    paired(b)
    with (b.args.out / "bend.csv").open() as f:
        cuts = {
            (r["data"], r["test"]): r
            for r in csv.DictReader(f)
            if r["rule"] == "strict"
        }
    results = []
    for tag, g in blocks(b):
        pool = MixedPool(g.z)
        k = ceil(chi2.isf(TAIL, len(g.y) - 1) * 1.0e6) / 1.0e6
        counts = {}
        for name, m in MODELS.items():
            t, a, x, chi = fit(m, g, pool)
            if chi <= k:
                flag = "witness"
                lb = ""
            elif name in ("powerlaw", "cubic", "constant", "coast"):
                r = cuts[tag, "s_prime" if name == "cubic" else "constant"]
                if (name == "cubic" and float(r["bound"]) <= 0.0011) or float(
                    r["budget"]
                ) != k:
                    raise ValueError("slope certificate")
                lb = float(r["lower_chi2"])
                if lb <= k or lb > chi + 1.0e-5:
                    raise ValueError((name, lb, chi))
                flag = "slope"
            else:
                lb, _ = lower(m, g, x, chi, k)
                if lb > chi + 1.0e-5:
                    raise ValueError((tag, name, lb, chi))
                flag = "separated" if lb > k + 1.0e-6 else "review"
            counts[flag] = counts.get(flag, 0) + 1
            results.append(
                [
                    tag,
                    name,
                    len(x),
                    k,
                    flag,
                    chi,
                    lb,
                    format(a, ".17g"),
                    ratio(m, t),
                    *[format(u, ".17g") for u in t],
                    *([""] * (13 - len(t))),
                ]
            )
        print(tag, counts, flush=True)
    write(
        b.args.out / "family.csv",
        "data model n limit result witness_chi2 lower_bound amplitude R h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        results,
    )


if __name__ == "__main__":
    run(Bench(options()))
