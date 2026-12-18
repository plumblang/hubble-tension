"""Verify the local repairs, restricted refits and physical controls at fixed parameters."""

import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import batched

import numpy as np

from checks import project
from cluster_fit import table
from continuation import extension
from control_growth import controls
from high_verify import header, source
from joint import Bench
from local_disk_proof import verifier as velocities
from local_disks import hosts
from local_light import restricted
from menu_peaks import verifier as peaks
from menu_verify import geometry, parse, render
from releases import MODELS, options, write
from shared_proof import batch


def groups(args):
    yield list(restricted(args.out))
    repairs = []
    for r in table(args.out / "local_repair.csv"):
        t = np.array(
            [float(r[k]) for k in ["h", *[f"p{j}" for j in range(1, 13)]] if r[k]]
        )
        repairs.append(("repair", r["sample"], r["model"], t, float(r["amplitude"])))
    yield from batched(repairs, 14)


def run(b):
    a = b.args
    if a.future or a.adjust:
        tag = "adjusted" if a.adjust else "window"
        filename = "growth_adjust.csv" if a.adjust else "window_recovery.csv"
        data = table(a.out / filename)
        if a.adjust:
            data = [dict(r, mode=r["freedom"]) for r in data]
        prior = {}
        parts = []
        for mode in ["shape", "scale"] if a.adjust else ["same_ruler", "ratios"]:
            group = []
            for r in data:
                if r["mode"] != mode or r["seed"] == "open":
                    continue
                key = (mode + "_" + r["law"], r["sample"], r["model"])
                prior[key] = dict(r, mcp=r["disks"])
                theta = np.array(
                    [
                        float(r[k])
                        for k in ["h", *[f"p{j}" for j in range(1, 13)]]
                        if r.get(k)
                    ]
                )
                group.append((*key, theta, float(r["amplitude"])))
            if group:
                parts.append(group)
        verify_groups(b, tag, prior, parts, tag + "_verified.csv")
        return
    tag = "control" if a.controls else "nearby"
    prior = {
        (r.get("law", "repair"), r["sample"], r["model"]): r
        for r in table(
            a.out / ("control_fit.csv" if a.controls else "local_repair.csv")
        )
    }
    parts = [list(controls(a.out))] if a.controls else list(groups(a))
    verify_groups(
        b,
        tag,
        prior,
        parts,
        "control_verified.csv" if a.controls else "local_verified.csv",
    )


def verify_groups(b, tag, prior, parts, filename):
    a = b.args
    geom = geometry(b)
    project_peaks = peaks(a, separate=True)
    front = header(a)
    theta = {(law, s, k): t for group in parts for law, s, k, t, A in group}
    disk = velocities(a, hosts(a), theta, tag + "_disks")

    def verify(item):
        i, group = item
        prefix = f"{tag}_{i:02d}"
        scale = prefix + "_geometry"
        g = batch(b, geom, lambda _b, _g: group, scale, render)
        if len(g) != 27 * len(group):
            raise ValueError("new geometry")
        print(scale, len(g), flush=True)
        txt = front
        keys = set()
        for entry in group:
            _, s, k, t, A = entry
            u, v = A * extension(MODELS[k])(t)[0][:2]
            data = {(s, k): {"result": "within", "U": u, "V": v}}
            text, names = source([entry], data)
            keys.update(names)
            txt += text
        got, high = project(a, prefix + "_high", {"upper.plumb": txt}, "upper.plumb")
        if set(got) != keys or any(
            x["disposition"]["outcome"]["outcome"] != "conditional_result"
            for x in got.values()
        ):
            raise ValueError("high checks")
        d = ""
        if i or a.controls or a.future or a.adjust:
            rows = [
                dict(
                    prior[law, s, k],
                    law=law,
                    fit="given",
                    outcome=prior[law, s, k].get("mcp", "inside"),
                )
                for law, s, k, _, _ in group
            ]
            d = disk((i, rows))[0][-1]
        peak = project_peaks(group, prefix + "_peaks")
        if len(peak) != len(group):
            raise ValueError("missing peaks")
        print(prefix, len(keys), len(peak), flush=True)
        return [
            [law, s, k, prefix, g[0][-1], high, peak[0][-1], d]
            for law, s, k, _, _ in group
        ]

    if a.selected:
        parts = parts[:1]
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:
        records = [r for part in pool.map(verify, enumerate(parts)) for r in part]
    path = a.out / filename
    if a.replay:
        with path.open() as f:
            old = list(csv.reader(f))[1:]
        if records != [r for r in old if not a.selected or r[3] == f"{tag}_00"]:
            raise ValueError("nearby replay")
    elif a.selected:
        raise ValueError("selected only in replay")
    else:
        write(
            path, "law sample model project geometry high peaks repair_disks", records
        )


def flags(p):
    parse(p)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--controls", action="store_true")
    group.add_argument("--future", action="store_true")
    group.add_argument("--adjust", action="store_true")


if __name__ == "__main__":
    run(Bench(options(flags)))
