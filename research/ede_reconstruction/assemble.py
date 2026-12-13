"""Assemble six synthetic tracer analyses into the fixed-order response table."""

import argparse
import csv
import io
from pathlib import Path
import artifacts

HERE = Path(__file__).resolve().parent
LABELS = artifacts.LABELS
FIELDS = (
    "tracer",
    "estimator",
    "phase",
    "seeds",
    "nbar_h3_Mpc3",
    "count_min",
    "count_max",
    "u_iso_pct",
    "u_AP_pct",
    "u_M_pct",
    "u_H_pct",
    "se_iso_pct",
    "se_AP_pct",
    "se_M_pct",
    "se_H_pct",
    "half1_M_pct",
    "half2_M_pct",
    "half1_H_pct",
    "half2_H_pct",
    "fid_fit_iso",
    "fid_fit_AP",
    "ede_fit_iso",
    "ede_fit_AP",
    "fit_refusal",
    "jackknife_refusals",
)


def fmt(value):
    return (
        ""
        if value is None
        else f"{value:.6f}"
        if isinstance(value, float)
        else str(value)
    )


def assemble(directory):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(FIELDS)
    for i, label in enumerate(LABELS):
        for estimator, suffix in (("raw", ""), ("linear_cv", "_cv")):
            path = directory / f"tracer_{i}{suffix}_analysis.json"
            data = artifacts.validate_analysis(artifacts.read_json(path), i, 12)
            for phase in ("pre", "post", "reconstruction_only"):
                result = data["phases"].get(phase, {})
                shift = result.get("differential_pct", [None] * 4)
                se = result.get("jackknife_se_pct", [None] * 4)
                halves = result.get("halves_pct", [None, None])
                halves = [x if x is not None else [None] * 4 for x in halves]
                if len(halves) < 2:
                    halves = [[None] * 4, [None] * 4]
                fit = data["fit"]
                row = [
                    label,
                    estimator,
                    phase,
                    data["seeds"],
                    data["source_density"],
                    *data["count_range"],
                    *shift,
                    *se,
                    halves[0][2],
                    halves[1][2],
                    halves[0][3],
                    halves[1][3],
                    *(
                        fit.get(f"{name}_{phase}", {}).get("fitted", [None, None])[j]
                        if phase != "reconstruction_only"
                        else None
                        for name, j in (("fid", 0), ("fid", 1), ("ede", 0), ("ede", 1))
                    ),
                    "|".join(
                        f"{key}:{value}"
                        for key, value in data["refused"].items()
                        if phase == "reconstruction_only" or key.endswith("_" + phase)
                    ),
                    result.get("jackknife_refusals", 0),
                ]
                writer.writerow([fmt(x) for x in row])
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analysis-dir", type=Path, default=HERE / "data/runs")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = assemble(args.analysis_dir)
    if args.check:
        artifacts.require(
            result == (HERE / "results.csv").read_text(), "results.csv differs"
        )
        print("results.csv matches")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
