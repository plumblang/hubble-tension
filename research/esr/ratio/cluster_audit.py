"""Compare reductions of the same DR1 data. Neither estimate is a new likelihood."""

import re
from math import ceil

import numpy as np
from scipy.stats import beta

from cluster_fit import SETS, bilinear, surfaces, table
from cluster_peaks import BASELINES, CATALOGS, TRIALS
from releases import options, paper, write


def releases(args):
    isotropic = paper(args, "2404.03000v1", [46])
    directional = paper(args, "2404.03000v1", [47])
    if "Table 15." not in isotropic or "Table 16." not in directional:
        raise ValueError("DR1 labels")
    pair = r"(\d\.\d{4}) ± (\d\.\d{4})\n"
    for tag in CATALOGS:
        pattern = re.escape(tag.upper().replace("_", "+")) + r"\n[\d.–]+\nPost\n"
        matches = re.findall(pattern + pair, isotropic)
        (scales,) = matches
        directions = re.findall(pattern + pair + pair + r"(-?\d\.\d{4})\n", directional)
        if len(directions) != int(tag not in ("qso", "bgs")):
            raise ValueError(("DR1 directional", tag))
        yield (
            tag,
            tuple(map(float, scales)),
            tuple(map(float, directions[0])) if directions else (),
        )


def difference(values, a, b):
    x, sx, y, sy, corr = values
    u, v = (a - x) / sx, (b - y) / sy
    return (u**2 - 2 * u * v * corr + v**2) / (1 - corr**2)


def run(args):
    sources = {k: (iso, ab) for k, iso, ab in releases(args)}
    anchors, peaks, uncertainty = [], [], []
    fits = table(args.out / "cluster_peaks.csv")
    for n in (4, 6):
        k = ceil((TRIALS + 1) * (1 - 0.05 / n))
        # Sampling spread of the unknown upper-tail content of the order
        # statistic when scores are continuous and exchangeable at the null.
        uncertainty.append(
            [n, TRIALS, k, 0.05 / n, *beta.ppf([0.025, 0.5, 0.975], TRIALS + 1 - k, k)]
        )
    for label in BASELINES:
        fields = {g.tag: g for g in surfaces(args.out, label)}
        for row in fits:
            if row["fit"] != label:
                continue
            k = row["tracer"]
            (iso, sd), ab = sources[k]
            a, b = [float(row[key]) for key in ["parallel", "transverse"]]
            dilation = np.cbrt(a * b**2)
            extra = (
                [*ab, difference(ab, a, b), bilinear(fields[k].grid, ab[0], ab[2])]
                if ab
                else [""] * 7
            )
            peaks.append(
                [k, label, iso, sd, dilation, (dilation - iso) / sd, a, b, *extra]
            )
        for stage, name in [
            ("previous", "cluster_anchors"),
            ("joint", "cluster_rechecked"),
        ]:
            for row in table(args.out / (name + ".csv")):
                k = row["tracer"]
                g = fields[k]
                n = len(SETS[row["panel"]])
                a, b = [float(row[key]) for key in ["parallel", "transverse"]]
                loss = bilinear(g.grid, a, b)
                (iso, sd), ab = sources[k]
                diagnostic = (
                    difference(ab, a, b)
                    if ab
                    else ((np.cbrt(a * b * b) - iso) / sd) ** 2
                )
                if label == "base" and abs(loss - float(row["loss"])) > 1e-5:
                    raise ValueError("rounding in comparison")
                anchors.append(
                    [
                        stage,
                        row["panel"],
                        row["sample"],
                        row["model"],
                        k,
                        label,
                        loss,
                        g.cuts[n],
                        int(loss <= g.cuts[n]),
                        2 if ab else 1,
                        diagnostic,
                    ]
                )
    write(
        args.out / "cluster_methods.csv",
        "tracer fit iso sigma_iso profile_iso iso_shift parallel transverse ref_parallel sig_parallel ref_transverse sig_transverse corr ref_metric profile_loss",
        peaks,
    )
    write(
        args.out / "cluster_variants.csv",
        "stage panel sample model tracer fit loss cut inside n_reference reference_metric",
        anchors,
    )
    write(
        args.out / "cluster_precision.csv",
        "n mocks rank intended p025 p50 p975",
        uncertainty,
    )


if __name__ == "__main__":
    run(options())
