"""Can a rival fit the same hypothetical rate ratio under all 51 restrictions?"""

import numpy as np

from accommodate import FOCUS, GUARD, fit
from checks import points
from cluster_fit import convention, table
from cluster_proof import refits
from cluster_refit import Peaks
from cluster_strict import NAMES, profiles
from forest_ratio import COMMON, FLEX, cases, omega
from joint import MAIN, Bench, MixedPool, ratio
from releases import MODELS, TARGET, options, write
from reserve import NONE
from ruler_profile import Geometry

CASES = (
    ("reference", TARGET, COMMON),
    ("quintic", TARGET, FLEX),
    ("narrow_mean", (0.706, 1.49), 13.029 / 19.45534918),
)


def match(model, target):
    def residual(x):
        r, _, dr, _ = model(x[:-1])
        z = r[1] / r[0]
        return z - target, np.r_[(dr[1] - z * dr[0]) / r[0], 0.0]

    return residual


def run(b):
    args = b.args
    g = Geometry(b)
    values = {p.tag: p for p in profiles(args.out)}
    box = Peaks(g, "strict", values, convention(args)[2][2], NAMES)
    start = list(refits(args.out, "strict")) + list(refits(args.out))
    forest = next(c for c in cases(args) if c.name == "combined")
    rows = []
    for sample in MAIN:
        p = b.panel(sample, NONE)
        prec = {
            w: points(args.out, sample, w) for w in ["expanded", "chain_expanded", NONE]
        }
        old = {
            r["model"]: r
            for r in table(args.out / "strict_refit.csv")
            if r["sample"] == sample
        }
        for case, zz, R in CASES:
            local = MixedPool(np.asarray(zz))
            for k in FOCUS:
                m = MODELS[k]
                t0 = prec[NONE][k].theta
                initial = p.result(m, t0)
                seeds = [
                    (label, np.r_[t, a])
                    for label, s, u, t, a in start
                    if s == sample and u == k
                ]
                best = p.result(m, seeds[0][1][:-1])
                if (
                    old[k]["result"] != "witness"
                    or abs(best.chi - float(old[k]["chi2"])) > 1e-5
                ):
                    raise ValueError("strict reference missing")
                for label in ("expanded", "chain_expanded"):
                    f = prec[label][k]
                    seeds.append((label, np.r_[f.theta, f.amp]))
                base = [case, sample, k, *zz, format(R, ".17g"), initial.chi, best.chi]
                if k == "lcdm" and abs(forest.contrast(omega(R, zz))) > 3:
                    out = None
                    state = "forest"
                else:
                    out = fit(p, box, m, seeds, equality=match(local.at(m), R))
                    state = "open"
                if out is None:
                    rows.append([*base, state, *([""] * 22)])
                    print(*base[:3], state, flush=True)
                    continue
                f, a, slack, label = out
                level = ratio(m, f.theta, zz)
                if abs(level - R) > 3e-10:
                    raise ValueError("constraint accuracy")
                active = "|".join(
                    box.labels[j] for j in np.flatnonzero(slack < 2 * GUARD)
                )
                rows.append(
                    [
                        *base,
                        "witness",
                        f.chi,
                        f.chi - initial.chi,
                        f.chi - best.chi,
                        format(level, ".17g"),
                        f.offset,
                        active,
                        min(slack),
                        label,
                        format(a, ".17g"),
                        *[format(u, ".17g") for u in f.theta],
                        *([""] * (13 - len(f.theta))),
                    ]
                )
                print(*base[:3], f.chi - best.chi, active, flush=True)
    write(
        args.out / "common_rate.csv",
        "case sample model z_low z_high target initial strict result chi2 loss increment achieved shift tight margin start amplitude h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
