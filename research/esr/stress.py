"""Exploratory only. No change to the published scores."""

from itertools import combinations
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import quad
from reproduce import Sample, LOG, rate, arguments, fit_tables
from inputs import write

K = 648000 / np.pi * 149597870700 / 1e6 / 31557600
FLOOR = 13.61 - 0.23 - 3 * 0.25
# Positive, increasing branches, conditional on continuation to early times.
BOX = {
    "lcdm": [(10, 12000), (10, 12000)],
    "fluid": [(10, 12000), (10, 12000), (0.5, 6)],
    "powerlaw": [(100, 15000), (0.5, 5)],
    "stretch": [(100, 15000), (0.05, 0.6)],
    "indexpower": [(100, 15000), (0.05, 2)],
    "exponential": [(10, 15000), (0.05, 0.9)],
    "doubleexp": [(10, 15000), (1.01, 1.5)],
    "coast": [(100, 15000)],
    "cubic": [(100, 15000)],
    "selfpower": [(100, 15000)],
}


def gl(n, edges):
    x, w = np.polynomial.legendre.leggauss(n)
    half = np.diff(edges)[:, None] / 2
    return (np.asarray(edges[:-1])[:, None] + half * (x + 1)).ravel(), (
        w * half
    ).ravel()


T, W = gl(32, [0, 1, 2, 3, 4, 5, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128])


def elapsed(name, p, t=T, w=W):
    # t=ln(1+z). Beyond float range nested exponentials give vanishing 1/H.
    with np.errstate(over="ignore"):
        return K * (w @ np.exp(-0.5 * LOG[name](np.exp(t), p)))


def panel(name, p):
    # log H is convex in t for these branches. Bound the discarded integral
    # by extending the last secant, which undershoots log H on the right.
    for n in range(4, 1025):
        t = n / 4
        lo, hi = 0.5 * LOG[name](np.exp(np.array([t - 0.25, t])), p)
        if hi > 16 and hi > lo:
            tail = K * np.exp(-hi) / ((hi - lo) * 4)
            if tail < 0.0001:
                break
    else:
        raise ValueError("No small tail")
    count = max(8, int(np.ceil(t)))
    approx = elapsed(name, p, *gl(8, np.linspace(0, t, count + 1)))
    exact, err = quad(
        lambda u: K * np.exp(-0.5 * LOG[name](np.exp(u), p)),
        0,
        t,
        epsabs=1e-10,
        epsrel=1e-11,
    )
    if max(abs(exact - approx) + tail + err, abs(elapsed(name, p) - approx)) > 0.0005:
        raise ValueError((name, t, approx, exact, tail))
    return count, t, approx, tail


def age_profile(sample, name, p, step):
    # Minimize training loss required to meet the age floor. An optional
    # survey offset is profiled analytically for every trial history.
    direction = sample.white @ sample.survey

    def objective(q):
        r = sample.residual("SN", name, np.exp(q))
        off = -(direction @ r) / (direction @ direction) if step else 0.0
        r = r + direction * off
        return r @ r, off

    def constraint(q):
        return elapsed(name, np.exp(q)) - FLOOR

    start = np.log(p)
    best = objective(start)[0]
    if constraint(start) >= 0:
        return p, 0.0, objective(start)[1]
    bounds = np.log(BOX[name])
    results = []
    for scale in (1.0, 0.8, 0.5):
        q = start.copy()
        q[0] += np.log(scale)
        if name in ("lcdm", "fluid"):
            q[1] += np.log(scale)
        res = minimize(
            lambda q: (objective(q)[0] - best) / 100,
            q,
            bounds=bounds,
            constraints={"type": "ineq", "fun": constraint},
            method="SLSQP",
            jac="3-point",
            options={"ftol": 1e-10, "maxiter": 300},
        )
        if res.success and constraint(res.x) >= -1e-7:
            results.append(res)
    if not results or np.ptp([r.fun for r in results]) > 1e-4:
        raise ValueError((name, results, res))
    q = min(results, key=lambda r: r.fun).x
    val, off = objective(q)
    return np.exp(q), val - best, off


def contrasts(sample):
    # All equal-CID contrasts with LOSS2, including their shared rows.
    ids = sample.sn["CID"]
    pairs = [
        (j, k)
        for j in np.flatnonzero(sample.survey)
        for k in np.flatnonzero((ids == ids[j]) & (sample.survey == 0))
    ]
    d = np.zeros((len(pairs), len(ids)))
    for i, (j, k) in enumerate(pairs):
        d[i, j], d[i, k] = 1.0, -1.0
    if (
        len(pairs) != 65
        or len({ids[j] for j, k in pairs}) != 51
        or np.any(d @ sample.x)
    ):
        raise ValueError("Unexpected same-event contrasts")
    cov = d @ sample.cov @ d.T
    w = np.linalg.solve((cov + cov.T) / 2, np.ones(len(d)))
    return w @ (d @ sample.sn["MU_SH0ES"]) / w.sum(), 1 / np.sqrt(w.sum())


def probes(name, p):
    intervals = [
        elapsed(name, p, *gl(8, np.log(x))) for x in ([2.14, 2.36], [2.18, 2.34])
    ]
    return [*intervals, *rate(name, np.array([2.26, 3.0, 3.25]), p), elapsed(name, p)]


def intercept(sample, fits, out):
    # In the one-parameter SN winner H(x) = H0 f(x). Its age fixes an upper
    # limit on H0. Both quadratic minima below are then analytic projections.
    model = "selfpower"
    sn = np.sqrt(fits["SN", model][0])
    limit = sn * elapsed(model, [sn**2]) / FLOOR
    shape = rate(model, sample.ccx, [1.0])
    cc = (shape / sample.s) @ (sample.h / sample.s) / np.sum((shape / sample.s) ** 2)
    rows = []
    for case, h in [("SN", sn), ("CC", cc), ("floor", limit)]:
        zero = 5 * np.log10(h / sn)
        r = sample.residual("SN", model, [h * h])
        free = sample.residual("SN", model, [h * h], zero=zero)
        clocks = sample.residual("CC", model, [h * h])
        rows.append(
            [
                case,
                h,
                elapsed(model, [h * h]),
                zero,
                r @ r,
                free @ free,
                clocks @ clocks,
            ]
        )
    write(
        out / "intercept.csv",
        "point H0 Gyr zero_mag fixed_SN_chi2 free_SN_chi2 CC_chi2",
        rows,
    )


def run(sample, fits, cache, out):
    intercept(sample, fits, out)
    screens, profiles, cal, pairs = [], [], [], []
    for scenario in ["fixed", "loss2"]:
        for name in LOG:
            use_step = scenario == "loss2"
            if use_step:
                p, nll, step = sample.fit("SN", name, True)
            else:
                p = fits["SN", name]
                r = sample.residual("SN", name, p)
                nll, step = r @ r / 2, 0.0
            age = elapsed(name, p)
            if np.any(p <= np.array(BOX[name])[:, 0]) or np.any(
                p >= np.array(BOX[name])[:, 1]
            ):
                raise ValueError(name)
            q, delta, beststep = age_profile(sample, name, p, use_step)
            panel(name, q)
            profiles.append(
                [
                    scenario,
                    name,
                    *q,
                    *([""] * (3 - len(q))),
                    beststep,
                    elapsed(name, q),
                    delta,
                    2 * nll + delta,
                ]
            )
            screens.append(
                [
                    scenario,
                    name,
                    *p,
                    *([""] * (3 - len(p))),
                    step,
                    nll,
                    rate(name, 1, p),
                    *probes(name, p),
                    "pass" if age >= FLOOR else "conflict",
                    delta,
                ]
            )
    for remap, s in [(False, sample), (True, Sample(cache, True))]:
        diff, sigma = contrasts(s)
        for name in LOG:
            p, nll, _ = s.fit("SN", name)
            q, nll2, step = s.fit("SN", name, True)
            cal.append(
                [
                    "alternative" if remap else "positional",
                    name,
                    nll,
                    nll2,
                    step,
                    diff,
                    sigma,
                    elapsed(name, p),
                    elapsed(name, q),
                ]
            )
    x = np.linspace(1, 3.26137, 1001)
    for m, n in combinations(LOG, 2):
        a, b = fits["SN", m], fits["SN", n]
        h1, h2 = rate(m, x, a), rate(n, x, b)
        diff = sample.white @ (sample.mu(m, a) - sample.mu(n, b))
        pairs.append([m, n, np.max(2 * abs(h1 - h2) / (h1 + h2)), diff @ diff])
    write(
        out / "screens.csv",
        "nuisance model a b d step_mag nll H0 dt_high dt_low H126 H200 H225 Gyr age_status age_refit_delta_chi2",
        screens,
    )
    write(
        out / "refits.csv",
        "nuisance model a b d step_mag Gyr delta_chi2 chi2",
        profiles,
    )
    write(
        out / "calibration.csv",
        "axes model nll nll_loss2 step_mag pairs_mag pairs_sigma_mag Gyr Gyr_loss2",
        cal,
    )
    write(
        out / "separation.csv",
        "first second max_frac_rate whitened_mu_squared",
        sorted(pairs, key=lambda r: r[-1]),
    )


if __name__ == "__main__":
    args = arguments()
    s = Sample(args.cache)
    fits = fit_tables(s, args.cache, args.out, args.offline)
    run(s, fits, args.cache, args.out)
