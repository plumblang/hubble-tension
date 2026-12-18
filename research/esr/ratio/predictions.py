"""Development-only forecasts. Each alternative appears in its own column, never summed."""

import numpy as np
from scipy.stats import chi2

from direct import Pair
from geometry import score
from joint import MAIN, PAIR_Z, Bench, load_results, ratio
from releases import DH, DM, FOCUS, options, pick, prior, write

TAIL = 0.002699796063260192
PAIR_CUT = chi2.isf(TAIL, 4)
FOREST_CUT = chi2.isf(TAIL, 2)


def cost(fit, block, *, free=False):
    a = fit.amp if np.isscalar(fit.amp) else fit.amp[0]
    r, I = fit.model.evaluate(block.z, fit.theta)
    return score(block, r, I, None if free else a)[1]


def lya(fit, blocks):
    g, I = fit.model.evaluate(np.array([2.33]), fit.theta)
    return [(I / g).item(), *(cost(fit, b) for b in blocks.values())]


def run(b):
    args = b.args
    pair = pick(b.blocks["narrow"], *[(z, role) for z in PAIR_Z for role in [DM, DH]])
    radial = Pair(
        "dr2_narrow",
        PAIR_Z,
        pair.y[[3, 1]],
        pair.cov[np.ix_([3, 1], [3, 1])],
        "between_bins_zero",
    )
    selected = {
        k: b.blocks[k]
        for k in (
            "official",
            "narrow",
            "expanded",
            "unified",
            "narrow_split",
            "dr16_bao",
            "dr16_plus",
            "dr1_fs",
            "dr1_fs_bao",
            "dr1_vac",
        )
    }
    records, debts, focus, restored = [], [], [], []
    for s in MAIN:
        late = prior("des_late" + ("_step" if s.endswith("step") else ""))
        previous = prior(s + "_omit_lya")
        fits = {}
        for tag in (
            "absent_pair",
            "absent_forest",
            "narrow",
            "expanded",
            "narrow_full",
        ):
            fits[tag] = load_results(args.out, s, tag, b.panel(s, tag))
        for k, point in late.items():
            p, f, n, e = [
                fits[tag][k]
                for tag in ("absent_pair", "absent_forest", "narrow", "expanded")
            ]
            full = fits["narrow_full"][k]
            block = b.forests["full"]
            new_score = cost(full, block)
            new_total = full.chi - f.chi
            old_score = cost(f, block)
            if new_total < new_score - 1e-4 or new_total > old_score + 1e-4:
                raise ValueError(("nested forest refit", k))
            rr = ratio(p.model, p.theta, PAIR_Z)
            forecast = cost(p, pair)
            ftests = lya(f, b.forests)
            old = lya(previous[k], b.forests)
            fp = score(block, *f.model.evaluate(block.z, f.theta))
            restored.append(
                [
                    s,
                    k,
                    old_score,
                    *fp,
                    f.amp[0],
                    full.amp[0],
                    new_score,
                    new_total - new_score,
                    new_total,
                    ratio(full.model, full.theta),
                ]
            )
            obs = [
                s,
                k,
                point.ratio(PAIR_Z),
                radial.cost(point.ratio(PAIR_Z)),
                rr,
                radial.cost(rr),
                forecast,
                cost(p, pair, free=True),
                *ftests,
                *old,
                cost(n, b.angular["des_mask"]),
                cost(n, b.angular["des_full"]),
                *(cost(point, j, free=True) for j in selected.values()),
            ]
            records.append(obs)
            if k in FOCUS or k in ("fluid", "b4_12_123456789abc", "b0_12_123456789abc"):
                focus.append(obs)
            verdict = []
            for tag, trained, omitted, limit in (
                ("pair", p, pair, PAIR_CUT),
                ("forest", f, b.forests["bao"], FOREST_CUT),
            ):
                before = cost(trained, omitted)
                after = cost(n, omitted)
                loss = n.chi - after - trained.chi
                delta = n.chi - trained.chi
                if loss < -1.0e-4 or before < delta - 1.0e-4:
                    raise ValueError(
                        ("nested fit missed minimum", s, k, tag, loss, before, delta)
                    )
                verdict.extend([before, after, loss, delta])
            first = next(
                (
                    t
                    for t, v, lim in [
                        ("pair", forecast, PAIR_CUT),
                        ("broadband", ftests[2], 9.0),
                        ("forest_joint", ftests[4], FOREST_CUT),
                        ("forest_split", ftests[5], PAIR_CUT),
                        ("mask", obs[20], 9.0),
                    ]
                    if v > lim
                ),
                "none",
            )
            debts.append(
                [
                    s,
                    k,
                    first,
                    *verdict,
                    radial.cost(ratio(n.model, n.theta, PAIR_Z)),
                    cost(e, b.forests["full"]),
                    cost(e, b.angular["des_mask"]),
                ]
            )
    base = "panel model no_bao_R no_bao_radial R_omitted radial_omitted pair_fixed pair_free"
    columns = " ".join(
        [
            base,
            *(tag + "_" + lab for tag in ("new", "old") for lab in ["ap", *b.forests]),
            "mask_only",
            "des_full",
            *("no_bao_" + k for k in selected),
        ]
    )
    write(
        args.out / "forest_refit.csv",
        "panel model frozen free_scale free_chi2 trained_scale common_scale refit training_loss total_increase R",
        restored,
    )
    write(args.out / "development.csv", columns, records)
    write(args.out / "representatives.csv", columns, focus)
    write(
        args.out / "recovery.csv",
        "panel model first pair_frozen pair_refit pair_train_cost pair_total_increase forest_frozen forest_refit forest_train_cost forest_total_increase ratio_refit full_refit mask_refit",
        debts,
    )


if __name__ == "__main__":
    run(Bench(options()))
