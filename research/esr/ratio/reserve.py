"""Remove the pair, forest and angular sample together, then freeze one common parameter vector."""

from itertools import product

import numpy as np
from scipy.stats import chi2

from contest import KEYS, TOL
from direct import Pair
from geometry import score
from joint import MAIN, PAIR_Z, Bench, all_curves, load_results, ratio
from predictions import FOREST_CUT, PAIR_CUT, TAIL
from releases import DH, DM, MODELS, join, options, pick, write

DROP = "no_pair_or_forest"
NONE = "absent_rulers"
CUT = chi2.isf(TAIL, 7)


def omitted(b):
    g = b.blocks["narrow"]
    pair = pick(g, *[(z, role) for z in PAIR_Z for role in (DM, DH)])
    return [pair, b.forests["full"], b.angular["des_mask"]]


def run(b, refit=True, prefix=""):
    drop = prefix + DROP
    whole_key = prefix + "expanded"
    out = b.args.out
    blocks = omitted(b)
    full = join(*blocks)
    pair = blocks[0]
    a = [3, 1]
    radial = Pair("EQ2", PAIR_Z, pair.y[a], pair.cov[np.ix_(a, a)], "assumed")
    load_cost = {
        (s, k): v.chi
        for s in MAIN
        for k, v in load_results(out, s, whole_key, b.panel(s, whole_key)).items()
    }
    rows = []
    delta = []
    for s in MAIN:
        fit = {}
        for tag in (drop, NONE):
            if refit and (tag == drop or not prefix):
                all_curves(b, s, tag)
            fit[tag] = load_results(out, s, tag, b.panel(s, tag))
        section = []
        for k in MODELS:
            r = fit[drop][k]
            m, t = r.model, r.theta
            v = fit[NONE][k]
            cost = [score(g, *m.evaluate(g.z, t), r.amp[0])[1] for g in blocks]
            chi = score(full, *m.evaluate(full.z, t), r.amp[0])[1]
            if abs(chi - sum(cost)) > 1e-7:
                raise ValueError("blocks")
            rr = ratio(m, t, PAIR_Z)
            test = ratio(m, v.theta, PAIR_Z)
            whole = b.blocks[whole_key]
            raw = score(whole, *m.evaluate(whole.z, v.theta))[1]
            train = fit[drop][k].chi
            total = load_cost[s, k] - train
            if total > chi + 0.0001 or total < -0.0001:
                raise ValueError((s, k, "incorrectly nested", train, total, chi))
            col = [*cost, chi, radial.cost(rr), radial.cost(test), raw]
            counts = int(np.all(np.array(cost) <= [PAIR_CUT, FOREST_CUT, 9.0]))
            rows.append(
                [
                    s,
                    k,
                    ratio(m, t),
                    rr,
                    test,
                    *col,
                    train,
                    total,
                    counts,
                    int(chi <= CUT),
                ]
            )
            section.append(col)
        a = np.array(section)
        delta.append(a - a[list(MODELS).index("lcdm")])
    d = np.stack(delta)
    good = d < -TOL
    flags = []
    for j, k in enumerate(MODELS):
        win = good[:, j]
        flags.append(
            [
                k,
                *map(int, win[:, :3].all(axis=1)),
                int(win[:, :3].all()),
                int(win[:, 3].all()),
                int(win[:, [0, 1, 2, 5]].all()),
                int(win.all()),
                *d[:, j].ravel(),
            ]
        )
    cols = "pair forest mask joint radial from_clocks_sn_radial from_clocks_sn_geometry"
    heading = (
        "sample model R native_R no_bao_R "
        + cols
        + " training refit_increase pass_blocks pass_joint"
    )
    write(out / (prefix + "reserved.csv"), heading, rows)
    write(
        out / (prefix + "reserved_focus.csv"),
        heading,
        [r for r in rows if r[1] in KEYS],
    )
    write(
        out / (prefix + "reserved_wins.csv"),
        "model common offset both joint_both plus_no_bao all "
        + " ".join(s + "_" + v for s, v in product(MAIN, cols.split())),
        flags,
    )
    print("number of gains", np.array([v[1:7] for v in flags]).sum(axis=0))


if __name__ == "__main__":
    bench = Bench(options())
    run(bench)
