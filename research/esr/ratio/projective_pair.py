"""Look for distinct ratios with identical lens time delays and shear geometry."""

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from high_forest import variants
from joint import MAIN, Bench, check, ratio
from local_summary import candidates
from menu_refit import AllLimits
from releases import options, write
from reserve import NONE
from shear_degeneracy import LCDM, Last, Orbit, differential

# Coordinates are h/10, omega, b_low, b_high, A_low/10, [A_high/10].
SHARE = np.array([10, 1, 1, 1, 10, 10])
BOX = [(4, 11), (0.01, 0.95), (-0.25, 0.25), (-0.25, 0.25), (0.01, 10), (0.01, 10)]
BUDGET = 3.84
START = [
    [6.85, 0.30, 0.002, -0.002, 2.95],
    [6.83, 0.22, 0.070, 0.06, 2.97],
    [6.96, 0.38, -0.03, -0.04, 3.00],
    [6.8, 0.16, 0.115, 0.103, 2.91],
    [6.64, 0.05, 0.23, 0.22, 2.90],
]


def mapping(size, j):
    return np.diag(SHARE[:size])[[0, 1, 2 + j, min(size - 1, 4 + j)]]


def run(args):
    b = Bench(args)
    m = Orbit()
    limits = Last(AllLimits(b), next(iter(variants(args))))
    limits.use(m)
    model = limits.pool.at(m)
    panels = {s: b.panel(s, NONE) for s in MAIN}
    ref = {
        s: panels[s].result(LCDM, t).chi
        for law, s, k, t, _ in candidates(args)
        if law == "continued" and k == "lcdm"
    }
    prediction = {s: p.predictor(m) for s, p in panels.items()}

    def pair(n, restrictions):
        maps = [mapping(n, j) for j in range(2)]

        def obj(x):
            return ratio(m, (maps[0] @ x)[:-1]) - ratio(m, (maps[1] @ x)[:-1])

        state = None

        def score(x):
            nonlocal state
            if state is not None and np.array_equal(state[0], x):
                return state[1:]
            slack, jac = [], []
            for P in maps:
                t = P @ x
                v, D = limits.scores(t, model)
                slack.append(v)
                jac.append(D @ P)
                for s in restrictions:
                    r, J = prediction[s](t[:-1])
                    slack.append([(ref[s] + BUDGET - r @ r) / BUDGET])
                    jac.append((-2 / BUDGET) * (r @ J) @ P[:-1])
            state = (x.copy(), np.concatenate(slack) - GUARD, np.vstack(jac))
            return state[1:]

        attempts, accepted = [], []
        for i, t in enumerate(START):
            y = np.array(t if n == 5 else [*t, t[-1]])
            sol = minimize(
                lambda v: (obj(v) * 100, 100 * differential(obj, v)),
                y,
                jac=True,
                bounds=BOX[:n],
                constraints={
                    "type": "ineq",
                    "fun": lambda v: score(v)[0],
                    "jac": lambda v: score(v)[1],
                },
                method="SLSQP",
                options={"ftol": 1.0e-9, "maxiter": 100},
            )
            a = min(score(sol.x)[0]) + GUARD
            ok = a > GUARD / 2
            attempts.append(
                [
                    i,
                    int(sol.status),
                    sol.nit,
                    a,
                    obj(sol.x),
                    *sol.x[:5],
                    sol.x[-1],
                ]
            )
            if ok:
                accepted.append((obj(sol.x), i, np.array([P @ sol.x for P in maps])))
        if not accepted:
            raise ValueError("no common solution")
        return (*min(accepted, key=lambda r: r[0]), attempts)

    runs, details, rows = [], [], []
    for title, n, tests in [
        ("geometry", 5, ()),
        ("both", 5, MAIN),
        ("new_scale", 6, MAIN),
    ]:
        delta, i, winner, attempts = pair(n, tests)
        if not delta < 0:
            raise ValueError("no separated pair")
        for j, status, nit, slack, diff, *x in attempts:
            runs.append([title, j, status, nit, slack, -diff, *x])
        for side, x in zip(("low", "high"), winner, strict=True):
            q = limits.scores(x, model)[0]
            limits.confirm(m, x, q)
            active = []
            for k, v in zip(limits.labels, q, strict=True):
                if v < 1.0e-4:
                    active.append(k)
                details.append([title, side, k, v])
            r = ratio(m, x[:-1])
            report = []
            for s, p in panels.items():
                f = p.result(m, x[:-1])
                check(p, f)
                report.extend([f.chi - ref[s], f.sn, f.clocks, f.offset])
                if s in tests and f.chi - ref[s] > BUDGET:
                    raise ValueError("training loss")
            rows.append(
                [
                    title,
                    side,
                    i,
                    *(format(v, ".17g") for v in x),
                    r,
                    -delta,
                    *report,
                    "|".join(active),
                ]
            )
            print(title, side, r, x, report[0], report[4], active, flush=True)
    write(
        args.out / "projective_pair.csv",
        "case side start h omega b scale R span dcommon sn cc step doffset sn2 cc2 step2 active",
        rows,
    )
    write(
        args.out / "projective_restarts.csv",
        "case start status iterations minimum_slack span h10 omega b_low b_high A10 B10",
        runs,
    )
    write(args.out / "projective_contacts.csv", "case side block slack", details)


if __name__ == "__main__":
    run(options())
