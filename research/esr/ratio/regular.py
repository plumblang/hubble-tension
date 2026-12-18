"""Regular dust + Lambda mode and sensitivity to prehistory and velocity reductions."""

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import chi2

from cluster_fit import table
from forest_ratio import aspect, invert
from forest_ratio import cases as forests
from growth_intersection import CUTS, IDS, PV, Z, cases, design, solve
from pv_data import DATA
from regular_proof import GRID, N, coefficients
from releases import Library, options, write
from tracers import wiggle_cov

# isort: split
from growth import START


def regular(d, z):
    if not 0 < d <= 1 or z < 0:
        raise ValueError("dust plus nonnegative Lambda")
    a = 1 / (1 + z)
    e = np.sqrt(d / a**3 + 1 - d)
    om = d / a**3 / e**2
    I = quad(
        lambda x: (x / (d + (1 - d) * x**3)) ** 1.5, 0, a, epsabs=1e-13, epsrel=1e-13
    )[0]
    D = 2.5 * d * e * I
    return D, 2.5 * a * om - 1.5 * om * D


def bracket(d, z):
    a = 1 / (1 + z)
    t = (1 - d) / (1 + d * ((1 + z) ** 3 - 1))
    b = np.array(list(map(float, coefficients(N + 1))))
    lo = (1 - t) * (1 + 1.5 * b[:-1] @ t ** np.arange(1, N + 1))
    return a * np.array([lo, lo + 1.5 * b[-1] * t ** (N + 1)])


def necessary(d, g, local=PV["said"], cutq=CUTS["qso"], cuts=CUTS["said"]):
    # Relax the ruler completely. Require only the AP ratio in the QSO block.
    z, mean, sd = local
    hi = 1.48
    E = lambda x: np.sqrt(1 + d * ((1 + x) ** 3 - 1))
    f = E(hi) * quad(lambda x: 1 / E(x), 0, hi, epsabs=1e-13, epsrel=1e-13)[0]
    v = np.array([1, -f, 0])
    m = v @ g.y
    var = v @ g.cov @ v
    cov = g.cov[2] @ v
    budget = cutq - m * m / var
    if budget <= 0:
        raise ValueError("geometry alone")
    qmin = g.y[2] - m * cov / var - np.sqrt(budget * (g.cov[2, 2] - cov * cov / var))
    smax = mean + sd * np.sqrt(cuts)
    predicted = regular(d, hi)[1] / regular(d, z)[1]
    return f, qmin, smax, predicted, qmin / smax, qmin / predicted - smax


def amplitude(blocks, ray, budgets):
    lo, hi = 0.0, np.inf
    labels = ["zero", "infty"]
    values = []
    for name, M in blocks.items():
        r = M[:, :2] @ ray
        c = M[:, 2]
        den = r @ r
        mid = -r @ c / den
        spare = budgets[name] - np.linalg.norm(mid * r + c) ** 2
        if spare < 0:
            return ["outside", "", "", name, name]
        half = np.sqrt(spare / den)
        lower, upper = mid - half, mid + half
        if lower > lo:
            lo = lower
            labels[0] = name
        if upper < hi:
            hi = upper
            labels[1] = name
        values.append((r, c, budgets[name]))
    if hi >= lo:
        at = (lo + hi) / 2
        if any(np.linalg.norm(at * r + c) ** 2 > k + 1e-8 for r, c, k in values):
            raise ValueError("invalid amplitude")
    return ["inside" if hi >= lo else "outside", lo, hi, *labels]


def run(a):
    lib = Library(a.std)
    obs = {k: lib.block(n) for k, n in IDS.items()}
    g = obs["qso"]
    w = wiggle_cov(a)
    combined = next(f for f in forests(a) if f.name == "combined")
    low = invert(combined.bounds(3)[0])
    root = brentq(lambda d: necessary(d, g)[-1], 0.25, 0.30)
    rows = []
    for name, d in [
        ("forest", low),
        (
            "smooth",
            invert(next(c for c in forests(a) if c.name == "smooth").bounds(3)[0]),
        ),
        ("contact", root),
        *[
            (r["sample"], float(r["shape"]))
            for r in table(a.out / "published_fit.csv")
            if r["model"] == "lcdm"
        ],
        *[("edge_" + str(i), float(x)) for i, x in enumerate(GRID) if float(x) <= 0.32],
    ]:
        f, q, s, pred, need, excess = necessary(d, g)
        pull = (combined.y[0] - aspect(d)) / np.sqrt(combined.cov[0, 0])
        rows.append([name, d, aspect(d), pull, f, q, s, pred, need, excess])
    write(
        a.out / "regular_limits.csv",
        "case d forest pull ap_qso min_qso max_said prediction required shift_said",
        rows,
    )
    data = {r[0]: r[4:7] for r in DATA if r[0].startswith("stiskalek_6df")}
    initial = []
    lcdm = []
    for tag, s, k, law, bg in cases(a):
        now, v, blocks = design(bg, obs, w)
        variants = {
            "said": PV["said"],
            "said_half": PV["said"],
            "said_nonlinear": (0.035, 0.311, 0.027),
            "omit": None,
            **data,
        }
        if k == "lcdm":
            d = bg.r.theta[1]
            D, U = regular(d, np.expm1(-START))
            ray = np.array([D, U]) / regular(d, 0)[0]
            ref = np.array([regular(d, z)[1] for z in Z]) / regular(d, 0)[0]
            if np.max(abs(v @ ray - ref)) > 1e-9 or abs(now @ ray - 1) > 1e-9:
                raise ValueError("integral versus growth equation")
        for variant, local in variants.items():
            tests = blocks.copy()
            if local is not None:
                z, y, sd = local
                if Z[np.searchsorted(Z, z)] != z:
                    raise ValueError("local redshift")
                tests["said"] = np.array([np.r_[v[np.searchsorted(Z, z)], -y] / sd])
            else:
                del tests["said"]
            for wide in (False, True):
                f = solve(
                    tests, wide=wide, cone=(0.5 if variant == "said_half" else 0.0, 1.0)
                )
                init = f.initial
                tight = "|".join(
                    n
                    for n, u in zip(tests, f.chi / f.budget, strict=True)
                    if u > f.maximum - 1e-6
                )
                mask = "wide" if wide else "nominal"
                if f.lower <= 1 <= f.maximum:
                    raise ValueError("unresolved")
                initial.append(
                    [
                        tag,
                        s,
                        k,
                        law,
                        variant,
                        mask,
                        "inside" if f.maximum < 1 else "outside",
                        f.maximum,
                        f.lower,
                        tight,
                        init[1] / init[0],
                        now @ init,
                    ]
                )
                if k == "lcdm" and variant != "said_half":
                    budgets = {
                        n: chi2.isf(0.0027 / 6, len(x)) if wide else CUTS[n]
                        for n, x in tests.items()
                    }
                    lcdm.append(
                        [s, variant, mask, d, U / D, *amplitude(tests, ray, budgets)]
                    )
    write(
        a.out / "regular_initial.csv",
        "stage sample model law local limits status max_cost lower tight f sigma8",
        initial,
    )
    write(
        a.out / "regular_amplitude.csv",
        "sample local limits d f status lo hi lower_active upper_active",
        lcdm,
    )


if __name__ == "__main__":
    run(options())
