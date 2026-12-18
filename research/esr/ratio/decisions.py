"""Join the empirical dispositions by training set. Never add costs from overlapping tests."""

import csv

from checks import EXAMPLES
from joint import MAIN
from releases import MODELS, options, write

REDUCTIONS = ("table", "chain")


def read(out, label):
    with (out / (label + ".csv")).open() as f:
        yield from csv.DictReader(f)


def lookup(out, label, *keys):
    result = {}
    for row in read(out, label):
        if row.get("model") == "control":
            continue
        k = tuple(row[x] for x in keys)
        if k in result:
            raise ValueError(("duplicate", label, k))
        result[k] = row
    return result


def run(args):
    out = args.out
    common = lookup(out, "common", "model")
    radial = lookup(out, "radial_checks", "sample", "model", "training")
    fits = lookup(out, "radial_refit", "sample", "model", "rule")
    full = lookup(out, "chain_contrast", "sample", "model", "input")
    first = lookup(out, "recovery", "panel", "model")
    flags = {
        label: lookup(out, pre + "reserved_checks", "sample", "model", "test")
        for label, pre in zip(REDUCTIONS, ("", "chain_"), strict=True)
    }
    results = []
    for s in MAIN:
        for k in MODELS:
            key = (s, k)

            def verdict(training, key=key):
                return radial[(*key, training)]["result"]

            before = verdict("absent_rulers")
            after = verdict("radial_pair_only")
            refit = fits[s, k, "free"]
            if after == "conflict" and before != "conflict":
                raise ValueError("worsened fit")
            decision = (
                "within"
                if before == "compared"
                else "still_over"
                if after == "conflict"
                else "recovered"
            )
            row = [
                s,
                k,
                decision,
                refit["frozen"],
                refit["training_loss"],
                refit["residual"],
                refit["total"],
                first[key]["first"],
                common[k,]["result"],
                common[k,]["outside"],
            ]
            for label in REDUCTIONS:
                r = full[s, k, label]
                tests = flags[label]
                cols = [
                    tests[s, k, t]["result"]
                    for t in ("distance_pair", "full_forest", "des_cut", "seven")
                ]
                for t, c in zip(
                    ("distance_pair", "full_forest", "des_cut", "seven"),
                    ("pair", "forest", "mask", "joint"),
                    strict=True,
                ):
                    if abs(float(tests[s, k, t]["lower"]) - float(r[c])) > max(
                        1e-5, abs(float(r[c])) * 1e-8
                    ):
                        raise ValueError(("inconsistent receipts", s, k, t))
                row.extend(
                    [
                        r["R"],
                        r["dchi2"],
                        r["dQ"],
                        *cols,
                        r["restoration"],
                        r["wins_each"],
                    ]
                )
            results.append(row)
    keys = "sample model radial frozen training_loss residual total separate_first shape_reductions excluded_in"
    fields = (
        keys
        + " "
        + " ".join(
            tag + "_" + metric
            for tag in REDUCTIONS
            for metric in [
                "R",
                "dchi2",
                "dQ",
                "pair",
                "forest",
                "mask",
                "seven",
                "refit_total",
                "wins_each_both_calibrations",
            ]
        )
    )
    write(out / "decisions.csv", fields, results)
    write(
        out / "focus.csv",
        fields,
        [
            r
            for r in results
            if r[1]
            in (
                *EXAMPLES,
                "cpl",
                "stretch",
                "p2_1",
                "b2_08_8",
                "b4_12_123456789abc",
                "b0_12_123456789abc",
            )
        ],
    )


if __name__ == "__main__":
    run(options())
