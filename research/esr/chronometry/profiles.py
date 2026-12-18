"""Profile the spectral residuals at a specified vector of age differences."""

import numpy as np

from spectra import groups, save, SPS
from starlight import AGES


def residual(low, high, gap, common_metal):
    # Piecewise-linear interpolation of each conditional age profile.
    # The minimum is attained at a knot of at least one curve.
    gap = np.atleast_1d(gap)[:, None]

    def costs(a, b, d):
        shifted = AGES - d
        candidates = np.stack(
            [np.interp(shifted, AGES, c, left=np.inf, right=np.inf) for c in b.T],
            axis=-1,
        )
        if common_metal:
            return (candidates + a).min(axis=(1, 2))
        return (candidates.min(axis=2) + a.min(axis=1)).min(axis=1)

    return np.minimum(costs(low, high, gap), costs(high, low, -gap))


def profile_pairs(args, sample, profiles, lookback, models):
    rows = []
    subjects = []
    for name, (a, b) in groups(sample):
        if name not in ("mass", "mass_av", "program_mass"):
            continue
        for lib in SPS:
            for model, p in models.items():
                target = lookback(2.2, model, p) - lookback(1.8, model, p)
                pairs = list(zip(a, b, strict=True))
                pred = np.array(
                    [
                        lookback(hi.z, model, p) - lookback(lo.z, model, p)
                        for lo, hi in pairs
                    ]
                )
                for common in [False, True]:

                    def losses(gaps):
                        return np.array(
                            [
                                residual(
                                    profiles[lib, lo.key],
                                    profiles[lib, hi.key],
                                    g,
                                    common,
                                )
                                for (lo, hi), g in zip(pairs, gaps, strict=True)
                            ]
                        )

                    fixed = losses(pred)
                    for (lo, hi), dt, v in zip(pairs, pred, fixed, strict=True):
                        subjects.append(
                            [name, lib, model, int(common), lo.key, hi.key, dt, v[0]]
                        )
                    # One common age scale, holding the geometry within the windows fixed.
                    grid = np.arange(-500, 1001) / 500
                    cost = losses((pred[:, None] / target) * grid).sum(axis=0)
                    keep = cost <= cost.min() + 9
                    bands = np.flatnonzero(
                        np.diff(np.r_[0, keep.astype(int), 0])
                    ).reshape(-1, 2)
                    limits = "|".join(
                        f"{grid[i]:.3f}..{grid[j - 1]:.3f}" for i, j in bands
                    )
                    delays = np.linspace(-1, 1, 1001)
                    relaxed = losses(pred[:, None] - delays).sum(axis=0)
                    rows.append(
                        [
                            name,
                            lib,
                            model,
                            int(common),
                            target,
                            fixed.sum(),
                            grid[cost.argmin()],
                            cost.min(),
                            limits,
                            delays[relaxed.argmin()],
                            relaxed.min(),
                        ]
                    )
    save(
        args.out / "profiles.csv",
        "group library shape shared_metal target_Gyr sync_cost best_Gyr best_cost grid_within_9 delay_Gyr delayed_cost",
        rows,
    )
    save(
        args.out / "pair_costs.csv",
        "group library shape shared_metal low high dt_Gyr sync_cost",
        subjects,
    )
