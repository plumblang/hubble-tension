"""Try to falsify the outer bounds with every relevant known witness."""

import numpy as np

from cluster_fit import table
from control_design import logs, windows
from gas_data import gas
from gas_fraction import Model, observables
from high_forest import variants
from high_separation import Extended
from joint import MAIN, Bench
from releases import MODELS, options, write
from reserve import NONE
from resolving_match_proof import read
from resolving_refit import BOUND, INDEX, I, J
from resolving_screen import Additional, Gas
from resolving_simplex import Panel
from resolving_tiles import rows


def traversed(screen, v):
    V = screen.start
    weights = np.linalg.solve(V.T, v)
    if min(weights) < -1.0e-10 or abs(sum(weights) - 1) > 1e-10:
        raise ValueError("outside simplex")
    for j in range(41):
        if j in (0, 8, 20, 40):
            yield V, weights
        if j == 40:
            break
        for U in screen.split(V):
            w = np.linalg.solve(U.T, v)
            if min(w) > -1e-8 and abs(sum(w) - 1) < 1e-8:
                V, weights = U, w
                break
        else:
            raise ValueError("lost shape under bisection")


def run(b):
    a = b.args
    data = table(a.out / "resolving_joint.csv")
    p = Panel(b)
    cone = Extended(b, next(variants(a)))
    g = gas(a)
    fixed = Gas(p, g)
    panels = [b.panel(s, NONE) for s in MAIN]
    nodes = windows(64)
    audit = []
    for k in sorted({q["model"] for q in data if q["model"].startswith(("b", "p1_"))}):
        screen = Additional(p, k, fixed, cone, rows(data, k))
        m = MODELS[k]
        cases = [
            (r["mock"], r["sample"], read(r), float(r["ruler"]), r["overlaps"])
            for r in data
            if r["model"] == k
        ]
        cases.extend(("retained", s, *p.retained[s, k][1:], "") for s in MAIN)
        for mock, s, t, A, ok in cases:
            u = np.exp(logs(m, t, nodes)[INDEX])
            mu = p.frames[s if mock == "retained" else mock]
            beta = np.r_[1.0, t[1:]]
            scale = 1 / (screen.norm @ beta)
            x = beta * scale
            w = mu * scale / u if screen.power else scale * u / mu
            req = np.exp(4 * BOUND) * w[J] - w[I]
            if ok and (min(req) > 0) != bool(int(ok)):
                raise ValueError("reversed ratio")
            prior = np.array(p.cuts) - [q.result(m, t).chi for q in panels]
            gas_cut = (
                fixed.cuts - Model(g, *observables(m, t, g.z)).profile("fixed").chi
            )
            actual = np.r_[x, 20 * scale / A]
            margin = min(screen.Q @ actual, default=0.0)
            values = []
            for V, l in traversed(screen, x):
                a0 = min(l @ screen.training(V) - prior)
                a1 = min(l @ screen.cluster(V) - gas_cut)
                a2 = min(l @ screen.exterior(V, mu, 4) - req)
                values.append([a0, a1, a2])
            minima = np.min(values, axis=0)
            if (
                min(margin, *minima) < -2.0e-7
                or min(prior[MAIN.index(s)], gas_cut[MAIN.index(s)]) < 0
            ):
                raise ValueError(
                    (k, s, mock, "wrong bound", margin, minima, prior, gas_cut)
                )
            audit.append([mock, s, k, len(values), *minima, margin])
    write(
        a.out / "resolving_audit.csv",
        "mock sample model depths training_gap gas_gap bin_gap geometry",
        audit,
    )
    print(len(audit), np.min([q[-4:] for q in audit], axis=0))


if __name__ == "__main__":
    run(Bench(options()))
