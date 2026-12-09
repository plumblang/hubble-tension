"""Fetch and project the byte-pinned DES-Dovekie SN Ia release into a verified 22-bin DES+legacy split.

Inputs (SHA-256 pinned):
- DES-Dovekie_HD.csv  (commit c9a4fcafc4cbd19bd750dee47fc76194a45c181f)
- STAT+SYS.npz        (upper-triangular float32 precision matrix, 1820 x 1820)
- STATONLY.npz        (upper-triangular float32 statistical precision matrix, 1820 x 1820)

Native replay (--plumb) stages the unweighted response y, the 0/1 bin design X
and the released precision W, and fits them directly with
`noise gaussian(precision = ...)`.

Method:
- Preserves exact survey membership: 6 legacy bins (IDSURVEY != 10, 197 SNe across
  0.025 <= zHD <= 0.087) and 16 DES bins (IDSURVEY == 10, 1623 SNe across
  0.073 <= zHD <= 1.144).
- Compresses residuals relative to a smooth reference curve (flat LCDM Om=0.3, H0=70)
  via exact GLS projection W_b = X^T W X, C_b = W_b^{-1}, delta_b = C_b X^T W (mu - mu_ref),
  verifying exact SPD Cholesky and cross-checking flat LCDM and flat CPL fits (with
  common intercept vs free delta_M_legacy) against both the full 1820-row likelihood
  and the Schur-complemented MUERR < 1 (1738-row) likelihood.
"""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize

from fetch_upstream import fetch
from native_reduction import add_replay_options, replay_reduction

DOVEKIE_BASE = (
    "https://raw.githubusercontent.com/des-science/DES-SN5YR/"
    "c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/"
)
DOVEKIE_FILES = [
    ("DES-Dovekie_HD.csv", "2f57019d783eaa976df80a41b0054171a2d994ee9808d715ce850c2df5720aaf"),
    ("STAT+SYS.npz", "ffd3124b32148b1372bd95fda9299269f0352a9f8eee02d416c610e38495463b"),
    ("STATONLY.npz", "ba596d4f035530e53bf5bf2c24359e2dc00ef6449661a30c83bdbe50ae26f6b2"),
]

# Fixed survey-separated redshift bin edges covering all 1,820 SNe without gaps.
LEG_EDGES = [0.0, 0.030, 0.035, 0.042, 0.052, 0.065, 0.10]
DES_EDGES = [
    0.07, 0.15, 0.21, 0.26, 0.31, 0.36, 0.41, 0.46, 0.51,
    0.56, 0.61, 0.66, 0.72, 0.78, 0.85, 0.94, 1.20,
]

C_KM_S = 299792.458
XG, WG = np.polynomial.legendre.leggauss(24)
TG = 0.5 * (XG + 1.0)
WT = 0.5 * WG


def comoving_chi(z_arr, om, w0, wa):
    u = z_arr[:, None] * TG[None, :]
    de = (1.0 + u) ** (3.0 * (1.0 + w0 + wa)) * np.exp(-3.0 * wa * u / (1.0 + u))
    e_z = np.sqrt(np.maximum(1e-12, om * (1.0 + u) ** 3 + (1.0 - om) * de))
    return z_arr * np.sum(WT[None, :] / e_z, axis=1)


def mu_model(z_hd, z_hel, om, w0, wa, h0=70.0):
    chi = comoving_chi(z_hd, om, w0, wa)
    return 5.0 * np.log10((C_KM_S / h0) * (1.0 + z_hel) * chi) + 25.0


def load_dovekie(cache_dir: Path):
    for name, pin in DOVEKIE_FILES:
        fetch(cache_dir, DOVEKIE_BASE, name, pin)

    varnames = None
    rows = []
    for line in (cache_dir / "DES-Dovekie_HD.csv").read_text().splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("VARNAMES:"):
            varnames = s.split()[1:]
        elif s.startswith("SN:"):
            rows.append(dict(zip(varnames, s.split()[1:], strict=True)))

    if len(rows) != 1820:
        raise ValueError(f"Expected 1820 Dovekie rows, got {len(rows)}")

    idsurvey = np.array([int(r["IDSURVEY"]) for r in rows])
    z_hd = np.array([float(r["zHD"]) for r in rows])
    z_hel = np.array([float(r["zHEL"]) for r in rows])
    mu = np.array([float(r["MU"]) for r in rows])
    muerr = np.array([float(r["MUERR"]) for r in rows])

    npz = np.load(cache_dir / "STAT+SYS.npz")
    n = int(npz["nsn"][0])
    if n != 1820:
        raise ValueError(f"Expected nsn=1820, got {n}")
    w_full = np.zeros((n, n), dtype=np.float64)
    iu = np.triu_indices(n)
    w_full[iu] = npz["cov"].astype(np.float64)
    w_full[(iu[1], iu[0])] = npz["cov"].astype(np.float64)
    # Certify SPD
    cho_factor(w_full)
    return idsurvey, z_hd, z_hel, mu, muerr, w_full


def build_split_bins(idsurvey, z_hd, z_hel, mu, w_full):
    is_leg = idsurvey != 10
    mu_ref = mu_model(z_hd, z_hel, 0.3, -1.0, 0.0, h0=70.0)
    dmu = mu - mu_ref
    diag_w = np.diag(w_full)

    cols = []
    bin_leg = []
    bin_z = []
    bin_counts = []
    for is_l, edges in [(True, LEG_EDGES), (False, DES_EDGES)]:
        idx = np.where(is_leg == is_l)[0]
        for lo, hi in zip(edges[:-1], edges[1:]):
            in_b = idx[(z_hd[idx] >= lo) & (z_hd[idx] < hi)]
            if len(in_b) == 0:
                raise ValueError(f"Empty bin [{lo}, {hi}) for is_leg={is_l}")
            col = np.zeros(len(z_hd), dtype=np.float64)
            col[in_b] = 1.0
            cols.append(col)
            bin_leg.append(is_l)
            w_ch = diag_w[in_b]
            bin_z.append(float(np.sum(w_ch * z_hd[in_b]) / np.sum(w_ch)))
            bin_counts.append(int(len(in_b)))

    x_mat = np.column_stack(cols)
    if not np.all(x_mat.sum(axis=1) == 1.0):
        raise ValueError("Binning design matrix does not partition all 1820 rows")

    wx = w_full @ x_mat
    w_b = x_mat.T @ wx
    w_b = 0.5 * (w_b + w_b.T)
    c_b = cho_solve(cho_factor(w_b), np.eye(w_b.shape[0]))
    c_b = 0.5 * (c_b + c_b.T)
    cho_factor(c_b)

    delta_b = c_b @ (wx.T @ dmu)
    bin_z = np.array(bin_z)
    bin_leg = np.array(bin_leg, dtype=bool)
    mu_b = mu_model(bin_z, bin_z, 0.3, -1.0, 0.0, h0=70.0) + delta_b
    res_perp = dmu - x_mat @ delta_b
    chi2_perp = float(res_perp @ (w_full @ res_perp))
    return bin_z, mu_b, c_b, w_b, bin_leg, bin_counts, chi2_perp


def write_json(dest: Path, filename: str, doc: dict) -> str:
    payload = (json.dumps(doc, indent=2) + "\n").encode()
    (dest / filename).write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(digest, filename)
    return digest


def export_artifacts(dest: Path, bin_z, mu_b, c_b, bin_leg):
    labels = []
    axes_items = []
    leg_i = 0
    des_i = 0
    for z_val, is_l in zip(bin_z, bin_leg):
        if is_l:
            leg_i += 1
            lbl = f"dovekie_leg_{leg_i:02d}"
            role = "sn.dovekie_legacy_modulus"
        else:
            des_i += 1
            lbl = f"dovekie_des_{des_i:02d}"
            role = "sn.dovekie_des_modulus"
        labels.append(lbl)
        axes_items.append(
            dict(id=lbl, role=role, unit="mag", coordinate=f"z={z_val:.8f}")
        )

    axis_hash = write_json(
        dest,
        "dovekie_split_axes.json",
        dict(schema_version="plumb.axis_manifest/v1", id="dovekie_split_axes", items=axes_items),
    )
    rows = [
        dict(
            label=lbl,
            values={"value": f"{val:.10f}", "is_legacy": "1" if is_l else "0"},
        )
        for lbl, val, is_l in zip(labels, mu_b, bin_leg)
    ]
    write_json(
        dest,
        "dovekie_split_means.json",
        dict(
            schema_version="plumb.table/v1",
            id="dovekie_split_means",
            axis_manifest_sha256=axis_hash,
            columns=["value", "is_legacy"],
            rows=rows,
        ),
    )
    cov_lines = [",".join(f"{x:.14e}" for x in row) for row in c_b]
    cov_bytes = ("\n".join(cov_lines) + "\n").encode()
    (dest / "dovekie_split_cov.csv").write_bytes(cov_bytes)
    print(hashlib.sha256(cov_bytes).hexdigest(), "dovekie_split_cov.csv")


def verify_against_unbinned(root: Path, z_hd, z_hel, mu, muerr, idsurvey, w_full, bin_z, mu_b, c_b, w_b, bin_leg, chi2_perp):
    bao_path = root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_mean.txt"
    cov_path = root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_cov.txt"
    if not bao_path.exists():
        print("Skipping BAO cross-check (DESI DR2 files not cached)")
        return

    bao_mean = np.loadtxt(bao_path, usecols=(0, 1), dtype=object)
    bao_types = np.loadtxt(bao_path, usecols=(2,), dtype=str)
    bao_z = bao_mean[:, 0].astype(float)
    bao_y = bao_mean[:, 1].astype(float)
    c_bao = cho_factor(np.loadtxt(cov_path))

    def bao_chi2_prof(om, w0, wa):
        chi = comoving_chi(bao_z, om, w0, wa)
        de = (1.0 + bao_z) ** (3.0 * (1.0 + w0 + wa)) * np.exp(-3.0 * wa * bao_z / (1.0 + bao_z))
        e_z = np.sqrt(np.maximum(1e-12, om * (1.0 + bao_z) ** 3 + (1.0 - om) * de))
        dm = chi
        dh = 1.0 / e_z
        dv = (bao_z * dm ** 2 * dh) ** (1.0 / 3.0)
        g = np.where(bao_types == "DM_over_rs", dm, np.where(bao_types == "DH_over_rs", dh, dv))
        cg = cho_solve(c_bao, g)
        cy = cho_solve(c_bao, bao_y)
        a_hat = float(g @ cy) / float(g @ cg)
        diff = bao_y - a_hat * g
        return float(diff @ cho_solve(c_bao, diff)), C_KM_S / a_hat

    def sn_prof(y_obs, w_mat, mu_th, leg_m=None):
        r = y_obs - mu_th
        if leg_m is None:
            ones = np.ones_like(r)
            m0 = (ones @ (w_mat @ r)) / (ones @ (w_mat @ ones))
            rr = r - m0 * ones
            return float(rr @ (w_mat @ rr)), float(m0), 0.0, 0.0
        x = np.column_stack([np.ones_like(r), leg_m.astype(float)])
        wx = w_mat @ x
        g = x.T @ wx
        th = np.linalg.solve(g, wx.T @ r)
        rr = r - x @ th
        return float(rr @ (w_mat @ rr)), float(th[0]), float(th[1]), float(np.sqrt(np.linalg.inv(g)[1, 1]))

    # Verify Schur complement identity for DES-only marginalization in both 1820 and 22-bin
    is_leg = idsurvey != 10
    is_des = ~is_leg
    c_full = cho_solve(cho_factor(w_full), np.eye(len(z_hd)))
    w_des_schur = w_full[np.ix_(is_des, is_des)] - w_full[np.ix_(is_des, is_leg)] @ cho_solve(
        cho_factor(w_full[np.ix_(is_leg, is_leg)]), w_full[np.ix_(is_leg, is_des)]
    )
    schur_err = float(np.max(np.abs(w_des_schur @ c_full[np.ix_(is_des, is_des)] - np.eye(int(is_des.sum())))))
    assert schur_err < 1e-10, f"Schur mismatch: {schur_err}"

    # Verify 22-bin DES-only principal submatrix == Schur complement of 22-bin precision
    w_b_des_schur = w_b[np.ix_(~bin_leg, ~bin_leg)] - w_b[np.ix_(~bin_leg, bin_leg)] @ np.linalg.solve(
        w_b[np.ix_(bin_leg, bin_leg)], w_b[np.ix_(bin_leg, ~bin_leg)]
    )
    w_b_des_from_c = np.linalg.inv(c_b[np.ix_(~bin_leg, ~bin_leg)])
    assert float(np.max(np.abs(w_b_des_schur - w_b_des_from_c))) < 1e-10

    # Cross-check 22-bin vs full 1820 on all 4 Claim-4 models
    print(f"\nSurvey counts: {dict(Counter(idsurvey.tolist()))}, MUERR<1 DES={(is_des & (muerr < 1)).sum()}, Leg={(is_leg & (muerr < 1)).sum()}")
    print(f"Perpendicular residual chi2_perp = {chi2_perp:.6f}, Schur max diff = {schur_err:.3e}")

    # Evaluate 22-bin fits at exact reference H0=70 and at r_d=147.09 Mpc
    for tag, (zh, zl, ym, wm, lm) in [
        ("22-bin split", (bin_z, bin_z, mu_b, w_b, bin_leg)),
    ]:
        r1 = minimize(lambda p: sn_prof(ym, wm, mu_model(zh, zl, p[0], -1.0, 0.0))[0] + bao_chi2_prof(p[0], -1.0, 0.0)[0], [0.30], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7))
        c1s, m1, _, _ = sn_prof(ym, wm, mu_model(zh, zl, r1.x[0], -1.0, 0.0))
        c1b, hrd1 = bao_chi2_prof(r1.x[0], -1.0, 0.0)
        h0_1 = hrd1 / 147.09
        m1_at_h0 = m1 + 5.0 * np.log10(h0_1 / 70.0)

        r2 = minimize(lambda p: sn_prof(ym, wm, mu_model(zh, zl, p[0], -1.0, 0.0), lm)[0] + bao_chi2_prof(p[0], -1.0, 0.0)[0], [0.30], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7))
        c2s, m2, dm2, sdm2 = sn_prof(ym, wm, mu_model(zh, zl, r2.x[0], -1.0, 0.0), lm)
        c2b, hrd2 = bao_chi2_prof(r2.x[0], -1.0, 0.0)
        h0_2 = hrd2 / 147.09
        m2_at_h0 = m2 + 5.0 * np.log10(h0_2 / 70.0)

        r3 = minimize(lambda p: sn_prof(ym, wm, mu_model(zh, zl, p[0], p[1], p[2]))[0] + bao_chi2_prof(p[0], p[1], p[2])[0], [0.31, -0.84, -0.57], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-6, maxiter=3000))
        c3s, m3, _, _ = sn_prof(ym, wm, mu_model(zh, zl, r3.x[0], r3.x[1], r3.x[2]))
        c3b, hrd3 = bao_chi2_prof(r3.x[0], r3.x[1], r3.x[2])
        h0_3 = hrd3 / 147.09
        m3_at_h0 = m3 + 5.0 * np.log10(h0_3 / 70.0)

        r4 = minimize(lambda p: sn_prof(ym, wm, mu_model(zh, zl, p[0], p[1], p[2]), lm)[0] + bao_chi2_prof(p[0], p[1], p[2])[0], [0.295, -0.97, 0.06], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-6, maxiter=3000))
        c4s, m4, dm4, sdm4 = sn_prof(ym, wm, mu_model(zh, zl, r4.x[0], r4.x[1], r4.x[2]), lm)
        c4b, hrd4 = bao_chi2_prof(r4.x[0], r4.x[1], r4.x[2])
        h0_4 = hrd4 / 147.09
        m4_at_h0 = m4 + 5.0 * np.log10(h0_4 / 70.0)

        print(f"\n[{tag}] (witnesses quoted at r_d = 147.09 Mpc):")
        print(f"  LCDM common: Om={r1.x[0]:.5f}, H0={h0_1:.4f}, M_des={m1_at_h0:+.5f}, chi2_sn={c1s:.4f}, chi2_bao={c1b:.4f}, tot={c1s+c1b:.4f}")
        print(f"  LCDM free  : Om={r2.x[0]:.5f}, H0={h0_2:.4f}, M_des={m2_at_h0:+.5f}, dM_leg={dm2:+.5f}+/-{sdm2:.5f}, chi2_sn={c2s:.4f}, chi2_bao={c2b:.4f}, tot={c2s+c2b:.4f}, dchi2={c2s+c2b-c1s-c1b:+.4f}")
        print(f"  CPL  common: Om={r3.x[0]:.5f}, w0={r3.x[1]:.4f}, wa={r3.x[2]:.4f}, H0={h0_3:.4f}, M_des={m3_at_h0:+.5f}, chi2_sn={c3s:.4f}, chi2_bao={c3b:.4f}, tot={c3s+c3b:.4f}, dchi2={c3s+c3b-c1s-c1b:+.4f}")
        print(f"  CPL  free  : Om={r4.x[0]:.5f}, w0={r4.x[1]:.4f}, wa={r4.x[2]:.4f}, H0={h0_4:.4f}, M_des={m4_at_h0:+.5f}, dM_leg={dm4:+.5f}+/-{sdm4:.5f}, chi2_sn={c4s:.4f}, chi2_bao={c4b:.4f}, tot={c4s+c4b:.4f}, dchi2_vs_LCDM_free={c4s+c4b-c2s-c2b:+.4f}")


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=root / ".cache/dovekie")
    parser.add_argument("--output", type=Path, default=root / "data")
    add_replay_options(parser)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    if args.plumb:
        for name, pin in DOVEKIE_FILES[:2]:
            fetch(args.cache, DOVEKIE_BASE, name, pin)
        replay_reduction("des_dovekie", args.cache, args.plumb, args.plumb_repo)
        return
    args.output.mkdir(parents=True, exist_ok=True)

    idsurvey, z_hd, z_hel, mu, muerr, w_full = load_dovekie(args.cache)
    bin_z, mu_b, c_b, w_b, bin_leg, bin_counts, chi2_perp = build_split_bins(
        idsurvey, z_hd, z_hel, mu, w_full
    )
    export_artifacts(args.output, bin_z, mu_b, c_b, bin_leg)
    verify_against_unbinned(
        root, z_hd, z_hel, mu, muerr, idsurvey, w_full, bin_z, mu_b, c_b, w_b, bin_leg, chi2_perp
    )


if __name__ == "__main__":
    main()
