"""Post-selection challenges to the candidates which gained in all three omitted groups."""

import csv
from types import SimpleNamespace

import numpy as np
from scipy.optimize import least_squares

from design import REF, Rival, tests
from direct import Pair
from geometry import score
from joint import (
    FIELDS,
    MAIN,
    PAIR_Z,
    Bench,
    check,
    line,
    make_panel,
    ratio,
    starts,
    trials,
)
from joint_shape import nuisance
from releases import DH, DM, MODELS, TARGET, options, pick, write

FACE = "p1_48"
LEAD = ("p1_248", "p1_348", "p1_123456789")
KEYS = (REF, FACE, *LEAD, "p1_148", "b4_05_12345")
TOL = 1e-5


def find(out):
    columns = (
        "pair_fixed",
        "new_full",
        "mask_only",
        "no_bao_radial",
        "no_bao_expanded",
        "new_split",
        "new_smooth",
    )
    data = {}
    with (out / "development.csv").open() as f:
        for row in csv.DictReader(f):
            key = (row["panel"], row["model"])
            if key in data:
                raise ValueError(key)
            data[key] = np.array([float(row[n]) for n in columns])
    rows = []
    for k in MODELS:
        d = np.array([data[s, k] - data[s, REF] for s in MAIN])
        wins = d < -TOL
        all_three = wins[:, :3].all(axis=1)
        rows.append(
            [
                k,
                *map(int, all_three),
                int(all_three.all()),
                int(wins[:, :4].all()),
                int(wins[:, :5].all()),
                int(wins[:, [0, 2, 5]].all()),
                int(wins[:, [0, 2, 6]].all()),
                *d.ravel(),
            ]
        )
    if set(LEAD) != {r[0] for r in rows if r[3]}:
        raise ValueError("revisit shortlist")
    write(
        out / "dominance.csv",
        "model common offset both plus_ratio plus_full swap_split swap_ap "
        + " ".join(s + "_" + k for s in MAIN for k in columns),
        rows,
    )


class NoCandles:
    z = yw = np.empty(0)
    step = False

    def transform(self, t, I, J):
        return self.yw, np.empty((0, len(t))), np.array([0.0])

    def direct(self, m, t):
        return 0.0, None


def challenged(b):
    cc = b.study.cc
    g = b.blocks["expanded"]
    none = SimpleNamespace(z=np.empty(0), y=np.empty(0), W=np.empty((0, 0)))
    yield "omit_sn", make_panel(NoCandles(), cc, g)
    for sn in (*MAIN, "des_only", "pp", "hoyt", "union18"):
        for case in (
            "expanded",
            "absent_rulers",
            "absent_pair",
            "absent_forest",
            "narrow",
        ):
            yield f"{sn}.{case}", b.panel(sn, case)
        if sn in MAIN:
            yield f"{sn}.omit_cc", make_panel(b.photo(sn), none, g)


def without_clocks(p, m):
    # H0 drops out when the two distance normalizations are free. Drop its
    # zero Jacobian column and keep 70 only as the normalization convention.
    lo, hi, t = m.box()
    fit = p.predictor(m)

    def shape(x):
        r, j = fit(np.r_[70.0, x])
        if np.max(abs(j[:, 0])) > 1e-10:
            raise ValueError("absolute information in shape fit")
        return r, j[:, 1:]

    found = []
    for initial in [t, *starts(m)]:
        sol = least_squares(
            lambda x: shape(x)[0],
            initial[1:],
            jac=lambda x: shape(x)[1],
            bounds=(lo[1:], hi[1:]),
            x_scale="jac",
            ftol=1e-12,
            xtol=1e-11,
            gtol=1e-10,
            max_nfev=2500,
        )
        if not sol.success:
            raise ValueError(sol.message)
        found.append(
            p.result(m, np.r_[70.0, sol.x], gradient=sol.optimality, nfev=sol.nfev)
        )
    return min(found, key=lambda r: r.chi), found


def challenge(b):
    cc = b.study.cc
    g = b.blocks["expanded"]
    plain = b.blocks["narrow"]
    pair = pick(plain, *[(z, role) for z in PAIR_Z for role in (DM, DH)])
    a = [3, 1]
    radial = Pair("EQ2", PAIR_Z, pair.y[a], pair.cov[np.ix_(a, a)], "assumed")
    detail, transfers = [], []
    focus = {}
    for label, p in challenged(b):
        for k in KEYS:
            r, found = (without_clocks if not len(p.cc.z) else trials)(p, MODELS[k])
            if label in ("des.expanded", "des_step.expanded"):
                focus[(label.split(".")[0], k)] = r
            m, t = r.model, r.theta
            detail.append([label, found[0].chi - r.chi, *line(p, r)])

            def geo(block, m=m, t=t, r=r):
                return score(
                    block, *m.evaluate(block.z, t), r.amp[0] if len(r.amp) else None
                )[1]

            v = m.evaluate(cc.z, t)[0]
            clocks, h, _ = nuisance(cc, 1 / v)
            transfers.append(
                [
                    label,
                    k,
                    ratio(m, t, PAIR_Z),
                    radial.cost(ratio(m, t, PAIR_Z)),
                    geo(pair),
                    geo(b.forests["full"]),
                    geo(b.angular["des_mask"]),
                    geo(g),
                    clocks,
                    h,
                    *[b.photo(s).direct(m, t)[0] for s in MAIN],
                ]
            )
        print("challenged", label, flush=True)
    write(b.args.out / "contest_fits.csv", "training first_gap " + FIELDS, detail)
    write(
        b.args.out / "contest_tests.csv",
        "training model R_pair ratio_chi2 pair forest mask geometry cc cc_amplitude sn_common sn_step",
        transfers,
    )
    return focus


def future(b, fits):
    rows = []
    for s in MAIN:
        p = b.panel(s, "expanded")
        for obs in tests():
            if obs.kind != "H_ratio":
                continue
            for truth, rival in ((REF, FACE), (FACE, REF)):
                v = fits[s, truth]
                w = fits[s, rival]
                x = obs.operator(v.model)(v.theta)[0]
                measure = obs.operator(w.model)
                y = measure(w.theta)[0]
                main = (obs.z, obs.end) == TARGET
                c = Rival(p, w).threshold(measure, x, repeat=main)
                check(p, c.other)
                rows.append(
                    [
                        s,
                        truth,
                        rival,
                        obs.z,
                        obs.end,
                        x,
                        y,
                        abs(y - x) / 3,
                        c.sigma,
                        c.sigma / abs(x),
                        c.prediction,
                        c.other.chi - w.chi,
                        c.other.offset,
                        *c.other.theta,
                        *([""] * (3 - len(c.other.theta))),
                    ]
                )
    write(
        b.args.out / "face_design.csv",
        "sample truth tested z end actual rival frozen_sigma refit_sigma fractional revised training_excess step h a b",
        rows,
    )


def run(b):
    find(b.args.out)
    fits = challenge(b)
    future(b, fits)


if __name__ == "__main__":
    run(Bench(options()))
