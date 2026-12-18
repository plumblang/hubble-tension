"""A trace for every specification, separating frozen, refitted and extrapolated tests."""

from collections import Counter

import numpy as np
from scipy.spatial.distance import cdist

from checks import points
from cluster_fit import table
from cross_survey import intersect, limits, terms
from decisions import lookup
from joint import MAIN, Bench
from menu_refit import AllLimits
from menu_verify import points as witnesses
from releases import MODELS, options, write
from reserve import NONE
from survivor_ratio import FORMS

# isort: split
from observations import K
from physics import rates

GRID = np.linspace(0, 2.5, 1001)
X64, W64 = np.polynomial.legendre.leggauss(64)


def flag(cp, om):
    if cp < om - 1.0e-8:
        return "negative"
    return "border" if cp < om + 1.0e-8 else "nonnegative_grid"


def snapshot(args):
    for case, s, k, t, a in witnesses(args.out):
        yield case, s, k, t, a
    for r in table(args.out / "high_fit.csv"):
        if r["result"] == "within":
            t = np.array(
                [float(r[k]) for k in ["h", *[f"p{j}" for j in range(1, 13)]] if r[k]]
            )
            yield "continued", r["sample"], r["model"], t, float(r["amplitude"])


def clock(m, t, lo, hi):
    x, w = X64, W64
    z = (hi + lo + (hi - lo) * x) / 2
    return K / t[0] * (hi - lo) / 2 * (w @ (m.evaluate(z, t)[0] / (1 + z)))


def inspect(args):
    records = []
    items = list(snapshot(args))
    for fit in ("menu", "continued"):
        for s in MAIN:
            values = []
            rows = []
            for case, sample, k, t, _ in items:
                if case != fit or s != sample:
                    continue
                m = MODELS[k]
                y = rates(m, t, GRID)
                r = m.evaluate(GRID, t)[0]
                sl = 1.5 * y[:, 1] / y[:, 0]
                if (
                    np.min(r) <= 0
                    or np.max(abs(y[:, 0] * r**2 * (1 + GRID) ** 3 - 1)) > 1.0e-8
                ):
                    raise ValueError(k)
                age = clock(m, t, 0.0, 2.5)
                dt = clock(m, t, 0.7, 1.5)
                if (
                    abs(age - m.elapsed(t, 0.0, 2.5)) > 2.0e-7
                    or abs(dt - m.elapsed(t, 0.7, 1.5)) > 1.0e-7
                ):
                    raise ValueError("time integration")
                j = np.argmin(y, axis=0)
                cp = y[j[1], 1]
                rows.append(
                    [
                        fit,
                        s,
                        k,
                        len(t),
                        m.code(),
                        age,
                        dt,
                        min(sl),
                        max(sl),
                        y[j[0], 0],
                        GRID[j[0]],
                        cp,
                        GRID[j[1]],
                        flag(cp, 0.25),
                        flag(cp, 0.30),
                    ]
                )
                values.append(np.log(r))
            # Compare shapes, removing the normalization. Symmetric L-infinity
            # on this mesh is only an operational near-duplicate diagnostic.
            distance = cdist(values, values, metric="chebyshev")
            np.fill_diagonal(distance, np.inf)
            lcdm = next(j for j, r in enumerate(rows) if r[2] == "lcdm")
            for j, row in enumerate(rows):
                nearest = int(np.argmin(distance[j]))
                records.append(
                    [
                        *row,
                        rows[nearest][2],
                        distance[j, nearest],
                        0 if j == lcdm else distance[j, lcdm],
                        np.sum(distance[j] <= 1.0e-6),
                        np.sum(distance[j] <= 0.005),
                    ]
                )
    write(
        args.out / "menu_physics.csv",
        "fit sample model parameters menu_nats elapsed_Gyr dt07_15_Gyr min_s max_s density_cap z_density canonical_cap z_canonical dust025 dust030 nearest log_gap gap_lcdm duplicates nearly",
        records,
    )


def fixed(b):
    out = b.args.out
    box = AllLimits(b)
    audit = lookup(out, "joint_audit", "fit", "sample", "model")
    rows = []
    for s in MAIN:
        for k, v in points(out, s, NONE).items():
            prior = audit[NONE, s, k]
            if prior["geometry"] != "witness":
                rows.append(
                    [
                        s,
                        k,
                        prior["geometry"],
                        prior["missed_DES"],
                        "not_reached",
                        prior["first"],
                        "miss",
                        "",
                        "",
                    ]
                )
                continue
            m = MODELS[k]
            live = intersect(box.g.allowed(m, v.theta)[2], box.rays(m, v.theta))
            if not live:
                raise ValueError((s, k, "51 witness missing"))
            first = ""
            for (name, g), budget in zip(
                box.radial.items(), box.rad_limit, strict=True
            ):
                r, d = m.evaluate(g.z, v.theta)
                allowed = limits(*terms(name, g, r, d), budget)[2]
                live = intersect(live, allowed)
                if not live:
                    first = "radial_" + name
                    break
            passed = live and not prior["missed_DES"]
            lower, upper = max(live, key=lambda t: t[1] - t[0]) if live else ("", "")
            rows.append(
                [
                    s,
                    k,
                    prior["geometry"],
                    prior["missed_DES"],
                    "within" if live else "miss",
                    first or prior["first"],
                    "within" if passed else "miss",
                    lower,
                    upper,
                ]
            )
    write(
        out / "menu_frozen.csv",
        "sample model geometry51 missed_DES with_radial first result lo hi",
        rows,
    )


def summary(args):
    out = args.out
    fit = lookup(out, "menu_refit", "sample", "model")
    frozen = lookup(out, "menu_frozen", "sample", "model")
    high = lookup(out, "high_fit", "sample", "model")
    sep, rest, hsep, hrest = [
        {k[0]: r for k, r in lookup(out, key, "model").items()}
        for key in ("separation", "remainder", "high_separation", "high_cover")
    ]
    reports = []
    totals = []
    for k in MODELS:
        common = fit[MAIN[0], k]
        if common["result"] != fit[MAIN[1], k]["result"]:
            raise ValueError("different refit status")
        if common["radial"] != "common":
            reason = (
                "radial" if common["radial"] == "excluded" else "reduction_sensitive"
            )
            detail = common["outside"]
        elif k in FORMS.values():
            reason, detail = "contrast_bound", "yfive|dovekie"
        elif k in sep:
            reason, detail = "projection_" + sep[k]["group"], sep[k]["source"]
        elif k in rest and rest[k]["result"] == "covered":
            reason, detail = "numerical_cover", rest[k]["keys"]
        elif common["result"] == "witness":
            reason, detail = "witness", ""
        else:
            raise ValueError(k)
        advanced = reason == "witness"
        if not advanced:
            tag, source = "not_advanced", ""
        elif k in ("exponential", "indexpower"):
            tag = "analytic_AP"
            source = "unified|split281_AP" + ("|mgs" if k == "indexpower" else "")
        elif k in hsep:
            tag, source = "projection_" + hsep[k]["group"], hsep[k]["source"]
        elif k in hrest and hrest[k]["result"] == "covered":
            tag, source = "numerical_cover", hrest[k]["keys"]
        elif all(high[s, k]["result"] == "within" for s in MAIN):
            tag, source = "witness", ""
        else:
            raise ValueError(k)
        row = [k, reason, detail, tag, source]
        for s in MAIN:
            r, f = fit[s, k], frozen[s, k]
            tail = high.get((s, k), {})
            row.extend(
                [
                    f["result"],
                    f["first"],
                    r["R"],
                    r["chi2"],
                    r["Q"],
                    r["loss"],
                    r["shift"],
                    tail.get("fixed_result", ""),
                    tail.get("seed", ""),
                    tail.get("R", ""),
                    tail.get("chi", ""),
                    tail.get("Q", ""),
                    tail.get("shift", ""),
                ]
            )
        reports.append(row)
    fields = [
        "frozen",
        "frozen_source",
        "R",
        "chi",
        "Q",
        "loss",
        "shift",
        "high_fixed",
        "high_search",
        "high_R",
        "high_chi",
        "high_Q",
        "high_shift",
    ]
    write(
        out / "ledger.csv",
        "model refit source continuation continuation_source "
        + " ".join(s + "_" + f for s in MAIN for f in fields),
        reports,
    )
    for where, i in (("57", 1), ("extended", 3)):
        for code, n in sorted(Counter(r[i] for r in reports).items()):
            totals.append([where, code, n])
    write(out / "ledger_counts.csv", "panel outcome count", totals)
    scores = []
    for name, data, y in [("57", fit, "chi2"), ("extended", high, "chi")]:
        for s in MAIN:
            base = data[s, "lcdm"]
            for (sample, k), r in data.items():
                if s != sample or not r["Q"]:
                    continue
                m = MODELS[k]
                coeff = len(m.box()[0])
                if abs(float(r["Q"]) - float(r[y]) - 2 * (coeff + m.code())) > 2.0e-5:
                    raise ValueError("cost")
                scores.append(
                    [
                        name,
                        s,
                        k,
                        coeff,
                        m.code(),
                        float(r[y]) - float(base[y]),
                        2 * (coeff - 2) + 2 * m.code(),
                        float(r["Q"]) - float(base["Q"]),
                        float(r["R"]),
                        float(r["shift"]),
                    ]
                )
    write(
        out / "scores.csv",
        "panel sample model k nats delta_chi penalty delta_Q R shift",
        scores,
    )


if __name__ == "__main__":
    args = options()
    fixed(Bench(args))
    summary(args)
    inspect(args)
