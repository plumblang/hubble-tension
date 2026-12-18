"""How closely can a flat dust+vacuum history mimic a whole curve of ages?"""

import csv
from fractions import Fraction as F

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import brentq, minimize_scalar, root

from histories import menu
from observations import K, options, write
from search import Study, PANELS

DOMAINS = dict(
    full=(0.0, 2.5),
    wide=(0.1, 2.3),
    high=(1.8, 2.2),
    nearby=(0.05, 0.18),
    stacks=(0.35, 0.81),
)
NODES, WEIGHTS = np.polynomial.legendre.leggauss(48)


def read(out, stem):
    with (out / (stem + ".csv")).open() as f:
        return list(csv.DictReader(f))


def area(z, m, b=0, *, start=0, clock=True):
    half = (np.atleast_1d(z)[:, None] - start) / 2
    u = start + half * (1 + NODES)
    s = (1 + u) ** 3 - 1
    f = half / np.sqrt(1 + m * s + b * u / (1 + u))
    return (f / (1 + u) if clock else f) @ WEIGHTS


def parameters(out, key):
    r = next(r for r in read(out, "roots/" + key) if r["model"] == "p2_17")
    return tuple(F(r[k]) for k in ("h", "b1", "b2", "amp"))


def proxy(m, b, z1, z2):
    # Choose the two derivative crossings exactly. Inputs are fractions.
    u, v = 1 + z1, 1 + z2
    r = b / (u * v * (u * u + u * v + v * v))
    p2 = 1 / (1 + b * z1 / u - r * (u**3 - 1))
    return p2 * (m + r), p2


def alternating(m, b, a, d):
    """Find the two interior extrema. Reconstruct the exact sign polynomial later."""

    def ages(z, m, b=0):
        return area(z, m, b, start=a)

    z = np.linspace(a, d, 4)
    t = ages(z, m, b)

    def difference(lam):
        u = ages(z, lam)
        return (t[2] - t[0]) * (u[3] - u[1]) - (u[2] - u[0]) * (t[3] - t[1])

    lam = brentq(difference, 0.01, 0.95)
    p = t[2] / ages(z, lam)[2]

    def turn(z):
        s = (1 + z) ** 3 - 1
        return 1 + lam * s - p * p * (1 + m * s + b * z / (1 + z))

    centre = (p * p * b / (3 * (lam - p * p * m))) ** 0.25 - 1
    initial = [brentq(turn, a, centre), brentq(turn, centre, d)]

    def equations(locations):
        x, y = locations
        v = np.array([x, y, d])
        ml, p2 = proxy(m, b, x, y)
        r = ages(v, m, b) - np.sqrt(p2) * ages(v, ml)
        return np.array([r[1], r[0] - r[2]])

    result = root(equations, initial, tol=1e-11)
    x, y = result.x
    if not a < x < y < d or max(abs(result.fun)) > 1e-12:
        raise ValueError("alternation failed")
    return F(f"{x:.9f}"), F(f"{y:.9f}")


def witnesses(study):
    rows = []
    base = menu()["lcdm"]
    for key in ("des", "des_step"):
        h, m, b, _ = parameters(study.args.out, key)
        panel = study.panel(PANELS[key])
        best = panel.fit(base)
        for region, (a, d) in DOMAINS.items():
            x, y = alternating(float(m), float(b), a, d)
            lam, p2 = proxy(m, b, x, y)
            z = np.array([a, float(x), float(y), d])
            ratio = np.sqrt(float(p2))
            hh = float(h) / ratio
            t = 1000 * K / float(h) * area(z, float(m), float(b), start=a)
            q = 1000 * K / hh * area(z, float(lam), start=a)
            r = t - q
            v = np.array([hh, float(lam)])
            lo, hi, _ = base.box()
            if not np.all((lo <= v) & (v <= hi)) or min(r[1], r[3]) <= max(r[0], r[2]):
                raise ValueError((region, r))
            target = panel.result(base, v)
            if not target.ok or abs(panel.sn.direct(base, v)[0] - target.sn) > 1e-6:
                raise ValueError("fixed reference")
            lower = (min(r[1], r[3]) - max(r[0], r[2])) / 2
            upper = np.ptp(r) / 2
            rows.append(
                [
                    key,
                    region,
                    *z,
                    float(m),
                    float(b),
                    float(h),
                    float(lam),
                    hh,
                    *np.diff(t),
                    *np.diff(q),
                    *r[1:],
                    lower,
                    upper,
                    upper / 2,
                    target.chi - best.chi,
                    target.offset,
                ]
            )
    write(
        study.args.out / "age_envelopes.csv",
        "panel region start z1 z2 end alpha beta H0 null_m null_H0 d1 d2 d3 null_d1 null_d2 null_d3 r1 r2 r3 lower_Myr upper_Myr age_radius_Myr null_training_cost null_step",
        rows,
    )


def samples(study):
    out = study.args.out
    rows = read(out, "wang_bins")

    def values(col):
        return np.array([float(r[col]) for r in rows])

    z = values("z4")
    y = -values("t4")
    groups = np.repeat([0, 1], 4)
    resampled = np.array(
        [
            [float(r["age" + str(i)]) for i in range(8)]
            for r in read(out, "wang_cov")
            if r["method"] == "reselect"
        ]
    )
    for label, C in (("paper", np.diag(values("s4") ** 2)), ("resampled", resampled)):
        for tag, ids in (
            ("low", np.arange(4)),
            ("high", np.arange(4, 8)),
            ("both", np.arange(8)),
        ):
            yield (
                "wang_" + label + "_" + tag,
                z[ids],
                y[ids],
                C[np.ix_(ids, ids)],
                groups[ids],
                True,
            )
    for key in ("release", "chain"):
        s = [
            r
            for r in read(out, "stack_selection")
            if int(r["used"])
            and (key == "release" or r["stack"] != "vd320355_stack0054")
        ]
        z, y, e = np.array([[float(r[k]) for k in ("z", "t", "dt")] for r in s]).T
        ids = np.array([r["stack"].split("_")[0] for r in s])
        yield "stacks_" + key, z, -y, np.diag(e * e), ids, True
    b = study.bao.subset(study.bao.role == "bao.d_m_over_r_d")
    yield "transverse", b.z, b.y, b.cov, None, False
    yield "transverse_differences", b.z, b.y, b.cov, np.zeros(len(b.z)), False


def profile(z, y, C, groups, clock):
    # Marginalize a constant formation time for each stellar population.
    W = solve_triangular(np.linalg.cholesky(C), np.eye(len(C)), lower=True)
    if groups is not None:
        X = np.array([groups == g for g in np.unique(groups)]).T
        q = np.linalg.qr(W @ X, mode="complete")[0]
        W = q[:, X.shape[1] :].T @ W
        if np.max(abs(W @ X)) > 1e-11:
            raise ValueError("group offsets")
    data = W @ y

    def f(m, b):
        return W @ area(z, m, b, clock=clock)

    def score(mean, m, b=0):
        v = f(m, b)
        fit = (v @ mean) / (v @ v)
        if fit <= 0:
            raise ValueError("positive normalization required")
        r = mean - fit * v
        return float(r @ r), fit

    def closest(mean):
        sol = minimize_scalar(
            lambda m: score(mean, m)[0],
            bounds=(0.01, 0.95),
            method="bounded",
            options={"xatol": 1e-12},
        )
        if not sol.success:
            raise ValueError(sol.message)
        return min((*score(mean, m), m) for m in (sol.x, 0.01, 0.95))

    return data, f, score, closest


def durations(study):
    output = []
    for sample, z, y, C, group, clock in samples(study):
        data, f, score, closest = profile(z, y, C, group, clock)
        chi, scale, m = closest(data)
        for key in ("des", "des_step"):
            h, alpha, beta, amp = map(float, parameters(study.args.out, key))
            s = K / h if clock else amp
            alt = s * f(alpha, beta)
            actual, a = score(data, alpha, beta)
            d2, v, u = closest(alt)
            output.append(
                [
                    key,
                    sample,
                    len(y),
                    len(y) - len(data),
                    chi,
                    scale,
                    m,
                    actual,
                    a,
                    actual - chi,
                    s,
                    v,
                    u,
                    np.sqrt(d2),
                    float((data - alt) @ (data - alt)),
                ]
            )
    write(
        study.args.out / "age_shapes.csv",
        "panel sample n offsets null_chi2 null_scale null_alpha frozen_shape_chi2 profile_scale above_null expected_scale closest_scale closest_alpha distance frozen_point_chi2",
        output,
    )


if __name__ == "__main__":
    s = Study(options(), write_overlap=False)
    witnesses(s)
    durations(s)
