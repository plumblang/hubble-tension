"""Post-search diagnostics. No second vote, new prior or diagonal error inflation."""

import csv
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky, solve_triangular

from fitting import MAG, Panel, Photometry
from histories import menu
from observations import options, write, fetch, DOVEKIE_BASE
from search import Study, PANELS
from validation import PROBES

OLD = "https://raw.githubusercontent.com/des-science/DES-SN5YR/e3493cb3b9505fc1f3f392d887364b50dae21439/4_DISTANCES_COVMAT/"
PINS = (
    (
        OLD,
        "DES-SN5YR_HD.csv",
        "95ab1e9f5460a056de37d2b4e28df73ce0c7fd471baba9fb37f1667f41b7901c",
    ),
    (
        OLD,
        "DES-SN5YR_HD+MetaData.csv",
        "80e081d13145a7ee66730b59826ed83e6414087fd1e26a5a206a196f650f02c5",
    ),
    (
        DOVEKIE_BASE,
        "DES-Dovekie_Metadata.csv",
        "45ad71f8470eaecfe2b386699ef66b26b0717c50f445d5f32941988d32c75388",
    ),
    (
        DOVEKIE_BASE,
        "SingleSYS_CovMatrix/CAL_SALT3.npz",
        "dd26f9003b9402b57543cae7c291452ef259a437a8a6f13dc1a4e64ea4cc803d",
    ),
    (
        DOVEKIE_BASE,
        "SingleSYS_CovMatrix/CALSPEC.npz",
        "1b02810041724665462f5482a7d3560a471669424696fb5f27736ef02db84999",
    ),
)


def loaded(cache, name, n):
    with np.load(cache / name, allow_pickle=False) as f:
        if int(f["nsn"][0]) != n:
            raise ValueError("row count")
        w = np.zeros((n, n))
        idx = np.triu_indices(n)
        w[idx] = w[idx[::-1]] = f["cov"]
    return cholesky(w)


def groups(study):
    base = study.panel(PANELS["des"])
    s = study.sn["des"]
    f = s.survey == 150
    other = s.step & ~f
    rows = []
    fits = []
    for label, use, split in [
        ("split", s, [f, other]),
        ("every", s, [s.survey == i for i in (150, 5, 63, 64, 65, 66)]),
        ("foundation_only_free", s, [f]),
        ("other_only_free", s, [other]),
        ("drop_foundation", s.subset(~f), []),
        ("drop_other", s.subset(~other), []),
    ]:
        for free in [False, True]:
            extra = split if free else []
            panel = Panel(
                Photometry(use, free and not split, additional=extra), base.cc, base.bao
            )
            ref = panel.fit(menu()["lcdm"])
            for key in PROBES:
                r = panel.fit(menu()[key])
                chi, pars = panel.sn.direct(r.model, r.theta)
                if not r.ok or abs(chi - r.sn) > 1e-5:
                    raise ValueError("refit")
                rows.append(
                    [
                        label,
                        sum(use.step),
                        sum(~use.step),
                        int(free),
                        key,
                        r.chi,
                        r.chi - ref.chi,
                        r.theta[0],
                        r.model.elapsed(r.theta),
                        "|".join(f"{v:.10g}" for v in pars[1:]),
                    ]
                )
                if free and label in ("split", "every"):
                    sample = (
                        [150, 5, 63, 64, 65, 66]
                        if label == "every"
                        else [150, "others"]
                    )
                    err = np.linalg.norm(panel.sn.proj[1:], axis=1)
                    for i, mask in enumerate(split):
                        fits.append(
                            [label, key, sample[i], mask.sum(), pars[i + 1], err[i]]
                        )
    write(
        study.args.out / "surveys.csv",
        "policy n_legacy n_des free model chi2 above_lcdm H0 dt_Gyr offsets",
        rows,
    )
    write(
        study.args.out / "by_survey.csv",
        "policy model survey n shift sigma_fixed_shape",
        fits,
    )


def covariances(study):
    s = study.sn["des"]
    split = Photometry(s, additional=[s.survey == 150, s.step & (s.survey != 150)])
    single = study.panel(PANELS["des_step"]).sn
    rows = (
        np.vstack([single.proj[1], *split.proj[1:], split.proj[1] - split.proj[2]])
        @ s.W
    )
    if abs(rows.sum(axis=1)).max() > 1e-8:
        raise ValueError("intercept")
    records = []
    stat = None
    for key in ("STATONLY", "CALSPEC", "CAL_SALT3", "STAT+SYS"):
        W = loaded(study.args.cache, key + ".npz", len(s.y))
        sigma = np.linalg.norm(solve_triangular(W.T, rows.T, lower=True), axis=0)
        if stat is None:
            stat = sigma
        for label, x, n in zip(
            ("legacy", "foundation", "other", "foundation_minus_other"),
            sigma,
            stat,
            strict=True,
        ):
            v = x * x - n * n
            records.append([label, key, x, v, np.sqrt(v) if v >= 0 else ""])
    write(
        study.args.out / "budgets.csv",
        "projection precision sigma var_above_stat sqrt_var_above_stat",
        records,
    )


def metadata(path):
    with path.open() as f:
        if "Dovekie" in path.name:
            keys = next(f).split()
            raw = [
                dict(zip(keys, r.split(), strict=True))
                for r in f
                if r.startswith("SN:")
            ]
        else:
            raw = list(csv.DictReader(f))
    tab = {(r["CID"], int(r["IDSURVEY"])): r for r in raw}
    if len(tab) != len(raw):
        raise ValueError("non-unique release id")
    return tab


def matched(study):
    cache = study.args.cache
    old = metadata(cache / PINS[0][1])
    prev = metadata(cache / PINS[1][1])
    new = metadata(cache / PINS[2][1])
    d = study.sn["des"]
    pp = study.sn["pp"]
    fix = study.sn["hoyt"]
    if (
        len(old) != 1829
        or len(new) != 1820
        or set(old) != set(prev)
        or any(float(prev[k]["MU"]) != float(v["MU"]) for k, v in old.items())
    ):
        raise ValueError("metadata axes")
    fit = study.panel(PANELS["des"]).fit(menu()["lcdm"])

    def kinematic(z, hel):
        return MAG * np.log(
            (1 + hel) * fit.model.evaluate(np.atleast_1d(z), fit.theta)[1]
        )

    obs = []
    for i, k in enumerate(zip(d.cid, d.survey, strict=True)):
        a = new[k]
        if float(a["MU"]) != d.y[i] or abs(float(a["zHD"]) - d.z[i]) > 1e-7:
            raise ValueError(("distance axis", k))
        if k not in old:
            continue
        b = old[k]

        def nearby(z, hel):
            return (np.abs(z - d.z[i]) <= 0.001 + 1e-12) & (
                np.abs(hel - d.hel[i]) <= 0.001 + 1e-12
            )

        z, h = float(b["zHD"]), float(b["zHEL"])
        if not nearby(z, h):
            continue
        j = np.where((pp.cid == k[0]) & (pp.survey == k[1]) & nearby(pp.z, pp.hel))[0]
        y = d.y[i] - kinematic(d.z[i], d.hel[i])[0]
        dy = y - (float(b["MU"]) - kinematic(z, h)[0])
        db = float(prev[k]["biasCor_mu"]) - float(a["biasCor_mu"])
        yp, fixval = None, None
        if len(j):
            yp = (pp.y[j] - kinematic(pp.z[j], pp.hel[j])).mean()
            fixval = (fix.y[j] - pp.y[j]).mean()
        obs.append(
            [
                *k,
                dy,
                db,
                dy - db,
                len(j),
                y - yp if len(j) else "",
                fixval if len(j) else "",
            ]
        )
    write(
        study.args.out / "release_events.csv",
        "CID survey new_old delta_negative_bias remainder pp_count new_pp hoyt_pp",
        obs,
    )
    contrasts = []
    for need_pp in [False, True]:
        selected = [v for v in obs if not need_pp or v[5]]
        for name, sel in (
            ("legacy", lambda s: s != 10),
            ("foundation", lambda s: s == 150),
            ("other", lambda s: s not in (10, 150)),
        ):
            events = [v for v in selected if sel(v[1])]
            control = [v for v in selected if v[1] == 10]
            for stat in [np.mean, np.median]:

                def contrast(fn):
                    return stat([fn(v) for v in events]) - stat(
                        [fn(v) for v in control]
                    )

                row = [
                    int(need_pp),
                    name,
                    stat.__name__,
                    len(events),
                    len(control),
                    *(contrast(lambda v: v[i]) for i in (2, 3, 4)),
                ]
                if need_pp:
                    row += [
                        contrast(lambda v: v[6] - v[2]),
                        contrast(lambda v: v[6]),
                        contrast(lambda v: v[6] - v[7]),
                    ]
                else:
                    row += [""] * 3
                contrasts.append(row)
    write(
        study.args.out / "release_contrasts.csv",
        "pp_required group estimator n_group n_des new_old delta_negative_bias remainder old_pp new_pp new_hoyt",
        contrasts,
    )


def main():
    a = options()
    study = Study(a)
    for host, name, pin in PINS:
        if a.offline and not (a.cache / Path(name).name).exists():
            raise FileNotFoundError(name)
        fetch(a.cache, host, name, pin)
    covariances(study)
    matched(study)
    groups(study)


if __name__ == "__main__":
    main()
