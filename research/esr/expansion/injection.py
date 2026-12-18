"""Measure the statistical cost of inverting noisy age differences before pooling."""

from dataclasses import replace
import numpy as np
from scipy.special import gammainc

from observations import K, options, write
from search import Study, PANELS
from histories import menu
from stacks import prediction
from wang import recover, EARLY, LATE, SEED, REPEATS, aggregate
from pooled import DIFF


def mass_weighted(age, tau):
    # Formed mass, no stellar mass loss. Plug-in at marginal median parameters.
    # u exp(-u/tau) on [0,age] gives <u> = 2 tau P(3,x)/P(2,x).
    x = age / tau
    return age - 2 * tau * gammainc(3, x) / gammainc(2, x)


def estimators(t, s, z, dt_ref, H, baseline):
    dt = t @ DIFF.T
    variance = s**2 @ (DIFF**2).T
    e = K * (z[LATE] - z[EARLY]) / (1 + (z[LATE] + z[EARLY]) / 2)
    w = dt**4 / e**2 / variance
    pooled = (dt**3 / e / variance).sum(axis=1) / w.sum(axis=1)
    se = 1 / np.sqrt(w.sum(axis=1))
    fixed = dt_ref**4 / e**2 / (DIFF**2 @ baseline**2)
    # Same reciprocal estimator but weights frozen at the injected model.
    average = ((e / dt) @ fixed) / fixed.sum()
    average_se = np.sqrt(((e / dt**2) ** 2 * variance) @ fixed**2) / fixed.sum()
    # Estimate one amplitude H_ref/H from four differences, holding shape.
    precision = (1 / variance) @ (dt_ref**2)
    ratio = ((dt / variance) @ dt_ref) / precision
    reg = H / ratio
    reg_se = H / (ratio**2 * np.sqrt(precision))
    return {
        "reweighted": (pooled, se),
        "fixed_weights": (average, average_se),
        "age_scale": (reg, reg_se),
    }


def mock(g, time, rng):
    # Galaxies at the original z, with a redshift-invariant distribution of
    # age minus cosmic time within each mass stratum, by construction.
    bins = g.groups()
    residual = g.age - time
    t, s = np.empty((2, REPEATS, 8))
    for j, idx in enumerate(bins):
        k = 4 * (j // 4)
        group = np.concatenate(bins[k : k + 4])
        age = rng.choice(residual[group], size=(REPEATS, len(idx))) + time[idx]
        t[:, j] = np.median(age, axis=1)
        s[:, j] = np.median(abs(age - t[:, j, None]), axis=1) / np.sqrt(len(idx))
    return t, s


def main():
    a = options()
    study = Study(a)
    ref = study.panel(PANELS["des"]).fit(menu()["lcdm"])
    H = ref.theta[0] / ref.model.evaluate([0.12], ref.theta)[0][0]
    g, _ = recover(a)
    z, t, s = g.summarize(g.groups()).T
    theory = prediction(ref, z)
    dt = DIFF @ theory
    mw = replace(g, age=mass_weighted(g.age, g.tau))
    _, age, sigma = mw.summarize(mw.groups()).T
    rng = np.random.default_rng(SEED + 2)
    simple = theory + rng.normal(size=(REPEATS, 8)) * s
    empirical = mock(g, prediction(ref, g.z), rng)
    runs = [
        ("observed", t[None, :], s[None, :]),
        ("formed_weighted", age[None, :], sigma[None, :]),
        ("gaussian", simple, np.broadcast_to(s, simple.shape)),
        ("synchronized", *empirical),
    ]
    rows = []
    for label, values, width in runs:
        models = estimators(values, width, z, dt, H, s)
        if label == "observed":
            ref_h, ref_s = aggregate(np.column_stack([z, t, s]))[1]
            if (
                abs(models["reweighted"][0][0] - ref_h) > 1e-8
                or abs(models["reweighted"][1][0] - ref_s) > 1e-8
            ):
                raise ValueError("different estimator")
        for key, (v, se) in models.items():
            if not np.all(np.isfinite(v)) or not np.all(np.isfinite(se)):
                raise ValueError("unbounded estimate")
            expected = label in ("gaussian", "synchronized")
            stats = (
                [
                    H,
                    np.mean(v) - H,
                    np.std(v, ddof=1),
                    np.mean(abs(v - H) <= se),
                    np.mean(abs(v - H) <= 1.96 * se),
                ]
                if expected
                else [""] * 5
            )
            rows.append(
                [
                    label,
                    key,
                    len(v),
                    np.mean(v),
                    *np.quantile(v, [0.16, 0.5, 0.84]),
                    np.median(se),
                    int(sum(v <= 0)),
                    *stats,
                ]
            )
    write(
        a.out / "wang_injection.csv",
        "sample method n mean p16 p50 p84 median_stat nonpositive true_H bias sd cover_1 cover_196",
        rows,
    )
    write(
        a.out / "wang_onset.csv",
        "bin onset formed_mass_weighted difference median_tau",
        [
            [i, t[i], age[i], t[i] - age[i], np.median(g.tau[b])]
            for i, b in enumerate(g.groups())
        ],
    )


if __name__ == "__main__":
    main()
