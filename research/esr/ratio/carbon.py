"""C IV forest cross-correlations as separate volume-distance checks."""

import numpy as np
from scipy.stats import norm

from direct import fieller, limits
from joint import MAIN, Bench, load_results
from lightcone import distance
from releases import FOCUS, LOW, options, paper, prior, require, write
from tracers import dr1_angular


def observations(args):
    require(
        paper(args, "2601.08103v1", [14]),
        ["1.47", "24.6", "1.0", "1.92", "30.3", "0.9", "2.5", "4.2"],
    )
    require(paper(args, "2503.14738v3", [14]), ["0.706", "16.050", "0.110"])
    return (np.array([1.47, 1.92]), np.array([24.6, 30.3]), np.array([1.0, 0.9]))


def relative_distances(b, critical):
    z = (LOW, 1.47)
    for k in ("pp", "hoyt", "union18"):
        for free in [False] if k == "union18" else [False, True]:
            e = distance(b.sn[k], z, 0.43 if k == "union18" else 0.32, free)
            bounds = np.exp(
                e.y + np.array([-1, 1]) * critical * e.sigma - [e.bias_max, e.bias_min]
            )
            yield k + ("_free" if free else ""), np.exp(e.y), bounds
    for label, g in dr1_angular(b.args):
        j = [-1, 1]
        if not np.array_equal(g.z[j], [1.49, 0.71]):
            raise ValueError("angular coordinates")
        angular = fieller(g.y[j], g.cov[np.ix_(j, j)], critical**2, rho=-1.0)

        # For u<v and 0<=s<=2, u/v <= D_M(u)/D_M(v) <= (u/v)*(1+v)/(1+u).
        def f(u, v):
            return (u / v) * np.array([1, (1 + v) / (1 + u)])

        bounds = angular * f(1.47, 1.49) / f(LOW, 0.71)[::-1]
        yield "dr1_" + label, "", bounds


def run(b):
    z, y, s = observations(b.args)
    rows = []
    for sample in MAIN:
        old = prior(sample.replace("des", "des_late"))
        for k, r in old.items():
            inv, I = r.values(z)
            f = np.cbrt(z * I**2 * inv)
            t = f[1] / f[0]
            chi = (y[1] - t * y[0]) ** 2 / (s[1] ** 2 + (t * s[0]) ** 2)
            rows.append([sample, "absent_rulers", k, "", "", "", "", t, chi])
        for case in ("absent_pair", "expanded"):
            fits = load_results(b.args.out, sample, case, b.panel(sample, case))
            for k, r in fits.items():
                inv, I = r.model.evaluate(z, r.theta)
                f = r.amp[0] * np.cbrt(z * I**2 * inv)
                diff = (f - y) / s
                t = f[1] / f[0]
                chi = (y[1] - t * y[0]) ** 2 / (s[1] ** 2 + (t * s[0]) ** 2)
                rows.append([sample, case, k, *f, *diff, t, chi])
    write(
        b.args.out / "carbon.csv",
        "sample fitted model DV_147 DV_192 pull_147 pull_192 ratio ratio_chi2_zero_corr",
        rows,
    )
    write(
        b.args.out / "carbon_focus.csv",
        "sample fitted model DV_147 DV_192 pull_147 pull_192 ratio ratio_chi2_zero_corr",
        [r for r in rows if r[2] in FOCUS],
    )
    # Union bound over the two marginal ratios. Gaussian working model only.
    critical = norm.ppf(1 - 0.05 / 4)
    v = y[0] / 16.05
    volume = fieller(
        [y[0], 16.05], np.diag(np.square([s[0], 0.110])), critical**2, rho=-1.0
    )
    combos = []
    for survey, d, bounds in relative_distances(b, critical):
        estimate = LOW / z[0] * v**3 / d**2 if d else ""
        native = LOW / z[0] * volume**3 / bounds[::-1] ** 2
        target = native * limits((LOW, z[0]))
        combos.append([survey, *volume, d, *bounds, estimate, *native, *target])
    write(
        b.args.out / "carbon_ratio.csv",
        "distance V_low V_high D D_low D_high plugin native_low native_high target_low target_high",
        combos,
    )


if __name__ == "__main__":
    run(Bench(options()))
