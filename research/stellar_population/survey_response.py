"""Check recovery alternatives and a time-dependent calibration on the eleven-host design."""

import argparse
from decimal import Decimal as D
from pathlib import Path

import numpy as np

from panel_check import PANEL, Run, old, output
from panel_rows import COUNTS, HOSTS, NUMERATORS, STEP, build, inj, packed, require
from panel_selection import SHARES, example, means

SRC = PANEL.parent / "survey"
INPUTS = old.REDUCTIONS / "survey"
LOCK = "644c78bde1fe4b40942e8224f15da7406116527633d05404006a44adf637bcc1"
PINS = {
    "exposures": "4397331fea7e5c094bdc9be2b78be771b47b5493a0232e4a26d94a138a57308b",
    "membership": "139ac7e5e8df7e29a47f82fa3b25859ac97b0e2a20fd3869278341a61181c188",
    "selection": "919729fe7df2c3e15d35529cd91a8258769dbb1855a4c74e637f0bccf04fbd4d",
    "star1177": "a2bda7144c292752e7f082ad9c4bf64fd3d00f5384969883721fe07cc246e2d0",
}
PASS = {
    "catalogue_counts",
    "unseen_candidates",
    "membership",
    "one_exposure",
    "reference_cancels",
    "calibration_range",
    "all_frames",
    "scalar_match",
    "ordered_dates",
    "local_minimum",
}


def table(name):
    return old.rows(inj.checked(INPUTS / (name + ".csv"), PINS[name]))


def units(value):
    u = D(value) * 10**27
    require(u == int(u) and u > 0, "invalid inverse sensitivity")
    return int(u)


def records(d):
    links = [r for r in table("membership") if r["equation0"]]
    by_id = {(r["host"], r["id"]): r for r in links}
    require(len(links) == len(by_id) == 515, "duplicate equation")
    exposures = [r for r in table("exposures") if r["proposal"] != "12582"]
    full = {}
    for host in HOSTS:
        group = [r for r in exposures if r["host"] == host and r["band"] == "F160W"]
        values = [units(r["photflam"]) for r in group]
        full[host] = min(values), max(values)
        if host in ("U9391", "N1015", "N7250", "N4424"):
            require({r["proposal"] for r in group} == {"12880"}, "programme mismatch")
    ir = [r for r in exposures if r["host"] == "N3583" and r["band"] == "F160W"]
    require(
        len(ir) == 16 and {r["seconds"] for r in ir} == {"602.937317"},
        "N3583 exposure times",
    )
    spot = table("star1177")
    require(
        sum(int(x["frames"]) for x in spot) == 64
        and min(D(x["min_arcsec"]) for x in spot) > D("7.68"),
        "1177 coverage",
    )
    for label, i, g in zip(d.labels, d.indices, d.group, strict=True):
        host = HOSTS[g]
        r = by_id[host, label.split("_")[-1]]
        require(int(r["equation0"]) == i, "exposure axes")
        a, b = (units(r[k + "_photflam"]) for k in ("min", "max"))
        low, high = full[host]
        require(low <= a <= b <= high, "inverse sensitivity range")
        yield (
            label,
            i,
            g + 1,
            int(r["F160W"]),
            int(r["F160W_inset"]),
            sum(int(r[k]) for k in ("F350LP", "F555W", "F814W")),
            a,
            b,
            low,
            high,
            NUMERATORS[g],
            COUNTS[g],
        )


def sources(d, rows):
    for name in ("panel", "signals", "selection"):
        yield name + ".plumb", (PANEL / (name + ".plumb.in")).read_bytes()
    yield "law.plumb", (old.WORKSPACE / "law.plumb").read_bytes()
    yield "survey.plumb", (SRC / "survey.plumb.in").read_bytes()
    for name, data in d.raw():
        if name in ("tracers.json", "stars.csv", "coefficients.json"):
            yield "data/" + name, data
    yield (
        "data/coverage.csv",
        packed(
            "id row group ir inset optical lo hi field_lo field_hi share members", rows
        ).encode(),
    )
    totals = table("selection")
    require(
        [r["host"] for r in totals] == list(HOSTS)
        and tuple(int(r["fitted"]) for r in totals) == COUNTS,
        "host order",
    )
    yield (
        "data/survey.csv",
        packed(
            "id group fov measured fitted",
            (
                (r["host"], i, r["fov"], r["measured"], r["fitted"])
                for i, r in enumerate(totals, 1)
            ),
        ).encode(),
    )


def report(d, rows):
    x = example(d)
    n = np.ones(len(rows), bool)
    m = means(d.group, n, d.signal) * 1000
    averages = d.assignment / np.array(COUNTS)
    sigma = 1000 * np.sqrt(np.diag(averages.T @ d.metric @ averages))
    np.testing.assert_allclose(
        sigma[[8, 1, 5]], [85.240248, 108.289008, 170.374379], atol=1e-6, rtol=0
    )
    raw = np.array([r[6:10] for r in rows], float)
    drift = np.array([means(d.group, n, v) for v in 2500 * np.log10(raw.T / 19400000)])
    direct = np.where(SHARES >= 0, drift, drift[[1, 0, 3, 2]]) @ SHARES
    np.testing.assert_allclose(
        direct, [2.70471609, 3.01297472, 2.70132170, 3.03083426], atol=1e-8, rtol=0
    )
    gap = SHARES @ m - 1000 * float(STEP)
    ratios = gap / direct[:2]
    require(0.3169 < min(ratios) < max(ratios) < 0.3532, "scalar matching interval")
    for theta in ratios:
        require(0 < theta < 1, "not a fractional response")
    for i, j in ((8, 1), (1, 5), (5, 9)):
        require(drift[3, i] < drift[2, j], "overlapping programme ranges")
    require(
        0.71268 < (m[8] - m[1]) / 2 < 0.71269 and 0.87620 < (m[5] - m[1]) / 2 < 0.87621,
        "turning point",
    )
    depth_change = 1.25 * np.log10(16 / 15)
    np.testing.assert_array_equal(d.hband <= 26.57 + depth_change, x.after)
    require(min(abs(d.hband - 26.57 - depth_change)) > 0.005, "depth edge")
    print(
        f"Archive-template response {direct[0]:.7f} to {direct[1]:.7f} mmag. "
        f"Scalar matching fractions {min(ratios):.7f} to {max(ratios):.7f}."
    )
    return packed(
        "host signal_mmag sigma_mmag min_mmag max_mmag all_min_mmag all_max_mmag",
        (
            (h, f"{m[i]:.9f}", f"{sigma[i]:.9f}", *(f"{x:.9f}" for x in drift[:, i]))
            for i, h in enumerate(HOSTS)
        ),
    )


def findings(items):
    require(
        set(items) == PASS | {"literal_trigger", "missing_recovery"}, "wrong checks"
    )
    for name, data in items.items():
        status = data["disposition"]
        if name == "missing_recovery":
            require(
                status["disposition"] == "blocked"
                and status["reason"] == "domain_violation",
                "missing domain refusal",
            )
        elif name == "literal_trigger":
            require(
                status["outcome"]["outcome"] == "conflict"
                and status["outcome"]["kind"] == "exact_witness",
                "literal trigger should fail",
            )
        else:
            require(status["outcome"]["outcome"] == "conditional_result", name)


def run(binary, r22, pp, std, work, replay):
    require(__debug__, "enable Python checks")
    exp = Run(binary, std, work, replay, lock=LOCK)
    if not replay:
        (exp.source / "data").mkdir(parents=True)
    output(
        exp.source / "plumb.lock",
        inj.checked(SRC / "reviewed.lock", LOCK).read_bytes(),
        replay,
    )
    d = build(r22, pp)
    rows = list(records(d))
    for path, data in sources(d, rows):
        output(exp.source / path, data, replay)
    exp.execute("lock", "--check", ".")
    exp.execute("validate", ".", local_std=False)
    findings(exp.check("survey"))
    output(work / "drift.csv", report(d, rows).encode(), replay)
    print("Survey replay verified. No independent observations supplied.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("r22", "pp", "work"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--plumb", type=Path, required=True)
    parser.add_argument("--std", type=Path, required=True)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    run(
        args.plumb.resolve(),
        args.r22.resolve(),
        args.pp.resolve(),
        args.std.resolve(),
        args.work.resolve(),
        args.replay,
    )
