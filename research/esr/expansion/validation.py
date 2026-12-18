"""Redshift-block re-selection and shape checks. Everything here is development data."""

import csv
from dataclasses import replace

import numpy as np
from scipy.linalg import solve, cho_solve, cho_factor

from histories import menu
from fitting import MAG, Rulers
from observations import C, options, write
from search import Study, choices, fit_all, PANELS, FOLDS, HEADER, line

PROBES = (
    "lcdm",
    "stretch",
    "fluid",
    "cpl",
    "b2_02_12",
    "b4_05_12345",
    "b5_12_123456789abc",
)


def results(out, name, panel):
    with (out / "fits" / (name + ".csv")).open() as f:
        for row in csv.DictReader(f):
            m = menu()[row["model"]]
            t = np.array(
                [float(row["h"])]
                + [float(row[f"p{i}"]) for i in range(1, int(row["k"]))]
            )
            fit = panel.result(m, t)
            if abs(fit.chi - float(row["chi2"])) > 1e-5:
                raise ValueError((name, m.label, "stale fit"))
            yield fit


def fixed(panel, r):
    # No re-profiling of additive magnitude, rate or ruler parameters here.
    sn = panel.sn.sn
    flow = ~sn.cal
    _, distance = r.model.evaluate(sn.z[flow], r.theta)
    pred = np.zeros(len(sn.z))
    pred[flow] = MAG * np.log((1 + sn.hel[flow]) * distance)
    if sn.cal.any():
        pred[flow] += 25 + MAG * np.log(C / r.theta[0])
    pred = pred + r.intercept + r.offset * sn.step
    inv, _ = r.model.evaluate(panel.cc.z, r.theta)
    differences = [pred - sn.y, r.theta[0] / inv - panel.cc.y]
    if panel.bao:
        if panel.bao.mode != "common" or len(r.amp) != 1:
            raise ValueError("one transferred ruler required")
        inv, distance = r.model.evaluate(panel.bao.z, r.theta)
        g = panel.bao.prediction(inv, distance, inv[:, None], distance[:, None])[0]
        differences.append(r.amp[0] * g - panel.bao.block.y)
    return differences


def target(full, fold):
    return {
        "sn": (0, full.sn.sn.z >= 0.8),
        "clocks": (1, full.cc.z > 1.15),
        "lya": (2, full.bao.z >= 2.0),
    }[fold]


def omitted(full, fit, fold, train):
    idx, mask = target(full, fold)
    residual = fixed(full, fit)[idx]
    W = (full.sn.sn.W, full.cc.W, full.bao.block.W)[idx]
    full_cost = np.linalg.norm(W @ residual) ** 2
    fixed_train = fixed(train, fit)[idx]
    w_keep = (train.sn.sn.W, train.cc.W, train.bao.block.W)[idx]
    cost = full_cost - np.linalg.norm(w_keep @ fixed_train) ** 2
    # Independent precision-block calculation of the conditional Gaussian.
    bb = W[:, mask]
    P = bb.T @ bb
    pull = bb.T @ (W @ residual)
    mean_res = solve(P, pull, assume_a="pos")
    if abs(cost - pull @ mean_res) > 1e-6:
        raise ValueError("conditional residual disagreement")
    return (
        cost,
        int(mask.sum()),
        float(np.mean(mean_res)),
        float(np.mean(residual[mask])),
    )


def heldout(study):
    out = study.args.out
    records = []
    for name in ("des", "des_step"):
        full = study.panel(PANELS[name])
        for which in FOLDS:
            p = study.panel(replace(PANELS[name], omit=which))
            fits = fit_all(p)
            tag = f"{name}_omit_{which}"
            write(
                out / "fits" / (tag + ".csv"),
                HEADER,
                (line(tag, r) for r in fits.values()),
            )
            selected = choices(fits)
            # Explicit post-selection diagnostic of the forms found using every row.
            for key in PROBES:
                selected["post_" + key] = fits[key]
            base, *_ = omitted(full, selected["lcdm"], which, p)
            for rule, r in selected.items():
                cost, n, avg, raw = omitted(full, r, which, p)
                if abs(p.sn.direct(r.model, r.theta)[0] - r.sn) > 1e-5:
                    raise ValueError("fold approximation drift")
                records.append(
                    [
                        name,
                        which,
                        rule,
                        r.model.label,
                        r.chi,
                        r.score,
                        cost,
                        cost - base,
                        n,
                        avg,
                        raw,
                        r.model.elapsed(r.theta),
                        r.intercept,
                        r.offset,
                        r.amp[0],
                    ]
                )
            print(
                tag,
                [
                    (r[2], r[3], round(float(r[7]), 2))
                    for r in records[-len(selected) :]
                    if not r[2].startswith("post")
                ],
                flush=True,
            )
    write(
        out / "heldout.csv",
        "panel omit rule model train_chi2 train_Q conditional_chi2 delta_to_lcdm n mean_conditional_residual mean_raw_residual dt_Gyr intercept step amp",
        records,
    )


def ap_contrasts(data, r):
    # F_AP = D_M/D_H = I(z)*E(z). Linear data residuals retain the covariance.
    inv, dist = r.model.evaluate(data.z, r.theta)
    T = []
    values = []
    for z in np.unique(data.z):
        use = data.z == z
        if use.sum() == 1:
            continue
        (i,) = np.flatnonzero(use & (data.role == "bao.d_m_over_r_d"))
        (j,) = np.flatnonzero(use & (data.role == "bao.d_h_over_r_d"))
        F = dist[i] / inv[j]
        t = np.zeros(len(data.y))
        t[i] = 1
        t[j] = -F
        T.append(t)
        values.append(
            [z, data.y[i], data.y[j], F, t @ data.y / np.sqrt(t @ data.cov @ t)]
        )
    T = np.stack(T)
    e = T @ data.y
    chi = e @ cho_solve(cho_factor(T @ data.cov @ T.T), e)
    return values, chi


def external(study):
    out = study.args.out
    ap = []
    rows = []
    for name in ("des_late", "des_late_step", "pp_late", "pp_ceph_late"):
        p = study.panel(PANELS[name])
        fits = {r.model.label: r for r in results(out, name, p)}
        selected = {m: fits[m] for m in PROBES}
        for r in choices(fits).values():
            selected[r.model.label] = r
        for key, r in selected.items():
            vals, check = ap_contrasts(study.bao, r)
            ap.extend([[name, key, *v] for v in vals])
            costs = []
            for mode in ["common", "ap"]:
                bao = Rulers(study.bao, mode)
                inv, distance = r.model.evaluate(bao.z, r.theta)
                g, j = bao.prediction(inv, distance, inv[:, None], distance[:, None])
                model, _, amps = bao.profile(g, j, bao.yw)
                if (amps <= 0).any():
                    raise ValueError("nonpositive fitted amplitude")
                if mode == "common":
                    amp = amps[0]
                costs.append(np.sum((model - bao.yw) ** 2))
            if abs(check - costs[1]) > 1e-8:
                raise ValueError("AP profile and contrast disagreement")
            rows.append([name, key, r.chi, *costs, amp, r.model.elapsed(r.theta)])
        print(name, "external contrasts checked", flush=True)
    write(
        out / "geometry.csv",
        "training model training_chi2 common_chi2 ap_chi2 common_amp dt_Gyr",
        rows,
    )
    write(
        out / "ap.csv",
        "training model z DM_over_rd DH_over_rd predicted_Fap marginal_pull",
        ap,
    )


def main():
    study = Study(options())
    external(study)
    heldout(study)


if __name__ == "__main__":
    main()
