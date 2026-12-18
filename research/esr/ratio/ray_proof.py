"""Replay every feasible radial vector and the shared witnesses in Plumb."""

import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import batched

import numpy as np

from checks import export, extra, run_job, source
from common import database, decode
from family import PANELS, blocks
from joint import Bench
from releases import MODELS, Point, options


def inputs(b, d):
    out = {}
    for tag, g in blocks(b):
        (k,) = {float(d[m, tag]["limit"]) for m in MODELS}
        regime = "regime.lya_model"
        if tag == "chain":
            regime += ", regime.recovered"
        elif tag != "official":
            regime += ", regime.unified"
        out["vector_" + tag] = (
            g,
            "desi_dr1_dr2_tracers, benchmark.sdss_desi_lya_forest_volume",
            regime,
            k,
        )
    return out


def point(label, row):
    m = MODELS[label]
    a, *theta = decode(row)
    t = np.array(theta)
    lo, hi, _ = m.box()
    if t.shape != lo.shape or not np.all((lo <= t) & (t <= hi)) or not 0.0 < a < np.inf:
        raise ValueError((label, t, lo, hi, a))
    return Point(m, t, a, 0.0, 0.0)


def jobs(args, d):
    with (args.out / "common_fits.csv").open() as f:
        joint = {v["model"]: v for v in csv.DictReader(f) if v["result"] == "common"}
    for label in (*PANELS, "shared"):
        if label == "shared":
            group = joint
            panels = PANELS
        else:
            group = {
                k: d[k, label] for k in MODELS if d[k, label]["result"] == "witness"
            }
            panels = [label]
        checks = {label: [("vector_" + n, False) for n in panels]}
        histories = {label: {k: point(k, row) for k, row in group.items()}}
        for i, ks in enumerate(batched(group, 96)):
            yield (label, "rays_" + label + f"_{i:02d}", ks, histories), checks, group


def flags(p):
    extra(p)
    p.add_argument("--replay", action="store_true")


def run(args):
    d = database(args.out)
    data = inputs(Bench(args), d)
    files = source(data)
    files["observables.plumb"] = files["observables.plumb"].replace(
        "role ap.",
        """assumption regime.recovered: regime
    "Use the unified tracer binning and template with the alternative Gaussian reconstructed from the figure 7 supplement of 2608.27830v2, Zenodo 22135162."
role ap.""",
    )
    records = []

    def batch(job):
        item, rules, group = job
        results = run_job(args, files, data, item, rules)
        for label, model, _, test, status, lo, hi, *_ in results:
            field = (
                test.removeprefix("vector_") if label == "shared" else "witness_chi2"
            )
            cost = float(group[model][field])
            if status != "compared" or max(abs(lo - cost), abs(hi - cost)) > 1.0e-5:
                raise ValueError(
                    ("unverified witness", label, model, test, cost, lo, hi)
                )
        return results

    with ThreadPoolExecutor(max_workers=args.jobs) as workers:
        for rows in workers.map(batch, jobs(args, d)):
            records.extend(rows)
            print(len(records), rows[0][-2], flush=True)
    export(args, args.out / "rays.csv", records)


if __name__ == "__main__":
    run(options(flags))
