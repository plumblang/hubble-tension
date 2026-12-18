"""What in the released data constrains a residual DES–legacy magnitude step?"""

from dataclasses import replace

import numpy as np
from scipy.linalg import cholesky, solve_triangular

from fitting import MAG, Panel, Photometry
from histories import menu
from observations import options, write, load_table
from search import Study, PANELS
from validation import results, PROBES


def cov_response(W, contrast):
    return np.linalg.norm(np.linalg.solve(W.T, contrast))


def contrasts(study, des, pp, models):
    rows = []
    for tolerance in [1e-4, 1e-3]:
        # One vote per exact CID and survey combination, before any fitting.
        pairs = []
        for i, cid in enumerate(des.cid):
            indices = np.flatnonzero(
                (pp.cid == cid)
                & (pp.survey == des.survey[i])
                & (abs(pp.hel - des.hel[i]) <= tolerance + 1e-12)
                & (abs(pp.z - des.z[i]) <= tolerance + 1e-12)
            )
            if len(indices):
                pairs.append((i, indices))
        if tolerance == 1e-3:
            partitions(study, des, pp, pairs, models["lcdm"])
        counts = {
            flag: sum(des.step[i] == flag for i, _ in pairs) for flag in (True, False)
        }
        if len(set(des.cid[i] for i, _ in pairs)) != len(pairs):
            raise ValueError("CID reuse")
        d = np.zeros(len(des.y))
        p = np.zeros(len(pp.y))
        for i, idx in pairs:
            d[i] = (1 if des.step[i] else -1) / counts[des.step[i]]
            p[idx] = d[i] / len(idx)
        if max(abs(sum(d)), abs(sum(p))) > 1.0e-12:
            raise ValueError("intercept leakage")
        sd = cov_response(des.W, d)
        sp = cov_response(pp.W, p)
        for key in ["none", *PROBES]:

            def mean(s, coeff):
                correction = 0
                if key != "none":
                    fit = models[key]
                    correction = MAG * np.log(
                        (1 + s.hel) * fit.model.evaluate(s.z, fit.theta)[1]
                    )
                return coeff @ (s.y - correction)

            delta = mean(des, d) - mean(pp, p)
            rows.append(
                [
                    tolerance,
                    counts[True],
                    counts[False],
                    key,
                    delta,
                    sd,
                    sp,
                    abs(sd - sp),
                    sd + sp,
                ]
            )
    write(
        study.args.out / "same_events.csv",
        "z_tol legacy des correction relative_step sigma_des sigma_pp min_sigma max_sigma",
        rows,
    )


def partitions(study, des, pp, pairs, ref):
    def corrected(s):
        return s.y - MAG * np.log((1 + s.hel) * ref.model.evaluate(s.z, ref.theta)[1])

    d, p = corrected(des), corrected(pp)
    events = []
    for i, j in pairs:
        events.append(
            [
                des.cid[i],
                des.survey[i],
                des.z[i],
                des.hel[i],
                pp.z[j].mean(),
                pp.hel[j].mean(),
                len(j),
                d[i] - p[j].mean(),
            ]
        )
    write(
        study.args.out / "matched.csv",
        "CID survey zHD_des zHEL_des zHD_pp zHEL_pp count_pp corrected_difference",
        events,
    )
    differences = []
    control = np.array([v[-1] for v in events if v[1] == 10])
    for label, ids in [
        ("all", None),
        ("survey150", {150}),
        ("others", {5, 63, 64, 65, 66}),
    ]:
        legacy = np.array(
            [v[-1] for v in events if v[1] != 10 and (ids is None or v[1] in ids)]
        )
        for key, statistic in [("mean", np.mean), ("median", np.median)]:
            differences.append(
                [
                    label,
                    key,
                    len(legacy),
                    len(control),
                    statistic(legacy) - statistic(control),
                ]
            )
    write(
        study.args.out / "matched_groups.csv",
        "legacy estimator n_legacy n_des relative_step",
        differences,
    )
    raw = load_table(study.args.cache / "Pantheon+SH0ES.dat")
    rows = []
    base = study.panel(PANELS["des"])
    for tag, cids in [
        ("matched", [v[0] for v in events]),
        ("pp", pp.cid),
        ("any_pp_row", [r["CID"] for r in raw]),
    ]:
        mask = ~np.isin(des.cid, cids)
        s = des.subset(mask)
        for step in (False, True):
            panel = Panel(Photometry(s, step), base.cc, base.bao)
            for key in PROBES:
                fit = panel.fit(menu()[key])
                if not fit.ok:
                    raise ValueError((tag, key))
                rows.append(
                    [
                        tag,
                        sum(s.step),
                        sum(~s.step),
                        int(step),
                        key,
                        fit.chi,
                        fit.offset,
                        fit.theta[0],
                        fit.model.elapsed(fit.theta),
                    ]
                )
    write(
        study.args.out / "removed.csv",
        "removed n_legacy n_des step_free model chi2 preferred_step H0 dt_Gyr",
        rows,
    )


def local(study, s):
    # In the narrow support estimate the kinematic trend directly. Retain
    # marginal covariance, including all retained cross-survey systematics.
    overlap = (min(s.z[~s.step]), max(s.z[s.step]))
    rows = []
    for lo, hi in [overlap, (0.06, 0.10), (0.05, 0.12)]:
        mask = (s.z >= lo) & (s.z <= hi)
        selector = np.eye(len(s.z))[:, mask]
        whitening = solve_triangular(s.W.T, selector, lower=True)
        L = cholesky(whitening.T @ whitening, lower=True)
        z = s.z[mask]
        y = s.y[mask] - MAG * np.log((1 + s.hel[mask]) * z)
        wy = solve_triangular(L, y, lower=True)
        for degree in range(3):
            X = np.column_stack(
                [s.step[mask], np.vander((z - np.mean(z)) / np.ptp(z), degree + 1)]
            )
            wx = solve_triangular(L, X, lower=True)
            cov = np.linalg.inv(wx.T @ wx)
            beta = cov @ wx.T @ wy
            chi = np.linalg.norm(wx @ beta - wy) ** 2
            rows.append(
                [
                    lo,
                    hi,
                    degree,
                    mask.sum(),
                    sum(mask & ~s.step),
                    beta[0],
                    np.sqrt(cov[0, 0]),
                    chi,
                ]
            )
    write(
        study.args.out / "local_step.csv",
        "z_lo z_hi degree n n_des step sigma chi2",
        rows,
    )


def main():
    args = options()
    study = Study(args)
    des = study.sn["des"]
    p = study.panel(PANELS["des"])
    free = study.panel(PANELS["des_step"])
    known = {r.model.label: r for r in results(args.out, "des", p)}
    stepped = {r.model.label: r for r in results(args.out, "des_step", free)}
    local(study, des)
    contrasts(study, des, study.sn["pp"], known)
    # The released statistical precision is an alternative covariance, not
    # independent data. Project along the same frozen step estimator.
    with np.load(args.cache / "STATONLY.npz", allow_pickle=False) as f:
        if int(f["nsn"][0]) != len(des.z):
            raise ValueError("axis count")
        w = np.zeros_like(des.W)
        idx = np.triu_indices(len(w))
        w[idx] = w[idx[::-1]] = f["cov"]
    stat = cholesky(w)
    row = free.sn.proj[1] @ des.W
    total = cov_response(des.W, row)
    noise = cov_response(stat, row)
    stat_panel = Panel(Photometry(replace(des, W=stat), True), p.cc, p.bao)
    records = []
    for key in PROBES:
        common = known[key]
        shifted = stepped[key]
        fixed = free.result(common.model, common.theta)
        alt = stat_panel.fit(common.model)
        if abs(common.chi - fixed.chi - (fixed.offset / total) ** 2) > 1e-6:
            raise ValueError("step projection failed")
        records.append(
            [
                key,
                common.chi,
                shifted.chi,
                fixed.offset,
                total,
                noise,
                total**2 - noise**2,
                shifted.offset,
                alt.offset,
                common.chi - fixed.chi,
                fixed.chi - shifted.chi,
                common.sn - shifted.sn,
                common.clocks - shifted.clocks,
                common.bao - shifted.bao,
            ]
        )
    write(
        args.out / "step.csv",
        "model common_chi2 free_chi2 step_before_shape_refit fixed_shape_sigma stat_along_same_weights var_difference step_refit stat_only_refit gain_at_fixed_shape extra_after_refit sn_gain clock_gain geometry_gain",
        records,
    )
    scans = []
    for delta in np.arange(-0.060, 0.101, 0.005):
        sn = Photometry(replace(des, y=des.y - delta * des.step), False)
        trial = Panel(sn, p.cc, p.bao)
        for key in PROBES:
            r = trial.fit(menu()[key])
            if not r.ok:
                raise ValueError("profile fit did not converge")
            scans.append(
                [
                    key,
                    delta,
                    r.chi,
                    r.chi - stepped[key].chi,
                    r.sn,
                    r.clocks,
                    r.bao,
                    r.theta[0],
                    r.model.elapsed(r.theta),
                ]
            )
    write(
        args.out / "step_profile.csv",
        "model imposed_step chi2 above_free sn clocks bao H0 dt_Gyr",
        scans,
    )


if __name__ == "__main__":
    main()
