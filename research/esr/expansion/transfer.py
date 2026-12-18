"""Retrospective comparison of every omission fit. No summing reused outcomes."""

from itertools import chain

import numpy as np
from scipy.linalg import solve_triangular

from histories import menu
from monotone import forms, loaded, panel_for
from observations import options, write
from search import Study, FOLDS
from validation import fixed, omitted, results, target

PANELS = ("des", "des_step")


def projection(full, fold):
    # P = W.T W. Whiten the conditional innovations via L^-1 (P e)_B,
    # where L L.T = P_BB. This uses the off-diagonal training blocks too.
    idx, mask = target(full, fold)
    w = (full.sn.sn.W, full.cc.W, full.bao.block.W)[idx]
    b = w[:, mask]
    factor = np.linalg.cholesky(b.T @ b)
    transform = solve_triangular(factor, b.T @ w, lower=True)

    def metric(fit):
        v = transform @ fixed(full, fit)[idx]
        return v @ v

    return metric


def fitted(study, name):
    p = panel_for(study, name)
    out = study.args.out
    fits = list(chain(results(out, name, p), loaded(out, p, name)))
    by_name = {r.model.label: r for r in fits}
    if len(by_name) != len(fits) or set(by_name) != set(menu()) | set(forms()):
        raise ValueError((name, "incomplete or duplicated menu"))
    if not all(r.ok for r in fits):
        raise ValueError((name, "invalid fit"))
    return p, by_name


def comparisons(study, name):
    full, fits = fitted(study, name)
    base = fits["lcdm"]
    records = {
        label: [r.chi - base.chi, r.score - base.score, r.model.elapsed(r.theta)]
        for label, r in fits.items()
    }
    for fold in FOLDS:
        train, choices = fitted(study, name + "_omit_" + fold)
        cost = projection(full, fold)
        ref = cost(choices["lcdm"])
        for label, r in choices.items():
            score = cost(r)
            if not np.isfinite(score):
                raise ValueError((name, fold, label))
            if label in ("lcdm", "p2_1", "constant", "b5_12_123456789abc", "p1_34"):
                direct = omitted(full, r, fold, train)[0]
                if abs(direct - score) > 1e-6:
                    raise ValueError((name, fold, label, direct, score))
            records[label].append(score - ref)
        print(name, fold, len(choices), "reference", ref, flush=True)
    return records


def run(study):
    both = [comparisons(study, name) for name in PANELS]
    columns = ["model"]
    for name in PANELS:
        columns.extend(name + "_" + field for field in ("chi2", "Q", "dt_Gyr", *FOLDS))
    columns.extend(["worst", "where"])
    entries = []
    for m in both[0]:
        pair = [item[m] for item in both]
        excess = {
            name + "_" + k: v
            for name, row in zip(PANELS, pair, strict=True)
            for k, v in zip(FOLDS, row[3:], strict=True)
        }
        worst = max(excess, key=excess.get)
        entries.append([m, *pair[0], *pair[1], excess[worst], worst])
    write(study.args.out / "transfer.csv", " ".join(columns), entries)


if __name__ == "__main__":
    run(Study(options()))
