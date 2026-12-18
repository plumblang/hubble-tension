"""One remaining dense history. Change the training set and impose energy conditions."""

from itertools import product

import numpy as np

from direct import Pair
from geometry import score
from joint import MAIN, PAIR_Z, Bench, check, load_results, ratio
from releases import options, write
from reserve import DROP, NONE, omitted
from turnover import restrict, scan

# isort: split
from physics import canonical

DENSE = "b5_10_123456789a"


def run(b):
    blocks = omitted(b)
    idx = [3, 1]
    radial = Pair(
        "ratio", PAIR_Z, blocks[0].y[idx], blocks[0].cov[np.ix_(idx, idx)], "assumed"
    )
    rows = []
    for sample, tag in product(MAIN, (DROP, NONE, "expanded")):
        panel = b.panel(sample, tag)
        fits = load_results(b.args.out, sample, tag, panel)
        ref, raw = fits["lcdm"], fits[DENSE]

        def loss(r, tag=tag):
            m, t = r.model, r.theta
            if tag == NONE:
                # For the absolute geometry residuals only, estimate a single
                # ruler scale on the remaining coordinates. Keep H/H0 frozen.
                rem = b.blocks[DROP]
                a = score(rem, *m.evaluate(rem.z, t))[0]
            else:
                a = r.amp[0]
            parts = [score(g, *m.evaluate(g.z, t), a)[1] for g in blocks]
            allgeo = b.blocks["expanded"]
            free = score(allgeo, *m.evaluate(allgeo.z, t))[1]
            return np.array(
                [*parts, sum(parts), radial.cost(ratio(m, t, PAIR_Z)), free]
            ), a

        baseline, _ = loss(ref)
        for label in ("reference", "free", "rising", "bounded", "dust025", "dust030"):
            if label in ("reference", "free"):
                fit, floor = (ref if label == "reference" else raw), ""
            elif label in ("rising", "bounded"):
                fit, floor, _ = restrict(raw.model, panel, raw, label == "bounded")
            else:
                fit, floor = canonical(
                    panel, raw, 0.25 if label == "dust025" else 0.30, 32
                )
            gap = check(panel, fit)
            cost, a = loss(fit)
            slopes = scan(fit, np.linspace(0, 2.5, 10001))
            rows.append(
                [
                    sample,
                    tag,
                    label,
                    fit.model.label,
                    fit.chi - ref.chi,
                    fit.chi - raw.chi,
                    ratio(fit.model, fit.theta),
                    ratio(fit.model, fit.theta, PAIR_Z),
                    *cost,
                    *(cost - baseline),
                    a,
                    fit.offset,
                    floor,
                    gap,
                    *slopes,
                    *[format(t, ".17g") for t in fit.theta],
                    *([""] * (11 - len(fit.theta))),
                ]
            )
            print(sample, tag, label, "Δ", np.round(cost - baseline, 3), flush=True)
    labels = "pair forest mask sum radial shape"
    fields = "min_s at_min max_s at_max min_density_cap min_kinetic_cap first_drop first_fast first_negative_030"
    write(
        b.args.out / "dense.csv",
        "sample training rule model delta_chi2 cost R native_R "
        + labels
        + " "
        + " ".join("delta_" + x for x in labels.split())
        + " amp step slack direct_gap "
        + fields
        + " h "
        + " ".join(f"p{j}" for j in range(1, 11)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
