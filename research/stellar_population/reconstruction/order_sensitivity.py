"""Keep the distance operators fixed as the supernova covariance axes change."""

import argparse
import csv
from decimal import Decimal, localcontext
import io
import os
from pathlib import Path
from string import Template

import numpy as np

from blocks import FIXED, LIMITS, Inputs, scores
from direct import analyze, calibrate, cap_axis, check, fit, pair
from project import axes, table
from release import GAIN, HERE, permutation, read, require
from verify import Replay, disposition, interval, verify_claims

ALTERNATIVE = {
    "little_h": "0.69025903395463",
    "b": "0.02256643593513",
    "bc": "0.13864791444222",
    "M_B": "-19.38511636 mag",
    "delay": "0.25 Gyr",
}


def assignment(data):
    q = permutation()
    z = np.array([Decimal(r["zHD"]) for r in data.rows])
    np.testing.assert_array_equal(z, z[q])
    changed = q != np.arange(len(q))
    require(changed.sum() == 80 and len(set(z[changed])) == 35, "different ties")
    require(changed[data.indices].sum() == 15, "different calibrators")
    for matrix in data.matrices.values():
        back = np.argsort(q)
        reordered = matrix[np.ix_(q, q)]
        np.testing.assert_array_equal(reordered[back][:, back], matrix)
        np.linalg.cholesky(reordered)
    return q


def projections(data):
    f = fit(data)
    pos = calibrate(data)
    alt = calibrate(data, assignment(data))
    base = analyze(data, f, pos)
    direction = 0.95 * base["axis"]
    common = pair(data, f, alt, direction)
    check("identical host shifts", common, base["shifts"], 1e-12)
    for tag, ceiling in alt.ceilings.items():
        floor = np.linalg.eigvalsh(
            ceiling - f.covariance - np.outer(direction, direction)
        )[0]
        require(floor > 0, f"no slack in {tag}")
        print(f"Same maps, candidate {tag} slack {floor:.10f} mag^2")

    w = alt.weights
    k = alt.ceilings["STATONLY"] - f.covariance
    require(np.linalg.eigvalsh(k)[0] > 0, "no statistical slack")
    radius = np.sqrt(w @ k @ w)
    boundary = pair(data, f, alt, k @ w / radius, interior=False)
    center = w @ (f.matched @ (data.pattern * GAIN))
    check(
        "candidate extrema",
        boundary @ w,
        center + np.array([-1, 1]) * f.length * radius,
        1e-12,
    )
    cap = cap_axis(f, (data.table6[:, 1] + 0.0005) ** 2)
    limited = pair(data, f, alt, cap)
    check("unchanged capped maps", limited, base["restricted"], 1e-12)
    check(
        "candidate capped",
        limited @ w,
        center + np.array([-1, 1]) * f.length * (w @ cap),
        1e-12,
    )
    require((boundary @ w)[0] > 0.0421931262, "candidate minimum below witness")
    require((base["shifts"] @ pos.weights)[0] < 0.04511842, "positional floor")
    yield "positional-pair", pos, base["shifts"], FIXED, ("ladder", None)
    yield "positional-extrema", pos, base["endpoints"], FIXED, ("ladder", None)
    yield "positional-capped", pos, base["restricted"], FIXED, (None, None)
    yield "positional-positive", pos, base["positive"], FIXED, (None, None)
    yield "mapped-pair-original", alt, common, FIXED, ("sn_shape", "sn_shape")
    yield "mapped-pair", alt, common, ALTERNATIVE, (None, None)
    yield "mapped-extrema", alt, boundary, ALTERNATIVE, (None, None)
    yield "mapped-capped", alt, limited, ALTERNATIVE, (None, None)


def stage(run, name, hosts, weights, values, point, mapped):
    source = run.work / name
    text = Template((HERE / "ordered.plumb.in").read_text()).substitute(
        order="the forward candidate permutation"
        if mapped
        else "the positional assignment",
        h=point["little_h"],
        b=point["b"],
        bc=point["bc"],
        mb=point["M_B"],
    )
    columns = dict(
        weight=weights,
        center=(values[0] + values[1]) / 2,
        change=(values[1] - values[0]) / 2,
    )
    raw = table(hosts, columns)
    with localcontext() as ctx:
        ctx.prec = 40
        rows = list(csv.DictReader(io.StringIO(raw)))
        mid, half = (
            sum(Decimal(r["weight"]) * Decimal(r[col]) for r in rows)
            for col in ("center", "change")
        )
        check(
            "serialized endpoints",
            [float(mid - half), float(mid + half)],
            values @ weights,
            1e-11,
        )
    transfer = Template((HERE / "ordered_transfer.plumb.in").read_text())
    files = {
        "hosts.json": axes(hosts, "host"),
        "responses.csv": raw,
        "transfer.plumb": transfer.substitute(mid=f"{mid:f}", half=f"{half:f}"),
        "sums.plumb": (HERE / "ordered_check.plumb.in").read_text(),
        "ordered.plumb": text,
    }
    if not run.replay:
        source.mkdir()
        for file, content in files.items():
            (source / file).write_text(content)
        run.run(source, "lock", ".")
    for file, content in files.items():
        require(
            (source / file).read_bytes() == content.encode(), "different staged " + file
        )
    run.run(source, "lock", "--check", ".")
    sums = run.receipt(source, name + "-check", "check", "sums.plumb")
    verify_claims(sums, {"projected": "conditional_result"})
    return source


def verify_point(body, inp, point, side, correction, failure):
    summary = body["audit_summary"]
    require(
        summary["tested_domain"]["fixed"] == {**point, "side": str(side)}
        and summary["experiment"]
        == dict(
            name="lower" if side == -1 else "upper", theory="frozen", free_parameters=[]
        )
        and summary["status"] == ("contradicted" if failure else "accommodation")
        and summary["coverage"] == "complete",
        "different point or decision",
    )
    full = scores(inp, correction, point)
    profile = scores(inp, correction, point, profile_age=True)
    require(
        set(body["findings"]) == {"std.cosmology.expansion::" + k for k in full},
        "incomplete findings",
    )
    other = {}
    for key, value in full.items():
        finding = body["findings"]["std.cosmology.expansion::" + key]
        lo, hi = interval(finding["measures"])
        fail = failure and key in (failure, "global_joint")
        require(
            disposition(finding) == ("conflict" if fail else "compared"),
            f"wrong {key} decision",
        )
        if key == "global_joint":
            require(
                "regime.cand.transfer" in finding["assumptions"]["assumptions"],
                "missing transfer assumption",
            )
        else:
            require((value > LIMITS[key]) == (key == failure), f"wrong {key} budget")
        if key == "global_joint" and failure:
            require(
                lo - 1e-8 <= profile[key] <= value <= hi + 1e-8,
                "different joint interval",
            )
        else:
            check(key, lo, value, 1e-8)
            check(key, hi, value, 1e-8)
        if key not in ("ladder", "global_joint"):
            other[key] = (lo, hi)
    print(
        f"  {correction:.12f} mag   ladder {full['ladder']:.9f}   shape {full['sn_shape']:.9f}   "
        f"joint at zero age shift {full['global_joint']:.9f}   {summary['status']}"
    )
    return other


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plumb", "std", "mapped_std", "r22", "pp", "work"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    work = args.work.resolve()
    require(
        not any((p / ".git").exists() for p in [work, *work.parents]),
        "use external scratch",
    )
    libraries = (
        Inputs(args.std.resolve()),
        Inputs(args.mapped_std.resolve(), mapped=True),
    )
    data = read(args.r22, args.pp)
    if not args.replay:
        work.mkdir(parents=True)
    for name, cal, values, point, failures in projections(data):
        mapped = name.startswith("mapped-")
        inp = libraries[mapped]
        os.environ["PLUMB_STD_DATA_DIR"] = str(inp.std)
        run = Replay(args.plumb.resolve(), work, args.replay, inputs=inp)
        root = stage(run, name, data.hosts, cal.weights, values, point, mapped)
        shifts = values @ cal.weights
        print(name, f"separation {1000 * (shifts[1] - shifts[0]):.9f} mmag")
        pair_scores = []
        for side, case, c, failure in zip(
            (-1, 1), ("lower", "upper"), shifts, failures, strict=True
        ):
            body = run.receipt(
                root, name + "-" + case, "audit", "ordered.plumb", "--case", case
            )
            pair_scores.append(verify_point(body, inp, point, side, c, failure))
        require(
            len(pair_scores[0]) == 7 and pair_scores[0] == pair_scores[1],
            "another cut changed",
        )


if __name__ == "__main__":
    main()
