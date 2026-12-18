"""Identify which changes move the quintic prediction. No hybrid ranks a candidate."""

from math import comb

import numpy as np

from design import QUINTIC, REF
from geometry import score
from joint import MAIN, Bench, check, make_panel, ratio, trials
from releases import MODELS, Block, join, options, unified, write
from reserve import omitted
from supplement import recovered

KEYS = ("LEQ1", "LEQ2", "EQ1", "QSO1")
INDICES = (0, 1, 2, 4)


def shapley(d, n):
    # Average each increment over all orders of switching the inputs.
    out = []
    for j in range(n):
        s = 0.0
        bit = 1 << j
        for i in range(1 << n):
            if not i & bit:
                s += (d[i | bit] - d[i]) / (n * comb(n - 1, i.bit_count()))
        out.append(s)
    if not np.allclose(sum(out), d[(1 << n) - 1] - d[0], atol=1e-8, rtol=0):
        raise ValueError("attribution")
    return out


def run(b):
    a = unified(b.args)["narrow"]
    z = np.unique(a.z)
    other = recovered(b.args.out)
    if not np.array_equal(a.z, other.z):
        raise ValueError("unmatched bins")
    coords = [(a.subset(a.z == t), other.subset(other.z == t)) for t in z]
    low = b.d.subset((b.d.z < 0.8) & (b.d.z != 0.706))
    lrg = b.d.subset(b.d.z == 0.706)
    forest, mask = omitted(b)[1:]
    fields = "DM DH amplitude pair_paper pair_chain forest mask R training"
    rows, attribution, details, restored = [], [], [], []

    for s in MAIN:

        def train(gs, s=s):
            return make_panel(b.photo(s), b.study.cc, join(low, *gs))

        def fit(k, p):
            v, _ = trials(p, MODELS[k])
            check(p, v)
            return v

        def response(p, k):
            v = fit(k, p)

            def chi(g):
                return score(g, *v.model.evaluate(g.z, v.theta), v.amp[0])[1]

            dm, dh = v.model.evaluate([2.33], v.theta)[::-1]
            return np.array(
                [
                    dm[0] * v.amp[0],
                    dh[0] * v.amp[0],
                    v.amp[0],
                    *[chi(join(lrg, u)) for u in coords[3]],
                    chi(forest),
                    chi(mask),
                    ratio(v.model, v.theta),
                    v.chi,
                ]
            )

        def construct(i):
            return [coords[idx][i >> j & 1] for j, idx in enumerate(INDICES)]

        for k in (REF, QUINTIC):
            data = {}
            for i in range(16):
                gs = construct(i)
                p = train(gs)
                v = response(p, k)
                data[i] = v
                rows.append([s, k, i, *[(i >> j) & 1 for j in range(4)], *v])
                if i in (0, 15):
                    label = "table" if i == 0 else "chain"
                    for omit in [False, True]:
                        keep = gs[:-1] if omit else gs
                        t = train(keep)
                        m = fit(k, t)
                        pair = join(lrg, coords[3][int(i == 15)])
                        for name, block in [
                            ("forest", forest),
                            ("pair", pair),
                            ("all", join(pair, forest, mask)),
                        ]:
                            fixed = score(
                                block, *m.model.evaluate(block.z, m.theta), m.amp[0]
                            )[1]
                            f = fit(k, train([*keep, block]))
                            learned = t.result(f.model, f.theta)
                            dapplied = t.predictor(f.model)
                            if (
                                abs(
                                    dapplied(f.theta)[0] @ dapplied(f.theta)[0]
                                    - learned.chi
                                )
                                > 1.0e-5
                            ):
                                raise ValueError("training likelihood")

                            # Keep the joint amplitude on all training rows here.
                            def cost(g, f=f):
                                return score(
                                    g, *f.model.evaluate(g.z, f.theta), f.amp[0]
                                )[1]

                            train_cost = f.sn + f.clocks + cost(t.bao.block) - m.chi
                            extra = f.chi - m.chi
                            if (
                                min(
                                    fixed - extra,
                                    extra,
                                    train_cost,
                                    train_cost - learned.chi + m.chi,
                                )
                                < -1e-5
                                or abs(extra - train_cost - cost(block)) > 1e-5
                            ):
                                raise ValueError("inconsistent refit")
                            restored.append(
                                [
                                    s,
                                    k,
                                    label,
                                    int(omit),
                                    name,
                                    fixed,
                                    train_cost,
                                    cost(block),
                                    extra,
                                    ratio(m.model, m.theta),
                                    ratio(f.model, f.theta),
                                    m.amp[0],
                                    f.amp[0],
                                ]
                            )
            for key, d in zip(KEYS, shapley(data, 4), strict=True):
                attribution.append([s, k, "bins", "all", key, *d])
            for j, idx in enumerate(INDICES):
                u, v = coords[idx]
                for state in (0, 15):
                    # Hold the other bins at either all original or all inferred.
                    channel = {}
                    for bits in range(8):
                        gs = construct(state)
                        m = np.where([(bits & 1) > 0, (bits & 2) > 0], v.y, u.y)
                        gs[j] = Block(u.z, m, v.cov if bits & 4 else u.cov, u.role)
                        r = response(train(gs), k)
                        channel[bits] = r
                        details.append([s, k, state, KEYS[j], bits, *r])
                    for name, d in zip(
                        ["DM", "DH", "covariance"], shapley(channel, 3), strict=True
                    ):
                        attribution.append([s, k, KEYS[j], state, name, *d])
    write(
        b.args.out / "bin_changes.csv",
        "sample model code " + " ".join(KEYS) + " " + fields,
        rows,
    )
    write(
        b.args.out / "bin_parts.csv",
        "sample model others tracer code " + fields,
        details,
    )
    write(
        b.args.out / "influence.csv",
        "sample model split others change " + fields,
        attribution,
    )
    write(
        b.args.out / "quintic_refit.csv",
        "sample model data omit_qso1 restored frozen training_loss residual total R0 R1 amp0 amp1",
        restored,
    )


if __name__ == "__main__":
    run(Bench(options()))
