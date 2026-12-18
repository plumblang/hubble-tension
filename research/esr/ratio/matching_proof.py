"""Check every successful exact-rate experiment with one history and one ruler."""

import numpy as np

from cluster_fit import baseline, bilinear, table
from cluster_proof import cell, functions, literal, reference, verify_shared
from cluster_strict import COUNT, NAMES, profiles
from joint import Bench
from ratio_proof import claim
from releases import MODELS, options, write

# isort: split
from resolution import extra, proof


def read(out):
    for row in table(out / "common_rate.csv"):
        if row["result"] != "witness":
            continue
        theta = np.array(
            [float(row[k]) for k in ["h", *[f"p{i}" for i in range(1, 13)]] if row[k]]
        )
        point = (
            row["case"],
            row["sample"],
            row["model"],
            theta,
            float(row["amplitude"]),
        )
        yield point, tuple(float(row[k]) for k in ("z_low", "z_high", "target"))


def source(args):
    data = list(profiles(args.out))
    z = np.array([p.z for p in data])
    pivot = float(table(args.out / "cluster_convention.csv")[2]["amplitude"])
    fid = np.array(baseline(z)) * pivot
    text = reference(args.out, data)
    text += """-- The three ratios are hypothetical exact constraints. A tolerance
-- of 1e-8 checks numerical equality at the stated point only.
-- Each history uses its own common amplitude across all 28 diagnostics.
"""
    rows = []
    for (case, sample, k, t, a), (lo, hi, R) in read(args.out):
        m = MODELS[k]
        tag = case + "_" + sample + "_" + k
        text += functions(tag, m, t)
        text += f"def {tag}_amplitude = {literal(a)}\n"
        text += claim(
            tag + "_ratio",
            f"({tag}_r({literal(hi)})/{tag}_r({literal(lo)})- {literal(R)})^2 < 1/10000000000000000",
        )
        coords = np.array(m.evaluate(z, t)) * a / fid
        for g, u, v in zip(data, *coords, strict=True):
            loss = bilinear(g.grid, u, v)
            cut = g.cuts[COUNT]
            if not 0 <= loss < cut:
                raise ValueError("violated conditional budget")
            data_row = {
                "parallel": u,
                "transverse": v,
                "loss": loss,
                "cut": cut,
                "panel": "strict",
                "outcome": "within",
            }
            text += cell(tag, g, [data_row], sets=NAMES)
            rows.append([case, sample, k, g.tag, u, v, cut, loss])
    if not args.replay:
        write(
            args.out / "matching_peaks.csv",
            "case sample model tracer parallel transverse cut loss",
            rows,
        )
    return text


def parse(p):
    extra(p)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--shared", action="store_true")


if __name__ == "__main__":
    args = options(parse)
    if args.shared:
        verify_shared(
            Bench(args),
            lambda b, _: (x for x, _ in read(b.args.out)),
            "matching_shared",
            parts=4,
        )
    else:
        proof(args, "matching.plumb", source(args), "matching_checks.csv")
