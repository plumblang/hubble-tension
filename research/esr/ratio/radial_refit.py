"""Restore only the two radial coordinates after withholding all ruler information."""

import csv

import numpy as np

from direct import Pair
from joint import MAIN, PAIR_Z, Bench, all_curves, check, load_results, ratio
from releases import DH, options, write
from rescue import DENSE
from reserve import NONE, omitted
from turnover import restrict

# isort: split
from physics import canonical

TWO = "radial_pair_only"


def run(b):
    block = omitted(b)[0]
    g = b.blocks[TWO] = block.subset(block.role == DH)
    if tuple(g.z) != PAIR_Z:
        raise ValueError("radial axes")
    r = Pair("EQ2", PAIR_Z, g.y[::-1], g.cov[::-1, ::-1], "assumed")
    rows = []
    with (b.args.out / "dense.csv").open() as src:
        old = {
            (d["sample"], d["rule"]): d
            for d in csv.DictReader(src)
            if d["training"] == NONE
        }
    for s in MAIN:
        all_curves(b, s, TWO)
        orig = b.panel(s, NONE)
        before = load_results(b.args.out, s, NONE, orig)
        panel = b.panel(s, TWO)
        after = load_results(b.args.out, s, TWO, panel)

        def store(label, prior, fit, orig=orig, s=s, panel=panel):
            k = fit.model.label
            frozen = r.cost(ratio(prior.model, prior.theta, PAIR_Z))
            learned = orig.result(fit.model, fit.theta)
            cost = r.cost(ratio(fit.model, fit.theta, PAIR_Z))
            loss, total = learned.chi - prior.chi, fit.chi - prior.chi
            if (
                min(total, loss, frozen - total) < -1e-5
                or max(abs(cost - fit.bao), abs(loss + cost - total)) > 1e-5
            ):
                raise ValueError((s, k, label, frozen, loss, cost, total))
            gap = check(panel, fit)
            rows.append(
                [
                    s,
                    k,
                    label,
                    ratio(prior.model, prior.theta, PAIR_Z),
                    ratio(fit.model, fit.theta, PAIR_Z),
                    frozen,
                    loss,
                    cost,
                    total,
                    fit.offset,
                    fit.amp[0],
                    gap,
                    *[format(t, ".17g") for t in fit.theta],
                    *([""] * (13 - len(fit.theta))),
                ]
            )

        for k in before:
            store("free", before[k], after[k])
        for label in ("rising", "bounded", "dust025", "dust030"):
            u = old[s, label]
            m = after[DENSE].model
            start = orig.result(
                m, np.array([u["h"], *[u[f"p{j}"] for j in range(1, 11)]], float)
            )
            if abs(start.chi - before[DENSE].chi - float(u["cost"])) > 1e-5:
                raise ValueError(label)
            if label in ("rising", "bounded"):
                fit, _, _ = restrict(m, panel, after[DENSE], label == "bounded")
            else:
                fit, _ = canonical(
                    panel, after[DENSE], 0.25 if label == "dust025" else 0.30, 32
                )
            store(label, start, fit)
    write(
        b.args.out / "radial_refit.csv",
        "sample model rule before after frozen training_loss residual total step amp direct_gap h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )


if __name__ == "__main__":
    run(Bench(options()))
