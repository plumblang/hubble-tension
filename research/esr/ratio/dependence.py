"""Simultaneous marginal intervals. No independence assumption, no combined likelihood."""

from collections import Counter, defaultdict, namedtuple
from decimal import Decimal, localcontext
from math import ceil, floor

import numpy as np
from scipy.optimize import linprog
from scipy.stats import norm

from common import database, decode
from cover import parent, parents
from family import PANELS, blocks, fit, matrix, support
from heritage import BOSS_H, FIDS, SPEED, surveys
from joint import Bench
from predictions import TAIL
from releases import DH, MODELS, options, write

# isort: split
from monotone import Form, MixedPool

Unit = namedtuple("Unit", "survey z y variance inverse")
Box = namedtuple("Box", "z lo hi")
REF = 20.0


def rows(label, g):
    for v, z, y, var in zip(g.role, g.z, g.y, np.diag(g.cov), strict=True):
        if v in (DH, BOSS_H):
            yield Unit(label, z, y, var, v == BOSS_H)


def collections(b):
    for label, g in blocks(b):
        yield label, list(rows(label, g))
    dr1, low, bao, joint = surveys(b.args)
    data = [
        ("dr2", b.d),
        (
            "unified",
            b.galaxies["unified"].subset(
                np.isin(b.galaxies["unified"].z, [0.95, 1.329])
            ),
        ),
        ("rebin", b.galaxies["narrow"].subset(b.galaxies["narrow"].z > 0.8)),
        ("full", b.forests["full"]),
        ("split", b.forests["split"]),
        ("dr1", dr1),
        ("eBOSS_BAO", b.blocks["dr16_bao"]),
        ("eBOSS_plus", b.blocks["dr16_plus"]),
        ("DR12_LRG", low),
        ("DR12_BAO", bao),
        ("DR12_joint", joint),
    ]
    yield "survey", [pt for name, g in data for pt in rows(name, g)]


def box(data, tail=TAIL):
    # Round toward a larger box. Never approximate inverse coordinates by a Gaussian.
    q = ceil(norm.isf(tail / (2 * len(data))) * 1e7) / 1e7
    z = np.array([v.z for v in data])
    lo, hi = [], []
    with localcontext() as ctx:
        ctx.prec = 50
        for obs in data:
            y = Decimal(str(float(obs.y)))
            radius = Decimal(str(q)) * Decimal(str(float(obs.variance))).sqrt()
            if y <= radius:
                raise ValueError("nonpositive marginal")
            a, c = y - radius, y + radius
            if obs.inverse:
                factor = Decimal(str(SPEED)) / Decimal(str(FIDS))
                a, c = factor / c, factor / a
            lo.append(floor(a * 10**9) / 1e9)
            hi.append(ceil(c * 10**9) / 1e9)
    return Box(z, np.array(lo), np.array(hi)), q


def transform(m, g):
    if isinstance(m, Form):
        return (REF / g.hi) ** m.root, (REF / g.lo) ** m.root
    return g.lo / REF, g.hi / REF


def lp(m, g):
    # A, A*q_j or their root-coordinate counterparts. Add the smallest
    # common factor on interval half-widths. The dual proposes a separator.
    lo, hi, _ = m.box()
    X = matrix(m, g.z)
    l, h = transform(m, g)
    mid, half = (l + h) / 2, (h - l) / 2
    n, lenp = X.shape
    eye = np.eye(lenp - 1)
    null = np.zeros(lenp - 1)
    M = np.vstack(
        [
            np.c_[X, -half],
            np.c_[-X, -half],
            np.c_[-hi[1:], eye, null],
            np.c_[lo[1:], -eye, null],
        ]
    )
    rhs = np.r_[mid, -mid, null, null]
    result = linprog(
        np.r_[np.zeros(lenp), 1.0],
        A_ub=M,
        b_ub=rhs,
        method="highs",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    if not result.success:
        raise ValueError((m, result.message))
    alpha = result.x[0]
    t = np.r_[70.0, np.clip(result.x[1:-1] / alpha, lo[1:], hi[1:])]
    a = REF * (alpha ** (-1 / m.root) if isinstance(m, Form) else alpha)
    if result.fun <= 1:
        return t, a, result.fun, None
    mult = result.ineqlin.marginals
    w = mult[:n] - mult[n : 2 * n]
    j = np.argmax(X[:, 0])
    eps = 1.0e-9 * max(1.0, np.max(abs(w)))
    w[j] -= (max(0.0, support(m, X, w)) + eps) / X[j, 0]
    if support(m, X, w) >= 0:
        raise ValueError("non-strict polar")
    if np.minimum(w * l, w * h).sum() <= 0.0:
        raise ValueError(("unverified separation", m))
    return t, a, result.fun, w


def power(g):
    # H/h = (1+z)^(b/2) under the archived H^2 convention.
    z = np.log1p(g.z)
    M = np.c_[np.ones(len(z)), -z]
    r = linprog(
        [0.0, 0.0],
        A_ub=np.r_[M, -M],
        b_ub=np.r_[np.log(g.hi), -np.log(g.lo)],
        bounds=[(None, None), (0.25, 2.5)],
    )
    if r.success:
        return np.array([70.0, 2 * r.x[1]]), np.exp(r.x[0])
    return None


def controls(m, g, d):
    lo, hi, start = m.box()
    trials = [start, lo, hi, *[decode(d[m.label, k])[1:] for k in PANELS]]
    if m.name == "powerlaw":
        best = power(g)
        if best is not None:
            trials.append(best[0])

    def score(t):
        f = m.evaluate(g.z, t)[0]
        l, h = np.max(g.lo / f), np.min(g.hi / f)
        return l / h, (l + h) / 2

    t = min(trials, key=lambda x: score(x)[0])
    gap, a = score(t)
    return t, a, gap, None


def run(b):
    d = database(b.args.out)
    verdicts, certs, meas, contents, examples = [], [], [], [], []
    for name, group in blocks(b):
        for cut in [False, True]:
            data = group.subset(group.z < 2.33) if cut else group
            t, a, _, cost = fit(MODELS["powerlaw"], data, MixedPool(data.z))
            examples.append(
                [name, int(cut), format(t[1] / 2, ".17g"), format(a, ".17g"), cost]
            )
    for label, obs in collections(b):
        g, q = box(obs)
        for i, v in enumerate(obs):
            meas.append(
                [
                    label,
                    i,
                    v.survey,
                    v.z,
                    *[format(x, ".17g") for x in (v.y, v.variance)],
                    int(v.inverse),
                    q,
                    *[format(x, ".9f") for x in (g.lo[i], g.hi[i])],
                ]
            )
        counts = Counter()
        sets = defaultdict(list)
        for k, m in MODELS.items():
            is_linear = isinstance(m, Form) or m.n
            t, a, objective, w = lp(m, g) if is_linear else controls(m, g, d)
            x = a * m.evaluate(g.z, t)[0]
            err = max(np.max(g.lo - x), np.max(x - g.hi))
            if w is not None:
                action = "outside"
                sets[parent(m)].append(m)
            elif err <= 0:
                action = "witness"
            elif is_linear:
                raise ValueError(("LP witness", k, err))
            elif k in ("selfpower", "coast", "constant"):
                action = "fixed"
            elif k == "cubic":
                ii, jj = np.argmax(g.lo / x), np.argmin(g.hi / x)
                for u in (40.0, 110.0):
                    f = m.evaluate(g.z, np.array([u]))[0]
                    if g.lo[ii] * f[jj] <= g.hi[jj] * f[ii]:
                        raise ValueError("cubic bound")
                action = "affine"
            else:
                action = "open"
            counts[action] += 1
            verdicts.append(
                [
                    label,
                    k,
                    action,
                    "linear" if is_linear else "trial",
                    objective,
                    err,
                    format(a, ".17g"),
                    *[format(u, ".17g") for u in t],
                    *([""] * (13 - len(t))),
                ]
            )

        def evaluate(m, g=g):
            _, _, loss, w = lp(m, g)
            return (loss if w is not None else 0), w

        for m, members, objective, w in parents(sets, evaluate, 1.0, label):
            certs.extend(
                [label, m.label, i, format(v, ".17g")]
                for i, v in enumerate(w)
                if v != 0
            )
            contents.extend([label, x, m.label] for x in members)
        print(label, len(obs), q, counts, flush=True)
    write(b.args.out / "marginal_members.csv", "group model family", contents)
    write(
        b.args.out / "power_examples.csv",
        "group omit_lya exponent amplitude chi2",
        examples,
    )
    write(
        b.args.out / "marginal_box.csv",
        "group index release z value variance inverse q low high",
        meas,
    )
    write(b.args.out / "marginal_vectors.csv", "group model index w", certs)
    write(
        b.args.out / "marginal_fit.csv",
        "group model result method objective violation amplitude h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        verdicts,
    )


if __name__ == "__main__":
    run(Bench(options()))
