"""Distinguish a failed extrapolation from a failed family, preserving all training rows."""

from dataclasses import replace

import numpy as np
from scipy.optimize import brentq

from fitting import Panel, Rulers
from observations import Block, options, write
from validation import PROBES, fixed, results
from search import Study, PANELS, choices


def evaluate(panel, training, r):
    t_cost = sum(
        np.linalg.norm(w @ res) ** 2
        for w, res in zip(
            [training.sn.sn.W, training.cc.W, training.bao.block.W],
            fixed(training, r),
            strict=True,
        )
    )
    held = panel.bao.z > 2
    hold = panel.bao.block.subset(held)
    pred = fixed(panel, r)[2][held]
    h_cost = np.linalg.norm(hold.W @ pred) ** 2
    return t_cost, h_cost, *(pred + hold.y)


def trace(study, name):
    out = study.args.out
    panel = study.panel(PANELS[name])
    train = study.panel(replace(PANELS[name], omit="lya"))
    before = {r.model.label: r for r in results(out, name + "_omit_lya", train)}
    after = {r.model.label: r for r in results(out, name, panel)}
    models = set(PROBES)
    for p in [before, after]:
        models.update([r.model.label for r in choices(p).values()])
    bao = panel.bao.block
    mask = bao.z > 2.0
    if np.any(bao.cov[np.ix_(~mask, mask)] != 0):
        raise ValueError("requires independent Lyα block")
    rows = []
    for key in sorted(models):
        opt = before[key]
        joined = after[key]
        tc, hc, *_ = evaluate(panel, train, joined)
        if abs(tc + hc - joined.chi) > 1e-5:
            raise ValueError(key)

        def weighted(lam):
            if lam == 0:
                return opt
            if lam == 1:
                return joined
            cov = bao.cov.copy()
            cov[np.ix_(mask, mask)] /= lam
            p = Panel(panel.sn, panel.cc, Rulers(Block(bao.z, bao.y, cov, bao.role)))
            points = [p.fit(opt.model, start=t) for t in (opt.theta, joined.theta)]
            if not all(v.ok for v in points):
                raise ValueError("failed refit")
            return min(points, key=lambda r: r.chi)

        cases = [("forecast", opt), ("joint", joined)]
        if tc - opt.chi > 9:
            weight = brentq(
                lambda w: evaluate(panel, train, weighted(w))[0] - opt.chi - 9,
                0,
                1,
                xtol=1e-9,
            )
            cases.append(("train_plus_9", weighted(weight)))
        for kind, fit in cases:
            val, held, dh, dm = evaluate(panel, train, fit)
            rows.append(
                [
                    name,
                    key,
                    kind,
                    val - opt.chi,
                    held,
                    dh,
                    dm,
                    fit.amp[0],
                    fit.model.elapsed(fit.theta),
                    joined.chi - opt.chi,
                    max(0, joined.chi - opt.chi - 9),
                ]
            )
    return rows


def main():
    args = options()
    study = Study(args)
    rows = trace(study, "des") + trace(study, "des_step")
    write(
        args.out / "refits.csv",
        "panel model point training_increase lya_chi2 DH_rd DM_rd amplitude dt_Gyr min_joint_excess conditional_floor_if_global",
        rows,
    )


if __name__ == "__main__":
    main()
