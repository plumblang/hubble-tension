"""Require one H(z) and one ruler without assuming independence of four reductions."""

import csv

import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import minimize

from family import PANELS, blocks
from joint import Bench, ratio
from releases import MODELS, options, write

# isort: split
from monotone import MixedPool


def decode(row):
    return np.array(
        [
            row["amplitude"],
            row["h"],
            *[row[f"p{j}"] for j in range(1, 13) if row[f"p{j}"]],
        ],
        float,
    )


def database(out):
    with (out / "family.csv").open() as f:
        data = {(r["model"], r["data"]): r for r in csv.DictReader(f)}
    if len(data) != len(MODELS) * len(PANELS):
        raise ValueError("incomplete")
    return data


def run(b):
    d = database(b.args.out)
    samples = dict(blocks(b))
    lim = np.array([float(d["lcdm", s]["limit"]) for s in PANELS])
    zs = np.concatenate([g.z for g in samples.values()])
    pool = MixedPool(zs)
    W = block_diag(*[g.W for g in samples.values()])
    y = np.concatenate([g.y for g in samples.values()])
    group = np.repeat(np.arange(len(PANELS)), [len(g.z) for g in samples.values()])
    sums = np.eye(len(PANELS))[group].T
    decisions = []
    witness = []
    for k, m in MODELS.items():
        tab = [d[k, s] for s in PANELS]
        orders = [
            s for s, r in zip(PANELS, tab, strict=True) if r["result"] != "witness"
        ]
        if orders:
            decisions.append(
                [k, "excluded" if len(orders) == 4 else "depends", "|".join(orders)]
            )
            continue
        evaluate = pool.at(m)

        def scores(t, evaluate=evaluate):
            A = t[0]
            r, _, J, _ = evaluate(t[1:])
            u = W @ (A * r - y)
            G = W @ np.column_stack([r, A * J])
            return (sums @ (u * u)) / lim, (2 / lim[:, None]) * (
                sums @ (u[:, None] * G)
            )

        seeds = [decode(r) for r in tab]
        t = min(seeds, key=lambda x: max(scores(x)[0]))
        s = scores(t)[0]
        direct = s.max()
        label = PANELS[next(i for i, q in enumerate(seeds) if np.array_equal(t, q))]
        weight = np.zeros(4)
        if direct > 1.0:
            lo, hi, _ = m.box()
            for seed in [t, *seeds]:
                scale = np.maximum(
                    0.001,
                    np.maximum(
                        seed,
                        1 / np.maximum(1.0, np.linalg.norm(scores(seed)[1], axis=0)),
                    ),
                )

                def constraints(v, scale=scale):
                    val, grad = scores(v[:-1] * scale)
                    return v[-1] - val, np.column_stack(
                        [-grad * scale, np.ones(len(val))]
                    )

                r = minimize(
                    lambda v: (v[-1], np.eye(len(v))[-1]),
                    np.r_[seed / scale, max(scores(seed)[0])],
                    method="SLSQP",
                    jac=True,
                    bounds=[
                        (1.0e-8, None),
                        *zip(lo / scale[1:], hi / scale[1:], strict=True),
                        (0, None),
                    ],
                    constraints={
                        "type": "ineq",
                        "fun": lambda v: constraints(v)[0],
                        "jac": lambda v: constraints(v)[1],
                    },
                    options={"maxiter": 600, "ftol": 1.0e-10},
                )
                u = r.x[:-1] * scale
                u[1:] = np.clip(u[1:], lo, hi)
                v = scores(u)[0]
                if u[0] > 0 and max(v) < max(s):
                    t, s, label = u, v, "refit"
                    weight = r.multipliers
                if max(s) < 1.0 - 1.0e-6:
                    break
        status = "common" if max(s) <= 1 else "open"
        decisions.append([k, status, ""])
        witness.append(
            [
                k,
                status,
                label,
                direct,
                max(s),
                *(s * lim),
                *weight,
                ratio(m, t[1:]),
                *[format(v, ".17g") for v in t],
                *([""] * (14 - len(t))),
            ]
        )
    write(b.args.out / "common.csv", "model result outside", decisions)
    write(
        b.args.out / "common_fits.csv",
        "model result source initial_max max_fraction official narrow expanded chain w1 w2 w3 w4 R amplitude h "
        + " ".join(f"p{j}" for j in range(1, 13)),
        witness,
    )
    from collections import Counter

    print(Counter(d[1] for d in decisions))
    print([r[:5] for r in witness if r[1] == "open"][:7])


if __name__ == "__main__":
    run(Bench(options()))
