"""Best-case recovery with fixed velocities, independent pixels and a correct SSP grid."""

import csv

import numpy as np

from spectra import SPS, groups, save, window
from starlight import AGES, C, METALS, extract, read_templates, templates_at

N = 512


def trial(g, library, best, noise, synthetic):
    w, x, _, f, e, inst, temp = extract(g)
    grid = templates_at(library, inst, temp, float(best["sigma_kms"]))
    templates = grid(np.log(w) - float(best["v_kms"]) / C).reshape(len(x), -1)
    basis = x[:, None] ** np.arange(4)
    X = (templates / e[:, None]).T[:, :, None] * basis[None, :, :]
    if synthetic:
        # Inject two grid ages, common solar metallicity and the observed S/N and colour.
        age_idx = 58 if window(g.z) == "low" else 45
        j = 3 * age_idx + 1
    else:
        age_idx = np.argmin(abs(AGES - float(best["age_Gyr"])))
        j = age_idx * 3 + np.argmin(abs(METALS - float(best["metal_dex"])))
    model = X[j] @ np.linalg.lstsq(X[j], f / e, rcond=None)[0]
    y = model[:, None] + noise
    xt = X.transpose(0, 2, 1).copy()
    rhs = (xt.reshape(-1, len(x)) @ y).reshape(len(X), 4, -1)
    coeff = np.linalg.solve(xt @ X, rhs)
    scores = (coeff * rhs).sum(axis=1)
    check = np.linspace(-1, 1, 51)[:, None] ** np.arange(4)
    allowed = (check @ coeff).min(axis=1) > 0
    scores[~allowed] = -np.inf
    if not np.all(np.isfinite(scores.max(axis=0))):
        raise ValueError(g.key)
    k = scores.argmax(axis=0)
    if k[0] != j:
        raise ValueError("noiseless recovery failed", g.key)
    return AGES[k // 3]


def inject(args, sample):
    with (args.out / "ages.csv").open() as f:
        best = {
            (r["object"], r["library"]): r
            for r in csv.DictReader(f)
            if r["fit"] == "ssp"
        }
    rng = np.random.default_rng(1300267)
    noise = {}
    for g in sample:
        arr = rng.normal(size=(len(extract(g)[0]), N + 1))
        arr[:, 0] = 0
        noise[g.key] = arr
    rows = []
    for name in SPS:
        templates = read_templates(args, name)
        for inject_same in [True, False]:
            data = {
                g.key: trial(g, templates, best[g.key, name], noise[g.key], inject_same)
                for g in sample
            }
            for label, (a, b) in groups(sample):
                if not a or not b:
                    continue
                delta = np.mean([data[g.key] for g in a], axis=0) - np.mean(
                    [data[g.key] for g in b], axis=0
                )
                error = delta[1:] - delta[0]
                rows.append(
                    [
                        label,
                        name,
                        "common" if inject_same else "fitted",
                        N,
                        delta[0],
                        error.mean(),
                        error.std(ddof=1),
                        *np.quantile(error, [0.025, 0.5, 0.975]),
                        np.mean(abs(error) < 0.045),
                    ]
                )
    save(
        args.out / "injections.csv",
        "group library input draws injected_Gyr bias_Gyr sd_Gyr error025 error50 error975 fraction_within_45Myr",
        rows,
    )
