"""Direct likelihood, optimizer and observational-equivalence diagnostics."""

import csv
from collections import Counter

import numpy as np
from scipy.spatial.distance import cdist
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform

from observations import options, write
from search import Study, PANELS
from validation import results, PROBES


def multistart(panel, fits, key, rng):
    row = fits[key]
    m = row.model
    low, high, initial = m.box()
    count = 8 if key in PROBES or not m.n else 1
    attempts = []
    for i in range(count):
        if i == 0 and m.n:
            start = np.r_[58.0, np.ones(len(initial) - 1)]
        elif m.n:
            start = np.clip(
                initial * np.exp(rng.normal(size=len(low))), low * 1.001, high * 0.999
            )
            start[0] = rng.uniform(45, 100)
        else:
            start = rng.uniform(low, high)
        trial = panel.fit(m, start, limit=500)
        attempts.append(trial)
    accepted = [r for r in attempts if r.ok]
    if not accepted:
        raise ValueError(("multistart did not converge", key))
    best = min(accepted, key=lambda x: x.chi)
    return [
        key,
        len(accepted),
        count,
        row.chi,
        best.chi - row.chi,
        max(r.chi for r in accepted) - row.chi,
        abs(best.model.elapsed(best.theta) - m.elapsed(row.theta)),
        best.theta[0],
    ]


def main():
    args = options()
    study = Study(args)
    rows, noisy, near, plateau = [], [], [], []
    rng = np.random.default_rng(381830)
    out = args.out
    with (out / "menu_audits.csv").open() as src:
        audit = {r["model"]: r for r in csv.DictReader(src)}
    for name in ["des", "des_step", "pp"]:
        panel = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(out, name, panel)}
        diff = []
        pred = []
        for key, r in fits.items():
            exact, beta = panel.sn.direct(r.model, r.theta)
            discrepancy = exact - r.sn
            step = beta[1] if len(beta) > 1 else 0.0
            if (
                abs(discrepancy) > 1e-5
                or max(abs(beta[0] - r.intercept), abs(step - r.offset)) > 1e-7
            ):
                raise ValueError(("direct parity", name, key, discrepancy))
            diff.append(discrepancy)
            if name == "des" or key in PROBES:
                noisy.append([name, *multistart(panel, fits, key, rng)])
            if name == "des":
                s = float(audit[key]["shape_chi2"]) - float(audit["lcdm"]["shape_chi2"])
                proj = s - (exact - fits["lcdm"].sn)
                row = audit[key]
                rows.append(
                    [
                        key,
                        r.chi,
                        r.score,
                        discrepancy,
                        proj,
                        int(r.physical[0]),
                        r.model.elapsed(r.theta),
                        row["status"],
                        row["first_conflict"],
                    ]
                )
                # Distances between fitted means in the observed coordinates,
                # including the chosen nuisance amplitudes. QR is orthogonal.
                vals = panel.predictor(r.model)(r.theta, True)[0]
                pred.append(np.concatenate(vals))
        print(name, "max difference", max(abs(np.array(diff))), flush=True)
        if name != "des":
            continue
        labels = list(fits)
        distances = cdist(pred, pred)
        distances = (distances + distances.T) / 2
        link = linkage(squareform(distances), method="complete")
        for radius in [0.001, 0.1, 1.0]:
            cluster = fcluster(link, t=radius, criterion="distance")
            copies = Counter(cluster)
            ok = Counter(
                c
                for c, k in zip(cluster, labels, strict=True)
                if audit[k]["status"] == "consistent"
            )
            plateau.append(
                [radius, len(copies), max(copies.values()), len(ok), max(ok.values())]
            )
        np.fill_diagonal(distances, np.inf)
        for i, (key, j) in enumerate(
            zip(labels, distances.argmin(axis=1), strict=True)
        ):
            near.append([key, labels[j], distances[i, j], cluster[i]])
    write(
        out / "screen.csv",
        "model chi2 Q direct_error compression_delta increasing dt_Gyr status first_conflict",
        rows,
    )
    write(out / "neighbors.csv", "model nearest mahalanobis group_at_one", near)
    write(
        out / "clusters.csv",
        "diameter clusters largest passed_clusters largest_passed",
        plateau,
    )
    write(
        out / "multistart.csv",
        "panel model converged attempts reference best_delta worst_delta dt_change alt_H0",
        noisy,
    )
    print("best restart", min(noisy, key=lambda v: v[5]))


if __name__ == "__main__":
    main()
