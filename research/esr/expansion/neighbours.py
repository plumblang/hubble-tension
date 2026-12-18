"""Post-selection predictions for points near the reference on every omission."""

import csv

import numpy as np

from forecasts import TESTS, profile
from monotone import Form, panel_for, loaded
from observations import options, write
from search import Study
from transfer import PANELS
from validation import results


def near(out):
    with (out / "transfer.csv").open() as f:
        return [r["model"] for r in csv.DictReader(f) if 1e-5 < float(r["worst"]) <= 1]


def controls(panel, out, name, labels):
    ref = next(r for r in results(out, name, panel) if r.model.label == "lcdm")
    pool = {r.model.label: r for r in loaded(out, panel, name)}
    return [ref, *[pool[k] for k in labels]]


def active(r):
    terms = [
        str(j + 1)
        for j, b in zip(r.model.support, r.theta[1:], strict=True)
        if b > 1e-8
    ]
    return "p" + str(r.model.root) + "_" + "".join(terms)


def embedded(panel, fit, ref):
    m = fit.model
    if not (m.root == 2 and 0 in m.support):
        return ""
    t = np.zeros(len(fit.theta))
    t[0] = ref.theta[0]
    t[1 + m.support.index(0)] = ref.theta[1]
    witness = panel.result(m, t)
    if abs(witness.chi - ref.chi) > 1e-7:
        raise ValueError("embedded control mismatch")
    return witness.chi - fit.chi


def run(study):
    out = study.args.out
    labels = near(out)
    records, points, support = [], [], []
    for name in PANELS:
        panel = panel_for(study, name)
        fits = controls(panel, out, name, labels)
        ref = fits[0]
        for r in fits:
            m = r.model
            if isinstance(m, Form):
                support.append(
                    [
                        name,
                        m.label,
                        active(r),
                        r.chi - ref.chi,
                        r.score - ref.score,
                        r.offset,
                        embedded(panel, r, ref),
                    ]
                )
            for obs in TESTS:
                group = [name, m.label, obs.kind, obs.z, obs.end]
                for budget in (1, 9):
                    centre, edges = profile(panel, r, obs, budget)
                    records.append([*group, budget, centre, edges[0][0], edges[1][0]])
                    for side, (v, p) in zip(("lo", "hi"), edges, strict=True):
                        points.append(
                            [
                                *group,
                                budget,
                                side,
                                v,
                                p.chi - r.chi,
                                p.offset,
                                *p.theta,
                                *([""] * (4 - len(p.theta))),
                            ]
                        )
            print(name, m.label, flush=True)
    head = "panel model observable z end budget "
    write(
        out / "near_fits.csv",
        "panel model active delta_chi2 delta_Q offset cost_to_exact_lcdm",
        support,
    )
    write(out / "near_profiles.csv", head + "central lo hi", records)
    write(out / "near_points.csv", head + "edge value cost step h p1 p2 p3", points)


if __name__ == "__main__":
    run(Study(options()))
