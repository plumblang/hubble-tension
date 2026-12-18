"""Separate witnesses, exclusions under specified premises and unresolved searches."""

from collections import Counter

from cluster_fit import table
from joint import MAIN
from releases import options, write
from resolving_cone import TRIALS
from resolving_refit import BOUND


def run(a):
    data = table(a.out / "resolving_joint.csv")
    curves = sorted({r["model"] for r in data})
    misses = {
        r["model"]: int(r["separated"])
        for r in table(a.out / "resolving_detail.csv")
        if r["choice"] == "most" and float(r["log_bound"]) == BOUND
    }
    records = {(r["mock"], r["sample"], r["model"]): r for r in data}
    if set(curves) != set(misses) or len(records) != len(data):
        raise ValueError("different candidates")
    prior = {}
    for method in ("cone", "simplex", "screen", "tiles"):
        for r in table(a.out / ("resolving_" + method + ".csv")):
            key = r["mock"], r["rule"], r["model"]
            if prior.get(key, "open") != "open":
                raise ValueError("duplicate result")
            prior[key] = method if r.get("result", "covered") == "covered" else "open"
    sequence, totals = [], []
    for mock in MAIN:
        for rule in TRIALS:
            selected = Counter()
            for k in curves:
                u, v = [records[mock, s, k] for s in MAIN]
                if (
                    u["embedded"] != v["embedded"]
                    or min(int(x["cluster_ok"]) for x in [u, v]) != 1
                ):
                    raise ValueError("failed previous tests")
                success = sum(int(x[rule]) for x in [u, v])
                if success:
                    status = "both" if success == 2 else "one"
                else:
                    status = prior.pop((mock, rule, k))
                selected[status] += 1
                original = sum(
                    int(float(x["previous_bound"]) < BOUND * TRIALS[rule] / 2)
                    for x in [u, v]
                )
                for name, flag in [
                    ("common", int(u[rule])),
                    ("offset", int(v[rule])),
                    ("embedded", int(u["embedded"])),
                    ("before_any", original > 0),
                    ("before_both", original > 1),
                    ("any", success > 0),
                    ("recovered_among_separated", success > 0 and misses[k]),
                    ("both_among_separated", success == 2 and misses[k]),
                ]:
                    selected[name] += int(flag)
                sequence.append(
                    [
                        mock,
                        rule,
                        k,
                        misses[k],
                        u["embedded"],
                        original,
                        u["bound"],
                        v["bound"],
                        u[rule],
                        v[rule],
                        status,
                    ]
                )
            cols = "embedded before_any before_both common offset any both one recovered_among_separated both_among_separated cone simplex screen tiles open"
            totals.append(
                [mock, rule, len(curves), *[selected[c] for c in cols.split()]]
            )
    if prior:
        raise ValueError("orphaned records")
    write(
        a.out / "resolving_status.csv",
        "mock rule model separated embedded original common_bound offset_bound common offset status",
        sequence,
    )
    write(a.out / "resolving_totals.csv", "mock rule specifications " + cols, totals)


if __name__ == "__main__":
    run(options())
