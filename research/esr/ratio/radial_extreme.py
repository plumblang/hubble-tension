"""How different can the target ratio be at the common ruler discrepancy floor?"""

import numpy as np

from cluster_fit import table
from gas_refit import LIMIT
from joint import MAIN, Bench
from radial_evaluate import parameters
from radial_joint import FLOOR_BAND, Constrained
from radial_network import RANGES, TARGET, Graph, inputs, label, links, panels
from releases import options, write
from resolving_refit import clusters


def floor(a):
    data, c = inputs(a.out)
    X = dict(panels(data))["all"]
    g = Graph(*links(X, c, "common", FLOOR_BAND, RANGES["bounded"]))
    g.dual_check(TARGET)
    return g


def run(b):
    a = b.args
    g = floor(a)
    model_range = g.interval(TARGET)
    network = []
    for (i, j), name, h in zip(
        [TARGET, TARGET[::-1]], ("low", "high"), model_range, strict=True
    ):
        ids = g.path(label(i), label(j))
        network.append([name, FLOOR_BAND, h, "|".join(g.edges[k].source for k in ids)])
    write(a.out / "radial_floor.csv", "side width R path", network)
    c = Constrained(b)
    selected = {}
    for r in table(a.out / "radial_joint.csv"):
        if (
            r["mode"] == "linked"
            and r["slope"] == "1"
            and float(r["width"]) < FLOOR_BAND
        ):
            key = (r["sample"], r["model"])
            c.fitted["linked", True, *key] = np.r_[parameters(r), float(r["A"])]
            selected[key] = r
    results = []
    attempts = []
    for (s, k), row in sorted(selected.items()):
        for tag, sign in [("low", 1), ("high", -1)]:
            j = len(c.attempts)
            x, r = c.fit("linked", True, s, k, sign)
            if r[6] > FLOOR_BAND or not model_range[0] <= r[8] <= model_range[1]:
                raise ValueError("outside joint floor")
            attempts.extend([tag, *q] for q in c.attempts[j:])
            results.append((tag, x, r))
            print(s, k, tag, r[6], r[8], flush=True)
    refs = [("lcdm", c.f.baselines[s].theta) for s in MAIN]
    data = refs + [(r[3], x[:-1]) for _, x, r in results]
    labels, cost = clusters(a, data)
    rows, terms = [], []
    for j, (side, x, r) in enumerate(results):
        d = cost[j + len(MAIN)] - cost[MAIN.index(r[2])]
        i = np.argmax(d)
        if d[i] > LIMIT:
            raise ValueError((side, r[:4], labels[i], d[i]))
        terms.append([side, *r[2:4], *d])
        rows.append(
            [
                side,
                *r[2:],
                d[i],
                labels[i],
                *(format(v, ".17g") for v in [x[-1], *x[:-1]]),
                *([""] * (14 - len(x))),
            ]
        )
    write(
        a.out / "radial_extreme.csv",
        "side sample model start prior width edge R step dSN dCC training dQ flow margin slope_margin min_s max_s direct_gap flow_gap max_cluster worst A h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        rows,
    )
    write(
        a.out / "radial_extreme_terms.csv",
        "side sample model " + " ".join(labels),
        terms,
    )
    write(
        a.out / "radial_extreme_starts.csv",
        "side mode slope sample model start status iterations margin slope_margin training flow width active failed accepted",
        attempts,
    )


if __name__ == "__main__":
    run(Bench(options()))
