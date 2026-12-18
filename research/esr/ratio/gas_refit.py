"""Stress candidates with the largest cluster costs. Retain every earlier restriction."""

from dataclasses import fields, replace

import numpy as np
from scipy.optimize import minimize

from accommodate import GUARD
from cluster_fit import table
from gas_data import gas
from gas_fraction import Model, observables
from high_fit import Extension
from high_forest import variants
from joint import MAIN, Bench, MixedPool, check, ratio
from menu_refit import AllLimits
from menu_summary import snapshot
from releases import MODELS, options, write
from reserve import NONE

LIMIT = 3.84
FAMILY = (
    "lcdm",
    "b2_04_13",
    "b2_05_124",
    "b5_06_456",
    "b5_12_123456789abc",
    "b4_05_12345",
)
MODES = ("fixed", "constant", "flex")


def reduction(a):
    full = [x for x in table(a.out / "high_fit.csv") if x["result"] == "within"]
    results = {}

    def group(r):
        return r["sample"], r["model"]

    for col, key, cond in [
        ("gas_scan", "gas", lambda r: r["mode"]),
        ("gas_wan_scan", "pressure", lambda r: r["rule"] + r["scatter"]),
        ("gas_sze", "distance", lambda r: r["plasma"] + r["errors"]),
    ]:
        for r in table(a.out / (col + ".csv")):
            if r["stage"] != "continued":
                continue
            t = results.setdefault(group(r), {})
            t.setdefault(key, {})[cond(r)] = float(r["delta"])
    if len(results) != len(full):
        raise ValueError("missing profile")
    base = {r["sample"]: float(r["chi"]) for r in full if r["model"] == "lcdm"}
    rows = []
    for r in full:
        s, k = group(r)
        t = results[s, k]
        if [len(t[key]) for key in ("gas", "pressure", "distance")] != [3, 5, 9]:
            raise ValueError((s, k))
        delta = float(r["chi"]) - base[s]
        differences = [t["gas"][case] for case in MODES]
        for key in ("pressure", "distance"):
            differences.extend([min(t[key].values()), max(t[key].values())])
        failing = [name for key, v in t.items() for name, c in v.items() if c > LIMIT]
        rows.append(
            [
                s,
                k,
                r["R"],
                r["h"],
                delta,
                *differences,
                int(delta <= LIMIT),
                "|".join(failing),
                int(max([delta, *differences]) <= LIMIT),
            ]
        )
    write(
        a.out / "gas_screen.csv",
        "sample model R h candle_clock fixed constant flex pressure_min pressure_max distance_min distance_max competitive above together",
        rows,
    )


def without(g, i):
    return replace(
        g,
        **{
            f.name: np.delete(getattr(g, f.name), i)
            for f in fields(g)
            if isinstance(getattr(g, f.name), np.ndarray)
        },
        names=g.names[:i] + g.names[i + 1 :],
        printed={k: v for k, v in g.printed.items() if k != g.names[i]},
    )


def gas_terms(model, f):
    x = f.x
    v = model.variance(x)
    r = model.log_residual(x) + np.log(f.scale)
    return r, v, r * r / v + np.log(v)


def diagnostic(a, g, curve):
    terms = []
    tests = []
    for k in FAMILY:
        t = curve["des_step", k][:-1]
        H, D = observables(MODELS[k], t, g.z)
        model = Model(g, H, D)
        for mode in MODES:
            f = model.profile(mode)
            r, v, cost = gas_terms(model, f)
            if abs(f.cost - cost.sum() - f.score) > 1.0e-8:
                raise ValueError("gas terms")
            for i, key in enumerate(g.names):
                terms.append(
                    [
                        k,
                        mode,
                        key,
                        g.z[i],
                        H[i],
                        D[i],
                        model.base[i],
                        model.angle[i],
                        model.logmass[i],
                        r[i],
                        v[i],
                        cost[i],
                    ]
                )
            for j, key in enumerate(g.names):
                q = Model(without(g, j), np.delete(H, j), np.delete(D, j)).profile(mode)
                tests.append([k, mode, key, q.cost, q.chi, *q.x])
    for seq, pos in [(terms, 11), (tests, 3)]:
        ref = {tuple(q[1:3]): q[pos] for q in seq if q[0] == "lcdm"}
        for q in seq:
            q.append(q[pos] - ref[tuple(q[1:3])])
    write(
        a.out / "gas_residuals.csv",
        "model mode key z H D base angle logmass residual variance term delta",
        terms,
    )
    write(
        a.out / "gas_removal.csv",
        "model mode key cost chi eta etaM mass evolution calibration scatter delta",
        tests,
    )


def profile_gradient(g, m, geom, t, mode="flex"):
    r, d, dr, dd = geom(t)
    H, D = observables(m, t, g.z)
    model = Model(g, H, D)
    f = model.profile(mode)
    y, v, _ = gas_terms(model, f)
    eta, eta_m, b = f.x[:3]
    e = eta - eta_m * b
    jac = (b - 1.5 + e) * dd / d[:, None] - e * dr / r[:, None]
    # The H0 column is an exact intercept shift, annihilated in profiling.
    return f.cost, (2 * y / v) @ jac


def run(a):
    reduction(a)
    curve = {
        (s, k): np.r_[t, A]
        for phase, s, k, t, A in snapshot(a)
        if phase == "continued" and k in FAMILY
    }
    g = gas(a)
    diagnostic(a, g, curve)
    b = Bench(a)
    box = Extension(AllLimits(b), next(variants(a)))
    gas_grid = MixedPool(g.z)
    trials, summary, gates = [], [], []
    for s in MAIN:
        p = b.panel(s, NONE)
        base = p.result(MODELS["lcdm"], curve[s, "lcdm"][:-1]).chi
        anchor = (
            Model(g, *observables(MODELS["lcdm"], curve[s, "lcdm"][:-1], g.z))
            .profile("flex")
            .cost
        )
        for k in FAMILY:
            m = MODELS[k]
            x = curve[s, k]
            box.use(m)
            geom = gas_grid.at(m)
            raw_model = box.pool.at(m)
            predict = p.predictor(m)
            lower, upper, init = m.box()
            initial = p.result(m, x[:-1]).chi
            top = max(LIMIT + base, initial + LIMIT if initial > LIMIT + base else 0)
            scale = np.r_[8.0, np.maximum(0.1, abs(x[1:-1]) * 0.25), 1.0]
            l, u = np.r_[lower, 1.0] / scale, np.r_[upper, 80.0] / scale
            starts = [
                ("fitted", x),
                ("interior", np.r_[init, curve[s, "lcdm"][-1]]),
                ("short", 0.75 * x + 0.25 * np.r_[init, curve[s, "lcdm"][-1]]),
            ]

            def objective(z, geom=geom, m=m, scale=scale, anchor=anchor):
                f, df = profile_gradient(g, m, geom, (z * scale)[:-1])
                return (f - anchor) / 4, np.r_[df, 0.0] * scale / 4

            def restrictions(
                z, raw_model=raw_model, predict=predict, top=top, scale=scale
            ):
                val = z * scale
                slack, jac = box.scores(val, raw_model)
                r, J = predict(val[:-1])
                return np.r_[slack - GUARD, (top - r @ r) / 10 - GUARD], np.vstack(
                    [jac, np.r_[-2 * r @ J, 0.0] / 10]
                ) * scale

            constraints = {
                "type": "ineq",
                "fun": lambda z, fn=restrictions: fn(z)[0],
                "jac": lambda z, fn=restrictions: fn(z)[1],
            }
            best = None
            for label, start in starts:
                fit = minimize(
                    objective,
                    start / scale,
                    jac=True,
                    method="SLSQP",
                    bounds=list(zip(l, u, strict=True)),
                    constraints=constraints,
                    options={"ftol": 2e-10, "maxiter": 160},
                )
                for tag, t in [(label, start), (label + "_refit", fit.x * scale)]:
                    margin = restrictions(t / scale)[0] + GUARD
                    valid = min(margin) >= 0.5 * GUARD
                    delta = objective(t / scale)[0] * 4
                    trials.append(
                        [
                            s,
                            k,
                            tag,
                            int(fit.status) if tag != label else "",
                            int(valid),
                            min(margin),
                            top - base - 10 * margin[-1],
                            delta,
                        ]
                    )
                    if not valid or (best and best[0] < delta):
                        continue
                    box.confirm(m, t, margin[:-1])
                    result = p.result(m, t[:-1])
                    check(p, result)
                    if result.chi > top:
                        raise ValueError("training cap")
                    best = delta, t, result, tag, margin
            if best is None:
                raise ValueError((s, k, "original lost"))
            delta, t, result, tag, margin = best
            model = Model(g, *observables(m, t[:-1], g.z))
            f = model.profile("flex")
            if abs(f.cost - anchor - delta) > 1.0e-7:
                raise ValueError("gas comparison")
            fixed, constant = [model.profile(q).cost for q in MODES[:2]]
            names = box.labels + ["training"]
            bottleneck = "|".join(
                dict.fromkeys(
                    q for q, v in zip(names, margin, strict=True) if v < 0.00002
                )
            )
            gates.extend([s, k, q, v] for q, v in zip(names, margin, strict=True))
            summary.append(
                [
                    s,
                    k,
                    tag,
                    initial - base,
                    top - base,
                    result.chi - base,
                    objective(x / scale)[0] * 4,
                    delta,
                    f.cost,
                    fixed,
                    constant,
                    *f.x,
                    ratio(m, t[:-1]),
                    result.offset,
                    min(margin),
                    bottleneck,
                    *[format(v, ".17g") for v in np.r_[t[-1], t[:-1]]],
                    *([""] * (14 - len(t))),
                ]
            )
            print(
                s,
                k,
                round(result.chi - base, 4),
                round(delta, 4),
                bottleneck,
                flush=True,
            )
    write(
        a.out / "gas_refit.csv",
        "sample model start original limit candle_clock before after flex fixed constant eta etaM mass depletion calibration scatter R step minimum binding scale h "
        + " ".join(f"p{i}" for i in range(1, 13)),
        summary,
    )
    write(
        a.out / "gas_attempts.csv",
        "sample model seed status allowed margin candle_clock delta",
        trials,
    )
    write(a.out / "gas_gates.csv", "sample model test slack", gates)


if __name__ == "__main__":
    run(options())
