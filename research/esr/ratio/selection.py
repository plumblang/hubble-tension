"""Paired calibration experiment under the expanded fitted Lambda control.

All support choices sit in one of ten full families or in one of the twelve
named controls. Bernstein degree elevation and zero padding preserve boxes.
The continuous optimization is numerical. A parent improvement is an attained
menu improvement. A missed solution can only make the observed exceedance
count smaller, conditional on the same fitted reference and threshold.
"""

import csv
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass

import numpy as np
from scipy.stats import beta

from joint import MAIN, Bench, load_results, ratio, trials
from releases import MODELS, options, write

# isort: split
from fitting import cardinal
from monotone import Form

SEED = 221111461
DRAWS = 512
NAMES = ("no_step", "missed_step", "profiled")
SNAP = ("p1_148", "b4_05_12345", "p2_17")


def parent(k):
    m = MODELS[k]
    if isinstance(m, Form):
        return f"p{m.root}_123456789"
    if m.n:
        return "b" + k[1] + "_12_123456789abc"
    return k


def elevate(m, t):
    if isinstance(m, Form):
        a = np.zeros(9)
        a[list(m.support)] = t[1:]
        return np.r_[t[0], a]
    if not m.n:
        return t
    c = m.coefficients(t)
    for n in range(m.n + 1, 13):
        f = np.arange(1, n) / n
        c = np.r_[1.0, f * c[:-1] + (1.0 - f) * c[1:], c[-1]]
    return np.r_[t[0], c[1:]]


PARENTS = tuple(dict.fromkeys(parent(k) for k in MODELS))
SUBSET = (*PARENTS, *SNAP)
HEADER = "scenario draw raw score raw_gain score_gain bound_gain cpl_gain cubic_gain quintic_gain reference_R raw_R score_R ref_chi raw_chi score_chi"


@dataclass
class Sim:
    panels: list
    mean: tuple
    injection: float
    summary: list


def record(name, i, fits):
    ref = fits["lcdm"]
    raw = min(fits.values(), key=lambda r: r.chi)
    score = min(fits.values(), key=lambda r: r.score)
    # Optimistic upper diagnostic for Q, assigning each full parent's achieved
    # chi-square to the cheapest child. This requires optimal parent fits.
    bound = min(fits[k].chi + v for k, v in MINIMUM.items())
    return [
        name,
        i,
        raw.model.label,
        score.model.label,
        ref.chi - raw.chi,
        ref.score - score.score,
        ref.score - bound,
        *(ref.chi - fits[k].chi for k in ("cpl", *SNAP[:2])),
        *(ratio(r.model, r.theta) for r in (ref, raw, score)),
        ref.chi,
        raw.chi,
        score.chi,
    ]


MINIMUM = {
    key: min(
        2 * len(m.box()[0]) + 2 * m.code()
        for name, m in MODELS.items()
        if parent(name) == key
    )
    for key in PARENTS
}


def verify(fits):
    if len(PARENTS) != 22 or len(SUBSET) != len(set(SUBSET)):
        raise ValueError("search menu")
    probe = np.linspace(0, 2.5, 65)
    gap = 0.0
    for k, r in fits.items():
        t = elevate(r.model, r.theta)
        m = MODELS[parent(k)]
        lo, hi, _ = m.box()
        if np.any(t < lo - 1e-10) or np.any(t > hi + 1e-10):
            raise ValueError((k, "degree elevation left box"))
        gap = max(
            gap,
            np.max(
                abs(
                    np.asarray(m.evaluate(probe, t))
                    - np.asarray(r.model.evaluate(probe, r.theta))
                )
            ),
        )
        if fits[parent(k)].chi > r.chi + 1e-5:
            raise ValueError((k, "parent missed a better fit"))
    if gap > 1e-10:
        raise ValueError(gap)


def prepare(b):
    panels = []
    summary = []
    sn = b.sn["des"]
    # One common orthogonal basis, in whitened row space. The first coordinate is
    # the intercept, the second is the only direction affected by the offset.
    z, P = cardinal(sn.z, 80)
    D = np.column_stack([np.ones(len(sn.z)), sn.step, P])
    U, R = np.linalg.qr(sn.W @ D, mode="reduced")
    for j, sample in enumerate(MAIN):
        p = b.panel(sample, "expanded")
        actual = load_results(b.args.out, sample, "expanded", p)
        verify(actual)
        k = 1 + j
        if not np.array_equal(z, p.sn.z):
            raise ValueError("changed SN coordinates")
        sn0 = U[:, k:].T @ p.sn.wy
        old = p.data
        p.sn.A = np.column_stack([R[k:, 2:], np.zeros(len(sn0))])
        p.sn.yw = sn0
        p.data = (sn0, *old[1:])
        trial = {key: trials(p, MODELS[key])[0] for key in SUBSET}
        archive = record(sample, -1, actual)
        got = record(sample, -1, trial)
        if np.max(abs(np.array(archive[4:10]) - got[4:10])) > 1e-5:
            raise ValueError(("changed observed gains", archive, got))
        summary.append(archive)
        if j == 1:
            ref = actual["lcdm"]
            mu = panels[0].predictor(ref.model)(ref.theta, True)[0]
            mu1 = p.predictor(ref.model)(ref.theta, True)[0]
            delta = R[1, 1] * ref.offset
            if (
                max(
                    np.max(abs(a - b))
                    for a, b in zip((mu[0][1:], *mu[1:]), mu1, strict=True)
                )
                > 1e-9
            ):
                raise ValueError("inconsistent projected controls")
        for field in ("sn", "WX", "wy", "proj", "X", "y"):
            delattr(p.sn, field)
        p.pool.cache.clear()
        panels.append(p)
    return Sim(panels, mu, delta, summary)


def setup(experiment):
    global EXPERIMENT
    EXPERIMENT = experiment


def draw(i):
    e = EXPERIMENT
    rng = np.random.default_rng(np.random.SeedSequence([SEED, i]))
    y, c, g = (m + rng.standard_normal(len(m)) for m in e.mean)
    ys = y.copy()
    ys[0] += e.injection
    rows = []
    for j, d in enumerate((y, ys, ys[1:])):
        p = e.panels[int(j == 2)]
        fits = {k: trials(p, MODELS[k], data=(d, c, g))[0] for k in SUBSET}
        rows.append(record(NAMES[j], i, fits))
    return rows


def summarize(args, e):
    with (args.out / "draws.csv").open() as stream:
        saved = list(csv.DictReader(stream))
    table = []
    for j, case in enumerate(NAMES):
        selected = [r for r in saved if r["scenario"] == case]
        n = len(selected)
        if [int(r["draw"]) for r in selected] != list(range(args.repeats)):
            raise ValueError("incomplete simulation")
        ref = dict(zip(HEADER.split(), e.summary[int(j == 2)], strict=True))
        for metric in (
            "raw_gain",
            "score_gain",
            "cpl_gain",
            "cubic_gain",
            "quintic_gain",
        ):
            y = np.array([float(v[metric]) for v in selected])
            threshold = ref[metric]
            count = sum(y >= threshold - 1e-7)
            m = count
            if metric == "score_gain":
                m = sum(float(v["bound_gain"]) >= threshold - 1e-7 for v in selected)
            low = beta.ppf(0.025, count, n + 1 - count) if count else 0.0
            high = beta.ppf(0.975, 1 + count, n - count) if count < n else 1.0
            table.append(
                [
                    case,
                    metric,
                    threshold,
                    count,
                    n,
                    count / n,
                    low,
                    high,
                    m / n,
                    *np.quantile(y, [0.16, 0.5, 0.84]),
                ]
            )
        print(case, table[-5][3], "/", n, "raw gain", flush=True)
    write(
        args.out / "optimism.csv",
        "scenario metric threshold count draws frequency mc_lo mc_hi parent_bound q16 median q84",
        table,
    )
    write(args.out / "search_observed.csv", HEADER, e.summary)


def flags(p):
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--repeats", type=int, default=DRAWS)


def run(args):
    e = prepare(Bench(args))
    print(
        len(SUBSET), "models per panel, injected whitened step", e.injection, flush=True
    )
    with (args.out / "draws.csv").open("w", newline="") as dst:
        writer = csv.writer(dst, lineterminator="\n")
        writer.writerow(HEADER.split())
        with ProcessPoolExecutor(
            max_workers=args.jobs,
            mp_context=multiprocessing.get_context("spawn"),
            initializer=setup,
            initargs=(e,),
        ) as pool:
            for i, rows in enumerate(pool.map(draw, range(args.repeats)), 1):
                writer.writerows(rows)
                if i % 16 == 0:
                    print(i, "paired draws complete", flush=True)
                    dst.flush()
    summarize(args, e)


if __name__ == "__main__":
    run(options(flags))
