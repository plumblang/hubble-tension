"""How many distinguishable window predictions remain, allowing either calibration?"""

from collections import Counter

import numpy as np

from cluster_fit import table
from control_design import LOOKUP, PAIRS, TRIPLES, Z, logs, profile, reference, windows
from joint import MAIN
from local_summary import candidates
from releases import MODELS, options, write

# isort: split
from disk_refit import CUT

EPS = (0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.01, 0.02, 0.03)
TARGET = LOOKUP[5, 13]
TOL = 1.0e-9


def penalties(a):
    result = {}
    for label, fields, metric, count in [
        ("gas_scan", ["mode"], "cost", 3),
        ("gas_wan_scan", ["rule", "scatter"], "cost", 5),
        ("gas_sze", ["plasma", "errors"], "chi", 9),
    ]:
        data = table(a.out / (label + ".csv"))

        def rule(q, fields=fields):
            return tuple(q[t] for t in fields)

        ref = {
            (q["sample"], rule(q)): float(q[metric])
            for q in data
            if q["model"] == "lcdm" and q["stage"] == "continued"
        }
        temp = {}
        for q in data:
            if q["stage"] in ("continued", "repair"):
                key = q["stage"], q["sample"], q["model"]
                temp.setdefault(key, []).append(
                    float(q[metric]) - ref[q["sample"], rule(q)]
                )
        for key, panel in temp.items():
            if len(panel) != count:
                raise ValueError(key)
            result.setdefault(key, []).append(max(panel))
    return result


def retained(a):
    prior = table(a.out / "scorecard.csv")
    active = [q for q in prior if q["paired_calibrations"] == "1"]
    selected = {
        (r["sample"], r["model"]): "repair"
        if r["flow_disks"] == "needs_repair"
        else "continued"
        for r in active
    }
    result = {
        (s, k): (law, t, A)
        for law, s, k, t, A in candidates(a)
        if selected.get((s, k)) == law
    }
    if set(result) != set(selected):
        raise ValueError("could not bind the repaired parameters")
    return result


def overview(a):
    data = retained(a)
    keys = sorted({k for _, k in data})
    local = {
        (r["law"], r["sample"], r["model"]): r
        for r in table(a.out / "local_summary.csv")
    }
    gas = penalties(a)
    estimates = np.zeros((len(keys), 2, len(Z)))
    rows = []
    for i, k in enumerate(keys):
        for j, s in enumerate(MAIN):
            stage, t, A = data[s, k]
            r = local[stage, s, k]
            tests = gas[stage, s, k]
            if (
                len(tests) != 3
                or max(*tests, float(r["delta_chi"])) > 3.84
                or float(r["flow"]) > CUT
                or r["extended"] != "within"
            ):
                raise ValueError((k, s, tests))
            m = MODELS[k]
            y = logs(m, t, windows(64))
            diff = max(abs(y - logs(m, t, windows(32))))
            if not diff < 2.0e-11:
                raise ValueError((k, s, "quadrature"))
            estimates[i, j] = y
            rows.append(
                [
                    k,
                    s,
                    stage,
                    r["h"],
                    r["R"],
                    r["dt_Gyr"],
                    r["offset"],
                    float(r["delta_chi"])
                    - float(local["continued", s, "lcdm"]["delta_chi"]),
                    float(r["delta_Q"])
                    - float(local["continued", s, "lcdm"]["delta_Q"]),
                    r["flow"],
                    *tests,
                    r["dust025"],
                    r["dust030"],
                    A,
                    diff,
                    *np.exp(y),
                ]
            )
    write(
        a.out / "retained.csv",
        "model sample stage H0 R elapsed step training dQ flow gas pressure distance dust025 dust030 scale quadrature "
        + " ".join(f"r{i}" for i in range(2, 28)),
        rows,
    )
    return keys, estimates


def cover(low, high, keys):
    # Each chosen interval is disjoint from every earlier one. Each of the
    # resulting right endpoints covers a group of intervals. The same number
    # gives a packing lower bound and a cover upper bound.
    if not np.all(low <= high):
        raise ValueError("empty interval")
    groups = []
    hit = -np.inf
    for j in sorted(range(len(keys)), key=lambda j: (high[j], keys[j])):
        if low[j] > hit:
            hit = high[j]
            groups.append((j, hit, []))
        if not low[j] <= hit <= high[j]:
            raise ValueError("cover")
        groups[-1][2].append(j)
    return groups


def depth(l, u):
    # Maximum overlap occurs at a left endpoint. Include touching intervals.
    y = np.sort(l)
    return int(
        max(np.arange(1, len(y) + 1) - np.searchsorted(np.sort(u), y, side="left"))
    )


def pairs(a, keys, y):
    i, j = PAIRS.T
    v = y[:, :, j] - y[:, :, i]
    ref = keys.index("lcdm")
    profiles = []
    order = []
    chosen = []
    memberships = []
    lcdm = reference(64)
    pure = lcdm(j, np.ones(len(j))) - lcdm(i, np.ones(len(i)))
    for e in EPS:
        rows = []
        for n, (p, q) in enumerate(PAIRS):
            lower = v[:, :, n].min(1) - 2 * e - TOL
            upper = v[:, :, n].max(1) + 2 * e + TOL
            separated = cover(lower, upper, keys)
            others = (lower > upper[ref]) | (upper < lower[ref])
            excluded = (lower > 2 * e + TOL) | (upper < pure[n] - 2 * e - TOL)
            d = depth(lower, upper)
            row = [
                e,
                Z[p],
                Z[q],
                len(separated),
                d,
                others.sum(),
                excluded.sum(),
                np.exp(lower.min()),
                np.exp(upper.max()),
            ]
            rows.append((row, separated, lower, upper))
            profiles.append(row)
        winner = max(
            range(len(rows)),
            key=lambda n: (rows[n][0][3], -rows[n][0][4], rows[n][0][5]),
        )
        for label, n in [("most", winner), ("target", TARGET)]:
            row, groups, lower, upper = rows[n]
            order.append([label, *row])
            for rank, (r, hit, members) in enumerate(groups):
                chosen.append(
                    [
                        label,
                        e,
                        rank + 1,
                        keys[r],
                        len(members),
                        np.exp(lower[r]),
                        np.exp(hit),
                        min(hit - lower[members]),
                        min(upper[members] - hit),
                    ]
                )
                for t in members:
                    memberships.append(
                        [
                            label,
                            e,
                            rank + 1,
                            keys[r],
                            keys[t],
                            *np.exp(v[t, :, n]),
                            np.exp(lower[t]),
                            np.exp(upper[t]),
                            np.exp(hit),
                        ]
                    )
    fields = "log_bound low high disjoint max_overlap misses_frozen_lcdm misses_any_lcdm lo hi"
    write(a.out / "resolving_pairs.csv", fields, profiles)
    write(a.out / "resolving_choice.csv", "choice " + fields, order)
    write(
        a.out / "resolving_cover.csv",
        "choice log_bound i selected size lower hit left_margin right_margin",
        chosen,
    )
    write(
        a.out / "resolving_members.csv",
        "choice log_bound i selected model common step lower upper hit",
        memberships,
    )


def triples(a, keys, y):
    om, _, width = profile(y, 16)
    other = profile(y, 32)[-1]
    err = float(np.max(abs(width - other)))
    if err > 1e-10:
        raise ValueError("triplet stability")
    floor = np.min(width, axis=1) / 4
    if max(floor[keys.index("lcdm")]) > TOL:
        raise ValueError("reference")
    grid = np.apply_along_axis(np.median, 0, floor)
    links = (1, 10, 25)
    earlier = list(map(tuple, TRIPLES)).index(links)
    selected, rows, report = [], [], []
    for e in EPS:
        wins = (floor > e + TOL).sum(axis=0)
        best = max(range(len(wins)), key=lambda j: (wins[j], grid[j]))
        for name, v in [("most", best), ("earlier", earlier)]:
            selected.append([name, e, *Z[TRIPLES[v]], wins[v], grid[v], err])
            for q, k in enumerate(keys):
                rows.append(
                    [
                        name,
                        e,
                        k,
                        *Z[TRIPLES[v]],
                        *om[q, :, v],
                        *width[q, :, v] / 4,
                        floor[q, v],
                        int(floor[q, v] > e + TOL),
                    ]
                )
        for j in range(len(wins)):
            report.append([e, *Z[TRIPLES[j]], wins[j], grid[j]])
    h = "log_bound low mid high separated median_bound"
    write(a.out / "resolving_triples.csv", h, report)
    write(a.out / "resolving_front.csv", "choice " + h + " quadrature", selected)
    write(
        a.out / "resolving_detail.csv",
        "choice log_bound model low mid high omega_common omega_step common_bound step_bound either_bound separated",
        rows,
    )
    print("chosen designs", Counter(tuple(q[2:5]) for q in selected))


def run(a):
    k, y = overview(a)
    pairs(a, k, y)
    triples(a, k, y)


if __name__ == "__main__":
    run(options())
