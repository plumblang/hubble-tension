"""Retrospective stress test. Require one witness to work for all DR1 reductions."""

from dataclasses import replace

from cluster_fit import SETS, bilinear, surfaces, table
from cluster_peaks import BASELINES, CATALOGS
from cluster_proof import cell, functions, literal, reference, refits, verify_shared
from cluster_refit import run
from joint import Bench
from releases import MODELS, options, write

# isort: split
from resolution import extra, proof

NAMES = {"strict": tuple(k + "_" + name for name in BASELINES for k in CATALOGS)}
COUNT = len(NAMES["strict"])


def profiles(out):
    for name in BASELINES:
        for g in surfaces(out, name):
            # A repeated profile retains the tighter of its original two budgets.
            cut = min(g.cuts[len(v)] for v in SETS.values() if g.tag in v)
            yield replace(g, tag=g.tag + "_" + name, cuts={COUNT: cut})


def source(out):
    data = list(profiles(out))
    text = reference(out, data)
    text += """-- One shared ruler and shape per history. All four versions of
-- all seven count products must satisfy the original tighter budgets.
-- Cases share tracers and mocks. There is no joint confidence level.
"""
    rows = table(out / "strict_rechecked.csv")
    known = {(r["sample"], r["model"], r["tracer"]): r for r in rows}
    used = 0
    for kind, sample, k, t, a in refits(out, "strict"):
        tag = kind + "_" + sample + "_" + k
        text += functions(tag, MODELS[k], t)
        text += f"def {tag}_amplitude = {literal(a)}\n"
        for g in data:
            row = known[sample, k, g.tag]
            if row["outcome"] != "within" or abs(float(row["A"]) - a) > 1e-7:
                raise ValueError("point verification")
            text += cell(tag, g, [row], sets=NAMES)
            used += 1
    if used != len(rows):
        raise ValueError("comparison count")
    return text


def summarize(args):
    data = {g.tag: g for g in profiles(args.out)}
    rows = []
    for r in table(args.out / "strict_rechecked.csv"):
        g = data[r["tracer"]]
        a, b = [float(r[k]) for k in ("parallel", "transverse")]
        if abs(bilinear(g.grid, a, b) - float(r["loss"])) > 1e-5:
            raise ValueError("interpolation")
    fits = list(refits(args.out, "strict"))
    for _, s, k, t, A in fits:
        for q in table(args.out / "strict_refit.csv"):
            if (s, k) != (q["sample"], q["model"]):
                continue
            base = [
                v
                for v in table(args.out / "strict_refit.csv")
                if v["sample"] == s and v["model"] == "lcdm"
            ]
            improvement = (
                float(q["Q"]) - float(base[0]["Q"])
                if base and base[0]["result"] == "witness"
                else ""
            )
            rows.append(
                [s, k, A, q["R"], q["loss"], q["increment"], improvement, q["tight"]]
            )
    write(
        args.out / "strict_summary.csv",
        "sample model amplitude R loss increment delta_Q tight",
        rows,
    )


def parse(p):
    p.add_argument("--action", choices=("fit", "peaks", "shared"), default="fit")
    p.add_argument("--jobs", type=int, default=2)
    extra(p)


if __name__ == "__main__":
    args = options(parse)
    if args.action == "fit":
        run(
            Bench(args),
            sets=NAMES,
            profiles=profiles,
            prefix="strict",
            seeds=list(refits(args.out)),
        )
        summarize(args)
    elif args.action == "peaks":
        proof(args, "strict.plumb", source(args.out), "strict_checks.csv")
    else:
        verify_shared(
            Bench(args),
            lambda b, _: refits(b.args.out, "strict"),
            "strict_shared",
            parts=4,
        )
