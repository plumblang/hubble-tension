"""Construct difficult pairs and a two-point lower bound on estimation error."""

import csv
from dataclasses import replace

import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import minimize
from scipy.stats import norm

from observations import K, options, write
from shape import derivative_matrix
from physics import partition
from histories import basis, menu, T, W
from search import Study, PANELS
from fitting import MAG
from validation import fixed

LABELS = [f"b{i}_12_123456789abc" for i in range(6)]


def times(model):
    z = 1.8 + 0.4 * T
    return (K * 0.4 * W / (1 + z)) @ basis(z, model.p, model.n)[0]


def frozen(panel, ref):
    """Recover the columns projected out by the magnitude and ruler fits."""
    evaluate = panel.pool.at(ref.model)
    regular = panel.predictor(ref.model)
    phot, ruler = panel.sn, panel.bao
    mag = np.array([ref.intercept, ref.offset][: phot.k])
    R = np.linalg.qr(phot.WX, mode="r")

    def operator(t):
        r, d, dr, dI = evaluate(t)
        y, J = regular(t)
        idx = panel.s
        u = d[idx]
        _, _, beta = phot.transform(t, u, dI[idx])
        dm = -phot.nuis[:, :-2] @ (MAG * dI[idx] / u[:, None])
        if phot.ladder:
            dm[:, 0] += phot.nuis[:, -2] * MAG / t[0]
        idx = panel.b
        g, dg = ruler.prediction(r[idx], d[idx], dr[idx], dI[idx])
        y[-len(g) :] = ref.amp[0] * (ruler.block.W @ g) - ruler.yw
        J[-len(g) :] = ref.amp[0] * (ruler.block.W @ dg)
        return np.r_[y, R @ (beta - mag)], np.vstack([J, R @ dm])

    return operator


def rules(m, capped):
    V = derivative_matrix(m.p, m.n)
    if not capped:
        return V
    # Bound d ln H / d ln(1+z) above by two. Enforce 2q - D on
    # eight subintervals while keeping the original monotonicity certificate.
    B = partition(m.n, 8).reshape(-1, m.n + 1)
    return np.vstack([V, B @ (2 * np.eye(m.n + 1) - V)])


def difficult(panel, ref, common, distance, capped):
    m = ref.model
    V = rules(m, capped)
    lo, hi, scale = m.box()
    if common:
        lo[0] = hi[0] = scale[0] = ref.theta[0]
    D = V * scale
    D[:, 0] = 0.0
    op = frozen(panel, ref) if common else panel.predictor(m)
    c = times(m)
    k = len(scale)
    state = None

    def quantities(u):
        nonlocal state
        if state is None or not np.array_equal(state[0], u):
            t = u.reshape(2, k) * scale
            (a, ja), (b, jb) = map(op, t)
            ja, jb = ja * scale, jb * scale
            ceiling = ref.chi + 9
            val = np.r_[
                ceiling - a @ a,
                ceiling - b @ b,
                distance**2 - (b - a) @ (b - a),
                *(V @ m.coefficients(x) - 1e-6 for x in t),
            ]
            jac = np.vstack(
                [
                    -2 * block_diag(a @ ja, b @ jb),
                    2 * np.r_[(b - a) @ ja, (a - b) @ jb],
                    block_diag(D, D),
                ]
            )
            state = u.copy(), val, jac
        return state[1:]

    def tau(v):
        x = v * scale
        t = c @ m.coefficients(x) / x[0]
        return t, np.r_[-t / v[0], c[1:] * scale[1:] / x[0]]

    def objective(u):
        a, b = tau(u[:k]), tau(u[k:])
        return a[0] - b[0], np.r_[a[1], -b[1]]

    bounds = list(zip(lo / scale, hi / scale, strict=True)) * 2
    constraints = dict(
        type="ineq", fun=lambda u: quantities(u)[0], jac=lambda u: quantities(u)[1]
    )
    start = np.tile(ref.theta / scale, 2)
    opt = minimize(
        objective,
        start,
        method="SLSQP",
        jac=True,
        bounds=bounds,
        constraints=constraints,
        options={"ftol": 1e-10, "maxiter": 1500},
    )
    if min(quantities(opt.x)[0]) < -1e-6 or opt.fun >= 0:
        raise ValueError((opt.message, min(quantities(opt.x)[0])))
    points = []
    for x in opt.x.reshape(2, k) * scale:
        r = panel.result(m, x)
        if common:
            r = replace(r, intercept=ref.intercept, offset=ref.offset, amp=ref.amp)
        points.append(r)
    return points, opt.message


def verify(panel, pair, ref, common, capped=False):
    # Always recompute in the original unbinned measurement space.
    weights = panel.sn.sn.W, panel.cc.W, panel.bao.block.W
    dv = [[W @ y for W, y in zip(weights, fixed(panel, r), strict=True)] for r in pair]
    norms = [np.linalg.norm(np.concatenate(y)) ** 2 for y in dv]
    diffs = [np.linalg.norm(b - a) ** 2 for a, b in zip(*dv, strict=True)]
    d = np.sqrt(sum(diffs))
    short, long = [r.model.elapsed(r.theta) for r in pair]
    if common:
        for r in pair:
            if (r.theta[0], r.intercept, r.offset, r.amp[0]) != (
                ref.theta[0],
                ref.intercept,
                ref.offset,
                ref.amp[0],
            ):
                raise ValueError("calibration drift")
    if max(norms) > ref.chi + 9.00001 or short >= long:
        raise ValueError("unbinned loss or pairing")
    if ref.model.n:
        op = frozen(panel, ref) if common else panel.predictor(ref.model)
        a, b = [op(r.theta)[0] for r in pair]
        if (
            abs(np.linalg.norm(a - b) - d) > 1e-6
            or max(abs(a @ a - norms[0]), abs(b @ b - norms[1])) > 1e-6
        ):
            raise ValueError("mean mismatch")
        V = rules(ref.model, capped)
        for r in pair:
            if min(V @ r.model.coefficients(r.theta)) < 1e-7:
                raise ValueError("monotonicity")
    return [
        ref.chi,
        *norms,
        short,
        long,
        (long - short) / 2,
        *diffs,
        d,
        norm.cdf(-d / 2),
    ]


def main():
    args = options()
    study = Study(args)
    with (args.out / "ranges.csv").open() as source:
        rows = list(csv.DictReader(source))
    comparisons, points = [], []
    for name in ("des", "des_step", "pp", "pp_ceph"):
        panel = study.panel(PANELS[name])
        ref = panel.fit(menu()["lcdm"])
        t = ref.model.elapsed(ref.theta)
        scaled = [
            panel.result(ref.model, ref.theta * [t / (t + dt), 1])
            for dt in (-0.046, 0.046)
        ]

        def add(pair, tag, common, limit, status):
            summary = verify(panel, pair, ref, common, tag.endswith("_cap"))
            if limit and summary[-2] > limit + 1e-5:
                raise ValueError("distance")
            comparisons.append([name, ref.model.label, tag, limit, *summary, status])
            for side, r in zip(["short", "long"], pair, strict=True):
                points.append(
                    [
                        name,
                        tag,
                        limit,
                        side,
                        r.model.label,
                        r.intercept,
                        r.offset,
                        r.amp[0],
                        *[format(y, ".17g") for y in r.theta],
                        *([""] * (13 - len(r.theta))),
                    ]
                )
            print(
                name,
                ref.model.label,
                tag,
                limit,
                *(round(y, 5) for y in summary),
                flush=True,
            )

        if not panel.sn.ladder:
            add(scaled, "scale", False, 0, "analytic")
        for label in LABELS:
            (row,) = [
                r
                for r in rows
                if r["panel"] == name
                and r["model"] == label
                and r["edge"] == "best"
                and int(r["constrained"])
            ]
            ref = panel.result(
                menu()[label],
                np.array(
                    [float(row["h"]), *[float(row[f"q{j}"]) for j in range(1, 13)]]
                ),
            )
            for common in (False, True):
                for distance in (1.0, 2.0, 3.2):
                    for cap in (False, True):
                        pair, status = difficult(panel, ref, common, distance, cap)
                        tag = ("fixed" if common else "free") + ("_cap" if cap else "")
                        add(pair, tag, common, distance, status)
    write(
        args.out / "errors.csv",
        "panel model choice limit best short_chi2 long_chi2 short_Gyr long_Gyr radius_Gyr d2_sn d2_cc d2_bao d min_error status",
        comparisons,
    )
    write(
        args.out / "alternatives.csv",
        "panel choice limit side model mag step amp h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        points,
    )


if __name__ == "__main__":
    main()
