"""Put any failed gas reduction into the constrained fit. Retest all seventeen."""

import numpy as np

from cluster_fit import table
from gas_data import gas
from gas_fraction import Model, observables
from gas_refit import LIMIT, MODES, profile_gradient
from joint import MAIN, Bench, MixedPool
from releases import MODELS, options, write
from resolving_refit import Fit, report


def key(r):
    return r["mock"], r["sample"], r["model"]


def run(b):
    a = b.args
    f = Fit(b)
    g = gas(a)
    geom = MixedPool(g.z)
    previous = {key(r): r for r in table(a.out / "resolving_refit.csv")}
    ref = {}
    for s in MAIN:
        base = Model(g, *observables(MODELS["lcdm"], f.baselines[s].theta, g.z))
        ref[s] = {name: base.profile(name).cost for name in MODES}

    def search(target, s, k, modes):
        m = MODELS[k]
        gradient = geom.at(m)

        def gates(t):
            val, jac = [], []
            for mode in modes:
                u, v = profile_gradient(g, m, gradient, t, mode)
                val.append(ref[s][mode] + LIMIT - u)
                jac.append(-v)
            return np.array(val), np.stack(jac)

        return f.attempt(target, s, k, gates)

    first = {key(r): r for r in table(a.out / "resolving_gas.csv")}
    tasks = {q for q, r in previous.items() if not int(r["cluster_ok"])}
    scans = []
    results = []
    for q in sorted(tasks):
        _, s, k = q
        m = MODELS[k]
        active = [v for v in MODES if float(first[q][v]) > LIMIT]
        if not active:
            raise ValueError(("unhandled cluster term", q))
        while True:
            x, row, log = search(*q, active)
            anchor = Model(g, *observables(m, x[:-1], g.z))
            gap = {mode: anchor.profile(mode).cost - ref[s][mode] for mode in MODES}
            more = [mode for mode in MODES if gap[mode] > LIMIT]
            scans.extend(
                [*r, "|".join(active), "|".join(more), max(gap.values())] for r in log
            )
            if not more:
                break
            if set(more) & set(active):
                raise ValueError("non-reproducing cut")
            active.extend(more)
        results.append((x, row))
    report(a, f, results, "resolving_joint", "update")
    write(
        a.out / "resolving_joint_starts.csv",
        "mock sample model start solver niter training flow margin bound active_ok active needs_more selected_max_gas",
        scans,
    )
    changes = {key(r): r for r in table(a.out / "resolving_joint_update.csv")}
    if set(changes) != tasks or any(r["cluster_ok"] != "1" for r in changes.values()):
        raise ValueError("incomplete repair")
    final = previous | changes
    fields = list(next(iter(final.values())))
    write(
        a.out / "resolving_joint.csv",
        " ".join(fields),
        [[r[j] for j in fields] for r in final.values()],
    )
    print(len(previous), len(tasks), sum(int(r["matches"]) for r in final.values()))


if __name__ == "__main__":
    run(Bench(options()))
