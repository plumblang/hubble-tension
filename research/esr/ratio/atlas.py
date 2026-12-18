"""One row per expression and calibration. Include scope, separate refits, and open links."""

from accommodate import FOCUS
from checks import table
from cross_survey import TRAINING
from decisions import lookup
from joint import MAIN
from releases import MODELS, options, write
from reserve import NONE

PANELS = ("official", "narrow", "expanded", "chain", "survey")


def run(args):
    out = args.out
    decisions = lookup(out, "decisions", "sample", "model")
    shared = lookup(out, "shared", "sample", "model", "training")
    margins = lookup(out, "marginal_fit", "model", "group")
    relative = lookup(out, "relative", "sample", "model", "training")
    revisit = lookup(out, "accommodation", "sample", "model")
    pair = lookup(out, "family_pair", "model")
    rows = []
    for s in MAIN:
        fits = {name: table(out / "fits" / f"{name}_{s}.csv") for name in TRAINING}
        for k in MODELS:
            v = decisions[s, k]
            r = relative[s, k, NONE]
            b = fits[NONE][k]
            base = fits[NONE]["lcdm"]
            d = shared[s, k, NONE]
            a = revisit.get((s, k))
            row = [
                s,
                k,
                b["R"],
                b["step"],
                float(b["chi2"]) - float(base["chi2"]),
                float(b["Q"]) - float(base["Q"]),
                v["radial"],
                v["separate_first"],
                v["shape_reductions"],
                v["excluded_in"],
                int(pair[k,]["table_any"] != "0" and pair[k,]["chain_any"] != "0"),
                "|".join(
                    w
                    for w in PANELS
                    if margins[k, w]["result"] in ("outside", "fixed", "affine")
                ),
                d["original_fail"],
                r["earlier"],
                r["representative"],
            ]
            for key in TRAINING:
                h = shared[s, k, key]
                t = fits[key]
                row.extend(
                    [h["status"], h["shared"], float(t[k]["Q"]) - float(t["lcdm"]["Q"])]
                )
            row.extend(
                [
                    a["result"] if a else "unsearched",
                    a["loss"] if a else "",
                    a["R"] if a else "",
                    v["table_wins_each_both_calibrations"],
                    v["chain_wins_each_both_calibrations"],
                ]
            )
            rows.append(row)
    fields = (
        "sample model no_bao_R no_bao_step no_bao_dchi2 no_bao_dQ pair_refit separate_first shape_reductions excluded_in pair_excluded_both_any_rho marginal_excluded_in low_scale_flags beats_earlier beats_representative "
        + " ".join(
            name + "_" + suffix for name in TRAINING for suffix in ("status", "A", "dQ")
        )
        + " constrained training_loss constrained_R table_wins_both chain_wins_both"
    )
    write(out / "atlas.csv", fields, rows)
    write(
        out / "atlas_focus.csv",
        fields,
        [
            row
            for row in rows
            if row[1] in FOCUS
            or row[1] in ("stretch", "constant", "coast", "powerlaw", "p2_1")
        ],
    )


if __name__ == "__main__":
    run(options())
