"""Condition separately on gas-pressure and three angular-distance reductions."""

import numpy as np

from gas_data import distances, pressure
from gas_fraction import histories, observables
from gas_wan import Mixture, policy, pressure_fit
from releases import MODELS, options, write

PUBLISHED = {"hydro": (76.9, 31.6), "cut": (77.6, 53.9), "isothermal": (73.7, 53.1)}
RANDOM = 0.15**2 + 2 * 0.08**2 + 0.02**2
EXTRA = 2 * 0.01**2
REF = [70.0, 0.3]
CONVENTIONS = {
    "split": (False, RANDOM, 0.0),
    "mean": (True, RANDOM, 0.0),
    "bounded": (False, RANDOM, 0.02),
    "table_split": (False, RANDOM + EXTRA, 0.0),
    "table_mean": (True, RANDOM + EXTRA, 0.0),
}
PRESSURE = [
    ("full", 0.13),
    ("clean", 0.13),
    ("zero", 0.13),
    ("full", 0.09),
    ("full", 0.17),
]


def fit_d(D, source, mode):
    avg, extra, box = CONVENTIONS[mode]
    center, lo, hi = source.T
    if avg:
        lo = hi = (lo + hi) / 2
    vu, vl = hi**2 + extra * center**2, lo**2 + extra * center**2
    L, U = (1 - box) * center, (1 + box) * center

    def residual(scale):
        pred = D * scale[:, None]
        r = pred - np.clip(pred, L, U)
        w = np.where(r >= 0, 1 / vu, 1 / vl)
        return r, w

    left = np.min(L / D, axis=1)
    right = np.max(U / D, axis=1)
    for _ in range(52):
        mid = 0.5 * (left + right)
        r, w = residual(mid)
        positive = np.sum(D * r * w, axis=1) > 0
        left = np.where(positive, left, mid)
        right = np.where(positive, mid, right)
    r, w = residual(mid)
    fixed, precision = residual(np.ones_like(mid))
    if max(abs(np.sum(D * r * w, axis=1))) > 1.0e-8:
        raise ValueError("distance profile")
    return mid, np.sum(r * r * w, axis=1), np.sum(fixed**2 * precision, axis=1)


def fit_p(p, m, D, ref, tag, s):
    ids = policy(p, tag)
    b = 0.0 if tag == "zero" else 0.09
    x = (np.log(p.measurement) - np.log1p(p.alpha * b) + 0.5 * np.log(D / ref))[:, ids]
    grid = np.linspace(-3.0, 3.0, 4001)
    curves = m.interpolant(s, grid, ids)

    def loss(B, nu=0):
        y = x - B[:, None]
        return (
            -2 * (-1) ** nu * sum(f(r, nu=nu) for f, r in zip(curves, y.T, strict=True))
        )

    # Bracket the single change of sign. Test all grid cells, including tails.
    vals = np.linspace(-1.0, 1.0, 101)
    score = np.array([loss(np.full(len(D), b), 1) for b in vals])
    if not (
        np.all(np.isfinite(score))
        and np.all(score[0] < 0)
        and np.all(score[-1] > 0)
        and np.all(np.diff((score > 0).astype(int), axis=0) >= 0)
    ):
        raise ValueError("pressure bracket")
    j = np.argmax(score > 0, axis=0)
    low, high = vals[j - 1], vals[j]
    for _ in range(38):
        c = (low + high) * 0.5
        pos = loss(c, 1) > 0
        low = np.where(pos, low, c)
        high = np.where(pos, c, high)
    mask = np.arange(0, len(D), 199)
    y = loss(c)
    check = []
    for i in mask:
        v, t = pressure_fit(p, m, D[i], ref, tag, s)
        check.append([tag, s, i, c[i], t, y[i], v, abs(v - y[i])])
    if max(row[-1] for row in check) > 1e-7 or not np.all(loss(c, 2) > 0):
        raise ValueError("pressure check")
    return c, y, loss(np.full_like(c, 0.024)), check


def run(a):
    d, p = distances(a), pressure(a)
    labels = [["benchmark", "reference", "lcdm"]]
    scales = [70.0]

    def axis(z):
        return observables(MODELS["lcdm"], REF, z)[1]

    pressure_D = [axis(p.z)]
    catalog_D = [axis(d.z)]
    for stage, sample, k, m, t in histories(a):
        pressure_D.append(observables(m, t, p.z)[1])
        catalog_D.append(observables(m, t, d.z)[1])
        labels.append([stage, sample, k])
        scales.append(t[0])
    refs = {tuple(q[:2]): i for i, q in enumerate(labels) if q[2] == "lcdm"}
    idx = [refs.get(tuple(q[:2]), refs["continued", "des_step"]) for q in labels]
    m = Mixture(p)
    scans, tests = [], []
    for tag, s in PRESSURE:
        x, y, z, check = fit_p(p, m, np.array(pressure_D), pressure_D[0], tag, s)
        tests.extend(check)
        for i, j in enumerate(idx):
            scans.append(
                [
                    *labels[i],
                    tag,
                    s,
                    x[i],
                    y[i],
                    z[i],
                    *labels[j][:2],
                    y[i] - y[j],
                    z[i] - z[j],
                ]
            )
    write(
        a.out / "gas_wan_scan.csv",
        "stage sample model rule scatter intercept cost fixed ref_stage ref_sample delta delta_fixed",
        scans,
    )
    write(
        a.out / "gas_wan_check.csv",
        "rule scatter index intercept direct_intercept cost direct gap",
        tests,
    )
    raw = []
    for i, name in enumerate(p.names):
        q = 0.5 * np.log(p.distance[i] / pressure_D[0][i]) + np.log(p.measurement[i])
        for bias in (0.09, 0.10):
            inter = q - np.log1p(bias * p.alpha[i])
            raw.append(
                [
                    name,
                    p.z[i],
                    bias,
                    p.distance[i],
                    pressure_D[0][i],
                    inter,
                    p.distance[i] * np.exp(2 * (0.024 - inter)),
                ]
            )
    write(
        a.out / "gas_inversion.csv", "key z bT listed reference implied_bf from_R", raw
    )
    controls, profiles = [], []
    for plasma, Y in d.values.items():
        for mode in CONVENTIONS:
            D = np.array(catalog_D)
            audit = mode.startswith("table_")
            x, y, z = fit_d(D[:1] if audit else D, Y, mode)
            h0, v = PUBLISHED[plasma]
            controls.append(
                [plasma, mode, 70 / x[0], y[0], h0, v, 70 / x[0] - h0, y[0] - v]
            )
            if audit:
                continue
            for i, j in enumerate(idx):
                profiles.append(
                    [
                        *labels[i],
                        plasma,
                        mode,
                        x[i],
                        scales[i] / x[i],
                        y[i],
                        z[i],
                        *labels[j][:2],
                        y[i] - y[j],
                        z[i] - z[j],
                    ]
                )
    write(
        a.out / "gas_benchmark.csv",
        "plasma errors h chi quoted_h quoted_chi delta_h delta_chi",
        controls,
    )
    write(
        a.out / "gas_sze.csv",
        "stage sample model plasma errors amplitude equivalent_h chi fixed ref_stage ref_sample delta delta_fixed",
        profiles,
    )
    print(
        len(scans),
        "pressure profiles and",
        len(profiles),
        "distance profiles including controls",
    )


if __name__ == "__main__":
    run(options())
