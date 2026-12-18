"""Repeat the second grammar on exactly the first menu's Gaussian coordinates."""

import csv
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import numpy as np

from histories import menu
from monotone import panel_for, forms, solve, loaded, selection
from nulls import SEED, extra, summarize
from observations import options
from search import Study

METRICS = ("root_raw", "root_score", "either_raw", "either_score")


def setup(panels):
    global PANELS, GRAMMAR
    PANELS = panels
    GRAMMAR = forms()


def draw(original):
    name = original["panel"]
    i = int(original["draw"])
    j = ("des", "des_step").index(name)
    p, control, actual = PANELS[j]
    if i == -1:
        result = actual
        ref = control
    else:
        rng = np.random.default_rng(np.random.SeedSequence([SEED, i, j]))
        data = p.simulate(control, rng)
        ref = p.fit(menu()["lcdm"], data=data)
        cpl = p.fit(menu()["cpl"], data=data)
        if (
            not ref.ok
            or not cpl.ok
            or abs(ref.chi - cpl.chi - float(original["cpl_gain"])) > 1e-6
        ):
            raise ValueError(("draw identity", name, i))
        result = selection({k: solve(p, m, data) for k, m in GRAMMAR.items()})
    best = result["score"]
    raw = result["raw"]
    gain = ref.chi - raw.chi
    score = ref.score - best.score
    return [
        name,
        i,
        raw.model.label,
        best.model.label,
        gain,
        score,
        max(gain, float(original["raw_gain"])),
        max(score, float(original["any_score_gain"])),
    ]


def main():
    args = options(extra)
    study = Study(args)
    panels = []
    for name in ("des", "des_step"):
        p = panel_for(study, name)
        actual = selection({r.model.label: r for r in loaded(args.out, p, name)})
        for field in ("sn", "WX", "proj", "wy", "X", "y"):
            delattr(p.sn, field)
        p.pool.cache.clear()
        panels.append((p, p.fit(menu()["lcdm"]), actual))
    with (args.out / "nulls.csv").open() as src:
        todo = [r for r in csv.DictReader(src) if int(r["draw"]) < args.repeats]
    if len(todo) != 2 * (args.repeats + 1):
        raise ValueError("missing original draws")
    with (args.out / "monotone_nulls.csv").open("w", newline="") as dst:
        writer = csv.writer(dst, lineterminator="\n")
        writer.writerow(["panel", "draw", "raw", "score", *METRICS])
        with ProcessPoolExecutor(
            max_workers=args.jobs,
            mp_context=multiprocessing.get_context("spawn"),
            initializer=setup,
            initargs=(panels,),
        ) as pool:
            for i, row in enumerate(pool.map(draw, todo), 1):
                writer.writerow(row)
                if i % 32 == 2:
                    print(i - 2, len(todo) - 2, flush=True)
                    dst.flush()
    summarize(args.out, "monotone_nulls.csv", "monotone_optimism.csv", METRICS)


if __name__ == "__main__":
    main()
