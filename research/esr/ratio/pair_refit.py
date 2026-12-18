"""Test if a growth failure persists at fixed R with a canonical matter split."""

from functools import lru_cache
from types import SimpleNamespace

import numpy as np
from scipy.optimize import minimize
from scipy.special import hyp2f1

from accommodate import GUARD
from growth_adjust import evaluate
from growth_intersection import CUTS, IDS, design
from high_forest import variants
from joint import MAIN, Bench, check, ratio
from menu_refit import AllLimits
from pair_growth import Mapped
from pair_verify import points
from regular import regular
from releases import Library, options, write
from reserve import NONE
from shear_degeneracy import Last, Orbit, beta, differential
from tracers import wiggle_cov

# isort: split
from histories import T, W

BEGIN = -np.log1p(2.81)
SCALE = np.array([8.0, 0.1, 0.1, 1.0, 0.5, 0.25])
BOX = np.array(
    [[40.0, 0.01, -0.25, 0.01, 0.0, 0.001], [110.0, 0.95, 0.25, 100.0, 1.0, 100.0]]
)
ZTEST = np.linspace(0, 2.81, 97)
CUT = np.array(list(CUTS.values()))


def expansion(d, t, log):
    x = np.exp(log)
    w, b = t[1:3]
    x, w, b = np.broadcast_arrays(x, w, b)
    S = 1 + w * (x**3 - 1)
    z = x - 1
    I = z * np.sum(
        W / np.sqrt(1 + w[..., None] * ((1 + z[..., None] * T) ** 3 - 1)), axis=-1
    )
    L = 1 + b * I
    return S * L**4, 3 * w * x**3 * L**4 + 4 * b * x * np.sqrt(S) * L**3, d


def cap(t, z=ZTEST):
    return expansion(0.0, t, np.log1p(z))[1] / (3 * (1 + z) ** 3)


def costs(d, obs, wiggle, x):
    return evaluate(d, obs, wiggle, x, initial_time=BEGIN, background=expansion)


def make(t, d):
    return Mapped("repair", SimpleNamespace(model=Orbit(), theta=t[:3], amp=[t[3]]), d)


def prior(x, d):
    # f_Lambda at the same instantaneous matter fraction. Extend the
    # smooth formula through mu=1 for trial derivatives only.
    def fraction(t):
        return d * 3.81**3 / expansion(d, t, -BEGIN)[0]

    mu = fraction(x[:3])
    h = hyp2f1(1, 1.5, 11 / 6, 1 - mu)
    dh = -(9 / 11) * hyp2f1(2, 2.5, 17 / 6, 1 - mu)
    f = 2.5 / h - 1.5 * mu
    grad = -2.5 * dh / h**2 - 1.5
    return f - x[4], np.r_[grad * differential(fraction, x[:3]), 0.0, -1.0, 0.0]


def study(limits, O, w, panel, d, goal, starts, tail=False):
    m = Orbit()
    model = limits.pool.at(m)
    pred = panel.predictor(m)

    @lru_cache(maxsize=1)
    def slack(raw):
        v = np.frombuffer(raw) * SCALE
        base, J = limits.scores(v[:4], model)
        loss, G = costs(d, O, w, v)
        g = cap(v[:3]) - d
        mix = np.concatenate([base, 1 - loss / CUT, g])
        jac = np.vstack(
            [
                np.pad(J, ((0, 0), (0, 2))),
                -G / CUT[:, None],
                np.pad(differential(cap, v[:3]), ((0, 0), (0, 3))),
            ]
        )
        if tail:
            v0, row = prior(v, d)
            mix = np.r_[mix, v0]
            jac = np.vstack([jac, row])
        return mix, jac * SCALE

    def objective(x):
        r, B = pred((x * SCALE)[:3])
        return r @ r / 10, np.r_[r @ B, np.zeros(3)] * SCALE / 5

    def eq(x):
        return ratio(m, (x * SCALE)[:3]) - goal

    criteria = [
        {
            "type": "ineq",
            "fun": lambda x: slack(x.tobytes())[0] - GUARD,
            "jac": lambda x: slack(x.tobytes())[1],
        },
        {"type": "eq", "fun": eq, "jac": lambda x: differential(eq, x)},
    ]
    best = None
    log = []
    for key, start in starts.items():
        res = minimize(
            objective,
            start / SCALE,
            jac=True,
            method="SLSQP",
            bounds=list(zip(*list(BOX / SCALE), strict=True)),
            constraints=criteria,
            options={"ftol": 1.0e-9, "maxiter": 90},
        )
        for stage, x in (("seed", start / SCALE), ("fit", res.x)):
            a = slack(x.tobytes())[0]
            loss = objective(x)[0] * 10
            valid = abs(eq(x)) < 2.0e-9 and min(a) > GUARD / 2
            log.append(
                [
                    key,
                    stage,
                    res.status if stage == "fit" else "",
                    loss,
                    eq(x),
                    min(a[:181]),
                    min(a[181:187]),
                    min(a[187 : 187 + len(ZTEST)]),
                    *([a[-1]] if tail else []),
                    int(valid),
                ]
            )
            if valid and (best is None or loss < best[0]):
                best = (loss, key + "_" + stage, x * SCALE, a.copy())
    if best is None:
        return None, log, []
    loss, key, x, a = best
    limits.confirm(m, x[:4], a[:181])
    f = panel.result(m, x[:3])
    check(panel, f)
    if abs(loss - f.chi) > 1.0e-6 or abs(ratio(m, x[:3]) - goal) > 2.0e-9:
        raise ValueError("objective")
    fine = cap(x[:3], np.linspace(0, 2.81, 20001))
    if min(fine) <= d:
        raise ValueError("interior kinetic failure")
    now, _, blocks = design(make(x, d), O, w, start=BEGIN)
    ray = np.array([1.0, x[4]])
    coeff = np.r_[x[5] * ray / (now @ ray), 1.0]
    chi = np.array([np.sum((M @ coeff) ** 2) for M in blocks.values()])
    if max(abs(1 - chi / CUT - a[181:187])) > 1.0e-6 or np.any(chi >= CUT):
        raise ValueError("growth scores")
    active = "|".join(
        k for k, v in zip([*limits.labels, *blocks], a[:187], strict=True) if v < 1.0e-4
    )
    values = [
        *(format(t, ".17g") for t in x),
        ratio(m, x[:3]),
        key,
        loss,
        f.sn,
        f.clocks,
        f.offset,
        min(fine),
        active,
    ]
    contacts = [(k, v) for k, v in zip([*limits.labels, *blocks], a[:187], strict=True)]
    if tail:
        D, F = regular(make(x, d).coefficients(BEGIN)[1], 0.0)
        if abs((F / D - x[4]) - a[-1]) > 1.0e-8 or a[-1] <= 0:
            raise ValueError("NEC comparison")
        contacts.append(("tail", a[-1]))
    return values, log, contacts


def run(a, tail=False):
    b = Bench(a)
    lib = Library(a.std)
    obs = {k: lib.block(v) for k, v in IDS.items()}
    wiggle = wiggle_cov(a)
    limits = Last(AllLimits(b), next(iter(variants(a))))
    limits.use(Orbit())
    pair = {
        k[5:]: np.r_[t, A] for _, k, _, t, A in points(a.out) if k.startswith("both_")
    }
    rows, attempts, gates, summary = [], [], [], []
    for side, d in [("low", 0.25), ("low", 0.30), ("high", 0.25)]:
        goal = ratio(Orbit, pair[side][:3])
        starts = {"source": np.r_[pair[side], 1.0, 0.822]}
        for w, amp in (
            (0.24, 29.30),
            (0.30, 29.5 if side == "low" else 29.30),
            (0.38, 30.0),
            (0.15, 29.1),
        ):
            starts[f"w{w}"] = np.r_[68.5, w, beta(w, goal), amp, 1.0, 0.82]
        for s in MAIN:
            p = b.panel(s, NONE)
            k = [side, d, s]
            found, log, budgets = study(limits, obs, wiggle, p, d, goal, starts, tail)
            summary.append([*k, goal, "witness" if found else "no_witness"])
            attempts.extend([[*k, *r] for r in log])
            if found:
                rows.append([*k, *found])
                gates.extend([[*k, *r] for r in budgets])
            print(k, found[:6] if found else "no witness", flush=True)
    h = "side dust sample "
    prefix = "tail" if tail else "pair"
    write(
        a.out / f"{prefix}_repair.csv",
        h + "h omega b scale initial sigma8 R start loss sn clocks step cap active",
        rows,
    )
    write(a.out / f"{prefix}_search.csv", h + "target result", summary)
    write(
        a.out / f"{prefix}_attempts.csv",
        h
        + "start stage status cost ratio_error geometry growth kinetic "
        + ("tail " if tail else "")
        + "accepted",
        attempts,
    )
    write(a.out / f"{prefix}_gates.csv", h + "block slack", gates)


if __name__ == "__main__":
    run(options())
