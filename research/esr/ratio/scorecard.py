"""One trace per equation and calibration, with distinct frozen and refit columns."""

from collections import Counter

from decisions import lookup
from joint import MAIN
from releases import MODELS, options, write

# isort: split
from reproduce import RANKS

HEADERS = (
    "sample model printed_CC printed_SN parameters frozen_R frozen_dchi frozen_dQ frozen_pair_repair frozen_first "
    "expanded_R expanded_dchi expanded_dQ ledger_57_frozen frozen_source ledger_57_refit bound_57 R57 "
    "fixed_at_281 ledger_61_refit bound_61 R61 H0_61 step_61 dchi_61 dQ_61 dt_07_15 closest max_log_distance "
    "near_one_ppm near_005 dust025 dust030 flow_disks fixed_gas flex_gas max_pressure max_sze stage "
    "paired_calibrations gas_after_refit"
)


def run(a):
    def index(label, *keys):
        return lookup(a.out, label, *keys)

    ledger = index("ledger", "model")
    rows = []
    fit = index("atlas", "sample", "model")
    ext = index("decisions", "sample", "model")
    cluster = index("gas_screen", "sample", "model")
    physics = index("menu_physics", "fit", "sample", "model")
    local = index("local_summary", "law", "sample", "model")
    adjusted = index("gas_motion", "stage", "model", "mode", "anchor")
    printed = {p: {k: j for j, k in q.items()} for p, q in RANKS.items()}
    for k, m in MODELS.items():
        h = ledger[k,]
        both = all(cluster.get((s, k), {}).get("together") == "1" for s in MAIN)
        for s in MAIN:
            raw = fit[s, k]
            exp = ext[s, k]

            def get(col, h=h, s=s):
                return h[s + "_" + col]

            values = [
                s,
                k,
                printed["CC"].get(k, ""),
                printed["SN"].get(k, ""),
                len(m.box()[2]),
                raw["no_bao_R"],
                raw["no_bao_dchi2"],
                raw["no_bao_dQ"],
                raw["pair_refit"],
                raw["separate_first"],
                exp["table_R"],
                exp["table_dchi2"],
                exp["table_dQ"],
                get("frozen"),
                get("frozen_source"),
                h["refit"],
                h["source"],
                get("R"),
                get("high_fixed"),
                h["continuation"],
                h["continuation_source"],
                get("high_R"),
            ]
            if h["continuation"] == "witness":
                g = cluster[s, k]
                p = physics["continued", s, k]
                t = local["continued", s, k]
                if not (
                    abs(float(get("high_R")) - float(g["R"])) < 1e-8
                    and abs(float(g["candle_clock"]) - float(t["delta_chi"])) < 2.0e-6
                ):
                    raise ValueError((s, k, "point mismatch"))
                values.extend(
                    [
                        g["h"],
                        get("high_shift"),
                        float(t["delta_chi"])
                        - float(local["continued", s, "lcdm"]["delta_chi"]),
                        float(t["delta_Q"])
                        - float(local["continued", s, "lcdm"]["delta_Q"]),
                        p["dt07_15_Gyr"],
                        p["nearest"],
                        p["log_gap"],
                        p["duplicates"],
                        p["nearly"],
                        p["dust025"],
                        p["dust030"],
                        "needs_repair" if t["disks"] == "repaired" else t["disks"],
                        g["fixed"],
                        g["flex"],
                        g["pressure_max"],
                        g["distance_max"],
                    ]
                )
                if g["competitive"] != "1":
                    status = "training_cost"
                elif g["together"] != "1":
                    status = "cluster_cost"
                else:
                    status = "within"
            else:
                if (s, k) in cluster:
                    raise ValueError("unidentified cluster point")
                values.extend([""] * 16)
                status = "no_61_point" if h["refit"] == "witness" else "no_57_point"
            after = (
                adjusted.get(("refit", k, "flex", "release"), {}).get("delta", "")
                if s == "des_step"
                else ""
            )
            values.extend([status, int(both), after])
            if len(values) != len(HEADERS.split()):
                raise ValueError((len(values), len(HEADERS.split())))
            rows.append(values)
    write(a.out / "scorecard.csv", HEADERS, rows)
    print(len(rows), dict(Counter(row[-3] for row in rows)))


if __name__ == "__main__":
    run(options())
