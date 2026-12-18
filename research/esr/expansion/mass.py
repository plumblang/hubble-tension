"""Repeat the two-mass comparison using common redshift windows and actual galaxies."""

import numpy as np
from scipy.optimize import linear_sum_assignment

from observations import options, write
from search import Study
from pooled import histories, Ages
from wang import SEED, REPEATS, recover


def feature(g):
    return np.column_stack([g.mass / 0.05, g.rank / 0.10, g.metal / 0.2, g.tau / 0.10])


def match(g, near, far, k):
    if not k:
        return near, far
    X = feature(g)[:, :k]
    distance = abs(X[near, None] - X[far])
    cost = distance.sum(axis=2)
    penalty = (len(near) + 1) * (k + 1)
    backup = np.full((len(near), len(near)), penalty, dtype=float)
    cost[distance.max(axis=2) > 1.0] = 2 * penalty
    i, j = linear_sum_assignment(np.column_stack([cost, backup]))
    use = j < len(far)
    i, j = i[use], j[use]
    if np.any(cost[i, j] > k) or not np.any(use):
        raise ValueError("matching")
    return near[i], far[j]


def windows(g):
    for tag, n in (("all", 0), ("mass_rank", 2), ("mass_rank_sps", 4)):
        groups = []
        for m in (0, 1):
            sel = (g.mass > np.median(g.mass)) == m
            near, far = [
                np.flatnonzero(sel & (g.z >= lo) & (g.z < hi))
                for lo, hi in [(0.08, 0.12), (0.16, 0.20)]
            ]
            groups.append(match(g, near, far, n))
        yield tag, groups


def main():
    args = options()
    study = Study(args)
    g, _ = recover(args)
    rng = np.random.default_rng(SEED + 1)
    designs = list(windows(g))
    rows, links, contrasts = [], [], []
    for tag, groups in designs:
        D = []
        for name, (a, b) in zip(("low", "high"), groups, strict=True):
            if tag != "all":
                links.extend([[tag, name, i, j] for i, j in zip(a, b, strict=True)])
            an = rng.integers(len(a), size=(REPEATS, len(a)))
            bn = rng.integers(len(b), size=(REPEATS, len(b))) if tag == "all" else an
            d = []
            for stat, func in (("mean", np.mean), ("median", np.median)):
                v = func(g.age[a]) - func(g.age[b])
                boots = func(g.age[a[an]], axis=1) - func(g.age[b[bn]], axis=1)
                d.append((v, boots))
                rows.append(
                    [
                        tag,
                        name,
                        stat,
                        len(a),
                        len(b),
                        g.z[a].mean(),
                        g.z[b].mean(),
                        v,
                        np.std(boots, ddof=1),
                        *np.quantile(boots, [0.025, 0.975]),
                        *(
                            np.mean(feature(g)[a], axis=0)
                            - np.mean(feature(g)[b], axis=0)
                        ),
                    ]
                )
            D.append(d)
        for name, (i, j) in zip(("mean", "median"), zip(*D, strict=True), strict=True):
            v = i[0] - j[0]
            boot = i[1] - j[1]
            record = [
                tag,
                name,
                v,
                np.std(boot, ddof=1),
                *np.quantile(boot, [0.025, 0.975]),
            ]
            print(*record, flush=True)
            contrasts.append(record)
    write(
        args.out / "wang_balance.csv",
        "selection group statistic n_a n_b z_a z_b dt sigma p025 p975 dm d_rank d_metal d_tau",
        rows,
    )
    write(args.out / "wang_matches.csv", "selection group near_index far_index", links)
    write(
        args.out / "wang_gap.csv",
        "selection statistic low_minus_high sigma p025 p975",
        contrasts,
    )
    ages = Ages(g)
    forecasts = []
    for name in ("des", "des_step"):
        for r in histories(study, name):
            t, _ = ages.evaluate(r)
            for tag, groups in designs:
                lo, hi = [t[a].mean() - t[b].mean() for a, b in groups]
                forecasts.append([name, r.model.label, tag, lo, hi, lo - hi])
    write(
        args.out / "wang_transport.csv",
        "panel model selection low high low_minus_high",
        forecasts,
    )


if __name__ == "__main__":
    main()
