"""Paired Gaussian injections for two fixed histories, including refits on mock training data."""

import csv

import numpy as np

from design import QUINTIC, REF
from direct import Pair
from geometry import calc
from joint import PAIR_Z, Bench, load_results, make_panel, ratio, remove, trials
from releases import DH, MODELS, options, write
from reserve import DROP, NONE, omitted

SEED = 26110235
N = 512
KEYS = (REF, QUINTIC)


def run(b):
    s = "des_step"
    allfit = load_results(b.args.out, s, "expanded", b.panel(s, "expanded"))
    pair, forest, _ = omitted(b)
    g = pair.subset(pair.role == DH)
    rem = b.blocks[DROP]
    short = remove(rem, [1.828])
    train = [
        (NONE, b.panel(s, NONE)),
        (DROP, b.panel(s, DROP)),
        ("minus_qso1", make_panel(b.photo(s), b.study.cc, short)),
    ]
    if np.any(np.isin(rem.z, [0.706, 1.49, 2.33, 0.851])) or not np.array_equal(
        rem.z[:-2], short.z
    ):
        raise ValueError("overlap")
    rows = []
    for true in KEYS:
        a = allfit[true]
        m, t, A = a.model, a.theta, a.amp[0]
        sn, cl, _ = train[0][1].predictor(m)(t, True)[0]

        def mu(block, A=A, m=m, t=t):
            return A * calc(block, *m.evaluate(block.z, t))

        base = mu(rem)
        radial, lya = mu(g), mu(forest)
        means = Pair("truth", PAIR_Z, radial[::-1], g.cov[::-1, ::-1], "fixed")
        if abs(means.value - ratio(m, t, PAIR_Z)) > 1e-10:
            raise ValueError("pair")
        for i in range(N):
            rng = np.random.default_rng(np.random.SeedSequence([SEED, i]))
            obs_sn = sn + rng.normal(size=len(sn))
            obs_cl = cl + rng.normal(size=len(cl))
            geom = rem.W @ base + rng.normal(size=len(rem.y))
            noisy = radial + np.linalg.cholesky(g.cov) @ rng.normal(size=2)
            target = Pair(
                "mock", PAIR_Z, noisy[::-1], g.cov[::-1, ::-1], "different bins"
            )
            noise = rng.normal(size=2)
            for label, p in train:
                obs = (obs_sn, obs_cl, geom[: len(p.data[2])])
                if label == "minus_qso1" and not np.allclose(
                    short.W @ mu(short), (rem.W @ base)[:-2], rtol=0, atol=1e-10
                ):
                    raise ValueError("whitening changed")
                for k in KEYS:
                    r = trials(p, MODELS[k], obs)[0]
                    R = ratio(r.model, r.theta, PAIR_Z)
                    fvals = [""] * 4
                    if label != NONE:
                        d = r.amp[0] * calc(
                            forest, *r.model.evaluate(forest.z, r.theta)
                        )
                        diff = forest.W @ (d - lya)
                        fvals = [*d, diff @ diff, (diff - noise) @ (diff - noise)]
                    rows.append(
                        [
                            true,
                            i,
                            label,
                            k,
                            means.value,
                            R,
                            R - means.value,
                            means.cost(R),
                            target.cost(R),
                            *fvals,
                            len(r.active),
                        ]
                    )
            if (i + 1) % 128 == 0:
                print(true, i + 1, flush=True)
    write(
        b.args.out / "injections.csv",
        "truth draw training model actual predicted bias radial_mean radial_mock DM DH forest_mean forest_mock boundaries",
        rows,
    )
    summarize(b.args.out)


def summarize(out):
    with (out / "injections.csv").open() as f:
        data = list(csv.DictReader(f))
    rows = []
    for source in KEYS:
        for tag in (NONE, DROP, "minus_qso1"):
            for col in [
                "predicted",
                "bias",
                "radial_mean",
                "radial_mock",
                "DM",
                "DH",
                "forest_mean",
                "forest_mock",
            ]:
                section = [
                    x for x in data if x["truth"] == source and x["training"] == tag
                ]
                groups = {
                    k: np.array(
                        [float(r[col]) for r in section if r["model"] == k and r[col]]
                    )
                    for k in KEYS
                }
                if not len(groups[REF]):
                    continue
                if any(len(v) != N for v in groups.values()):
                    raise ValueError((tag, col))
                groups["quintic_minus_reference"] = groups[QUINTIC] - groups[REF]
                for k, v in groups.items():
                    rows.append(
                        [
                            source,
                            tag,
                            col,
                            k,
                            len(v),
                            v.mean(),
                            v.std(ddof=1),
                            *np.quantile(v, [0.025, 0.16, 0.5, 0.84, 0.975]),
                            sum(v < 0),
                            sum(v > 9),
                        ]
                    )
    write(
        out / "injection_stats.csv",
        "truth training field model n mean sd q025 q16 q50 q84 q975 negative above9",
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
