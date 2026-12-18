"""Test whether the initial growth needed by existing data can come from earlier dust."""


import numpy as np
from scipy.integrate import solve_ivp

from cluster_fit import table
from growth_intersection import IDS, Z, design, solve
from pair_growth import histories
from pair_refit import BEGIN, make
from regular import amplitude, regular
from releases import Library, options, write
from tracers import wiggle_cov

# isort: split
from growth import START


def shapes(a):
    for side, _, law, bg in histories(a):
        yield "point", side, law, bg
    for tag in ("pair", "tail"):
        for r in table(a.out / (tag + "_repair.csv")):
            x = np.array([float(r[k]) for k in ("h", "omega", "b", "scale")])
            yield tag, r["side"], r["sample"], make(x, float(r["dust"]))


def transfer(bg):
    def ode(n, f):
        _F, o, s = bg.coefficients(n)[:3]
        return 1.5 * o - f**2 - (2 - s) * f

    sol = solve_ivp(
        ode, (BEGIN, START), [0.0, 1.0], method="DOP853", rtol=2.0e-12, atol=1.0e-14
    )
    if not sol.success or np.min(sol.y) < 0 or np.max(sol.y) > 1 + 1.0e-12:
        raise ValueError("barrier")
    return tuple(sol.y[:, -1])


def minimum(blocks, budget, at):
    cuts = dict(zip(blocks, budget, strict=True))

    def ok(f):
        return amplitude(blocks, np.array([1.0, f]), cuts)[0] == "inside"

    lo = 0.0
    if ok(lo):
        return lo
    if not ok(at):
        raise ValueError("not feasible")
    # Initial-value vectors satisfying the ellipsoids form a convex set.
    for _ in range(42):
        mid = 0.5 * (lo + at)
        if ok(mid):
            at = mid
        else:
            lo = mid
    return at


def bound(bg):
    u = bg.coefficients(BEGIN)[1]
    D, G = regular(u, 0.0)
    y = G / D
    low, high = np.floor(y * 1.0e6 - 0.1) / 1.0e6, np.ceil(y * 1.0e6 + 0.1) / 1.0e6
    if not 0 < low < y < high < 1:
        raise ValueError("regular limit")
    return u, y, low, high


def fitted(bg, blocks, kind):
    _, _, lo, hi = bound(bg)
    wide = kind.endswith("_wide")
    fit = solve(
        blocks, wide=wide, cone=(0.0, hi if kind.startswith("regular") else 1.0)
    )
    # Use the more demanding lower end for a positive example, the
    # generous upper end for a conflict. No rounding away the distinction.
    upper = 1.0
    if kind.startswith("regular"):
        upper = lo if fit.maximum < 1 else hi
        if upper == lo:
            fit = solve(blocks, wide=wide, cone=(0.0, lo))
    if not (fit.maximum < 1 or fit.lower > 1):
        raise ValueError("indeterminate")
    return fit, upper


def run(a):
    lib = Library(a.std)
    obs = {k: lib.block(v) for k, v in IDS.items()}
    w = wiggle_cov(a)
    rows, traces, limits, coefficients, bounds = [], [], [], [], []
    for stage, s, law, bg in shapes(a):
        key = [stage, s, law]
        t = bg.r.theta
        q = bound(bg)
        reach = transfer(bg)
        bounds.append([*key, bg.om, *t, bg.r.amp[0], *q, *reach])
        old = None
        for tag, start in (("local", START), ("full", BEGIN)):
            now, y, g = design(bg, obs, w, start=start)
            if tag == "local":
                old = solve(g, cone=reach).maximum
            for name, B in g.items():
                for j, v in enumerate(B):
                    coefficients.append(
                        [*key, tag, name, j, *(format(z, ".17g") for z in v)]
                    )
            policies = (
                ["local"] if tag == "local" else ["full", "regular", "regular_wide"]
            )
            for policy in policies:
                f, upper = fitted(bg, g, policy)
                if policy == "full" and abs(old - f.maximum) > 3.0e-6:
                    raise ValueError("transfer")
                D, F = f.initial
                rate = np.clip(F / D, 0, upper)
                ok = f.maximum < 1
                need = minimum(g, f.budget, rate) if ok else ""
                tight = "|".join(
                    k
                    for k, v in zip(g, f.chi / f.budget, strict=True)
                    if v > f.maximum - 1.0e-6
                )
                rows.append(
                    [
                        *key,
                        policy,
                        upper,
                        "inside" if ok else "conflict",
                        f.maximum,
                        f.lower,
                        tight,
                        need,
                        rate,
                        now @ f.initial,
                        *(format(v, ".17g") for v in [D, F, *f.tilt]),
                    ]
                )
                for k, v, loss, cut in zip(g, f.weights, f.chi, f.budget, strict=True):
                    limits.append(
                        [*key, policy, k, loss, format(cut, ".17g"), format(v, ".17g")]
                    )
                for z, v in zip(Z, y @ f.initial, strict=True):
                    traces.append([*key, policy, z, v])
    cols = "stage side law "
    for name, header, data in [
        (
            "initial",
            "dust h omega b scale fraction rate lower upper propagated_min propagated_max",
            bounds,
        ),
        (
            "regular",
            "choice ceiling result upper lower tight need initial amplitude displacement velocity tilt1 tilt2",
            rows,
        ),
        ("rates", "choice z f_sigma8", traces),
        ("matrices", "epoch data row D F constant", coefficients),
        ("limits", "choice data chi cut weight", limits),
    ]:
        write(a.out / f"pair_{name}.csv", cols + header, data)


if __name__ == "__main__":
    run(options())
