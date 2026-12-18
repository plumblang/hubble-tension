"""Repeat the complete search on Gaussian draws from the fitted controls."""

from concurrent.futures import ProcessPoolExecutor
import copy
import csv
import multiprocessing

import numpy as np
from scipy.stats import beta

from observations import options, write
from search import PANELS, Study, fit_all, choices

SEED = 2468017
REPEATS = 512


def values(results):
    winners = choices(results)
    ref = winners["lcdm"]
    polys = [r for r in results.values() if r.model.n]
    raw = min(polys, key=lambda x: x.chi)
    return [
        raw.model.label,
        winners["poly"].model.label,
        winners["score"].model.label,
        ref.chi - raw.chi,
        ref.score - winners["poly"].score,
        ref.score - winners["score"].score,
        ref.chi - winners["cpl"].chi,
    ]


def initialize(sets):
    global WORK
    WORK = sets


def draw(key):
    i, j = key
    name, panel, control = WORK[j]
    rng = np.random.default_rng(np.random.SeedSequence([SEED, i, j]))
    data = panel.simulate(control, rng)
    results = fit_all(panel, data)
    return [name, i, *values(results)]


def extra(parser):
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--repeats", type=int, default=REPEATS)


def run(args):
    study = Study(args)
    sets = []
    actual = []
    for name in ("des", "des_step"):
        panel = study.panel(PANELS[name])
        results = fit_all(panel)
        actual.append([name, -1, *values(results)])
        # Only the whitened sufficient coordinates for comparing histories are needed.
        panel.sn = copy.copy(panel.sn)
        for field in ("sn", "WX", "proj", "wy", "X", "y"):
            delattr(panel.sn, field)
        sets.append((name, panel, results["lcdm"]))
    jobs = [(i, j) for i in range(args.repeats) for j in range(len(sets))]
    with (args.out / "nulls.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            "panel draw raw_poly score_poly winner raw_gain poly_score_gain any_score_gain cpl_gain".split()
        )
        writer.writerows(actual)
        with ProcessPoolExecutor(
            max_workers=args.jobs,
            mp_context=multiprocessing.get_context("spawn"),
            initializer=initialize,
            initargs=(sets,),
        ) as pool:
            for i, row in enumerate(pool.map(draw, jobs)):
                writer.writerow(row)
                if (i + 1) % 32 == 0:
                    print(f"{i + 1} of {len(jobs)}", flush=True)
                    f.flush()
    summarize(args.out)


def summarize(
    out,
    source="nulls.csv",
    target="optimism.csv",
    keys=("raw_gain", "poly_score_gain", "any_score_gain", "cpl_gain"),
):
    with (out / source).open() as f:
        rows = list(csv.DictReader(f))
    summary = []
    for name in ["des", "des_step"]:
        actual, *trials = [r for r in rows if r["panel"] == name]
        n = len(trials)
        if int(actual["draw"]) != -1 or [int(t["draw"]) for t in trials] != list(
            range(n)
        ):
            raise ValueError("missing draw")
        for key in keys:
            threshold = float(actual[key])
            vals = np.asarray([float(t[key]) for t in trials])
            k = int((vals >= threshold).sum())
            low = 0 if k == 0 else beta.ppf(0.025, k, n - k + 1)
            high = 1 if k == n else beta.ppf(0.975, k + 1, n - k)
            summary.append(
                [
                    name,
                    key,
                    threshold,
                    n,
                    k,
                    (k + 1) / (n + 1),
                    low,
                    high,
                    *np.quantile(vals, [0.5, 0.95, 0.99]),
                ]
            )
    write(
        out / target,
        "panel gain observed draws at_least fraction_plus_one mc_lo mc_hi median q95 q99",
        summary,
    )


if __name__ == "__main__":
    run(options(extra))
