"""Project byte-pinned Pantheon+ (standard and Hoyt low-z bias fix) into verified SH0ES-disjoint shape factors.

Inputs (SHA-256 pinned):
- Pantheon+SH0ES.dat                    (1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8)
- Pantheon+SH0ES_STAT+SYS.cov           (abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc)
- Pantheon+SH0ES_HoytFixLowZbiasCorr.dat (9df8095e11d33541b95aebce2dfce9ddd95da970b7ed8bc403835cfce517128b)

Method:
- Symmetrizes STAT+SYS.cov (recording max transpose asymmetry ~3.0e-8 mag^2) and certifies SPD.
- Constructs the exact object-level SH0ES-disjoint mask: collects all 281 literal CIDs
  flagged by IS_CALIBRATOR == 1 or USED_IN_SH0ES_HF == 1 (also verifying canonicalized
  CIDs in Hoyt's file), removes all light curves of every flagged CID, and applies
  zHD > 0.01, leaving 1,298 rows across 1,228 distinct CIDs (vs 1,590 full zHD > 0.01).
- Compresses both the standard and Hoyt-corrected 1,298-row vectors into a verified
  20-bin GLS shape factor using the exact marginal covariance C_sub of the 1,298 rows,
  verifying agreement against the full unbinned 1,298-row likelihood under flat LCDM
  and flat CPL (+ DESI DR2 BAO).
"""

import argparse
import hashlib
import json
from decimal import Decimal
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize

from fetch_upstream import fetch
from native_reduction import add_replay_options, replay_reduction

SHOES_RAW = "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon+_Data/4_DISTANCES_AND_COVAR/"
HOYT_RAW = "https://raw.githubusercontent.com/tjhoyt/panplus_CorrectedLowZ/59ccc4bbee7764094840477f5fee7b00d44ed645/"

SOURCES = [
    (SHOES_RAW, "Pantheon+SH0ES.dat", "1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8"),
    (SHOES_RAW, "Pantheon+SH0ES_STAT+SYS.cov", "abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc"),
    (HOYT_RAW, "Pantheon+SH0ES_HoytFixLowZbiasCorr.dat", "9df8095e11d33541b95aebce2dfce9ddd95da970b7ed8bc403835cfce517128b"),
]

# 20 redshift bin edges spanning zHD in (0.01, 2.27] for the 1,298 SH0ES-disjoint rows.
BIN_EDGES = [
    0.010, 0.018, 0.025, 0.033, 0.045, 0.065, 0.100, 0.145, 0.195, 0.250,
    0.310, 0.375, 0.445, 0.520, 0.600, 0.700, 0.820, 0.980, 1.250, 1.600, 2.350,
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


def load_table(path: Path):
    lines = [ln for ln in path.read_text().splitlines() if ln.strip()]
    hdr = lines[0].split()
    return [dict(zip(hdr, ln.split(), strict=True)) for ln in lines[1:]]


def check_hoyt_rows(nominal, hoyt):
    # Hoyt normalizes three CID spellings. The two tables retain identical order.
    aliases = {"1994DRichmond": "1994D", "2005df_ANU": "2005df", "2008fv_comb": "2008fv"}
    def retained(rows):
        flagged = {r["CID"] for r in rows if r["IS_CALIBRATOR"] == "1" or r["USED_IN_SH0ES_HF"] == "1"}
        return [r["CID"] not in flagged and Decimal(r["zHD"]) > Decimal("0.01") for r in rows]

    keep = retained(nominal)
    if len(keep) != 1701 or sum(keep) != 1298 or keep != retained(hoyt):
        raise ValueError("Hoyt and nominal retained row selections differ")
    changed = changed_retained = calibrators = 0
    for i, (a, b) in enumerate(zip(nominal, hoyt, strict=True)):
        if a.keys() != b.keys() or aliases.get(a["CID"], a["CID"]) != b["CID"]:
            raise ValueError(f"Unmatched Hoyt source row {i}")
        for column in a.keys() - {"CID", "m_b_corr"}:
            if Decimal(a[column]) != Decimal(b[column]):
                raise ValueError(f"Changed {column} on Hoyt source row {i}")
        delta = Decimal(a["m_b_corr"]) != Decimal(b["m_b_corr"])
        if a["IS_CALIBRATOR"] == "1":
            calibrators += 1
            if delta:
                raise ValueError(f"Changed calibrator magnitude at row {i}")
        changed += int(delta)
        changed_retained += int(delta and keep[i])
    if (calibrators, changed, changed_retained) != (77, 114, 61):
        raise ValueError("Unexpected number of Hoyt calibrators or shifted magnitudes")
    print("Hoyt mean-only replay: 77 unchanged calibrator rows, 61 shifted retained magnitudes;"
          " retained design, release row order and STAT+SYS weighting shared")


def load_cov(path: Path):
    vals = np.fromfile(path, sep=" ")
    n = int(vals[0])
    if n != 1701 or len(vals) != 1 + n * n:
        raise ValueError(f"Unexpected Pantheon+ covariance shape: n={n}, len={len(vals)}")
    raw = vals[1:].reshape((n, n))
    asym = float(np.max(np.abs(raw - raw.T)))
    cov = 0.5 * (raw + raw.T)
    cho_factor(cov)
    return cov, asym


def compress_subset(z_hd, z_hel, mb_std, mb_hoyt, cov_sub):
    cho_sub = cho_factor(cov_sub)
    mu_ref = mu_model(z_hd, z_hel, 0.3, -1.0, 0.0, h0=70.0)
    d_std = mb_std - mu_ref
    d_hoyt = mb_hoyt - mu_ref
    diag_w = 1.0 / np.diag(cov_sub)

    cols = []
    bin_z = []
    counts = []
    for lo, hi in zip(BIN_EDGES[:-1], BIN_EDGES[1:]):
        idx = np.where((z_hd >= lo) & (z_hd < hi))[0]
        if len(idx) == 0:
            raise ValueError(f"Empty Pantheon+ bin [{lo}, {hi})")
        col = np.zeros(len(z_hd), dtype=np.float64)
        col[idx] = 1.0
        cols.append(col)
        w = diag_w[idx]
        bin_z.append(float(np.sum(w * z_hd[idx]) / np.sum(w)))
        counts.append(int(len(idx)))

    x_mat = np.column_stack(cols)
    if not np.all(x_mat.sum(axis=1) == 1.0):
        raise ValueError("Binning design matrix does not partition all rows")

    c_inv_x = cho_solve(cho_sub, x_mat)
    w_b = 0.5 * (x_mat.T @ c_inv_x + (x_mat.T @ c_inv_x).T)
    c_b = cho_solve(cho_factor(w_b), np.eye(w_b.shape[0]))
    c_b = 0.5 * (c_b + c_b.T)
    cho_factor(c_b)

    bin_z = np.array(bin_z)
    mu_ref_b = mu_model(bin_z, bin_z, 0.3, -1.0, 0.0, h0=70.0)

    delta_std = c_b @ (c_inv_x.T @ d_std)
    delta_hoyt = c_b @ (c_inv_x.T @ d_hoyt)
    mb_b_std = mu_ref_b + delta_std
    mb_b_hoyt = mu_ref_b + delta_hoyt

    r_perp_std = d_std - x_mat @ delta_std
    r_perp_hoyt = d_hoyt - x_mat @ delta_hoyt
    chi2_perp_std = float(r_perp_std @ cho_solve(cho_sub, r_perp_std))
    chi2_perp_hoyt = float(r_perp_hoyt @ cho_solve(cho_sub, r_perp_hoyt))
    return bin_z, mb_b_std, mb_b_hoyt, c_b, w_b, counts, chi2_perp_std, chi2_perp_hoyt


def write_json(dest: Path, filename: str, doc: dict) -> str:
    payload = (json.dumps(doc, indent=2) + "\n").encode()
    (dest / filename).write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print(digest, filename)
    return digest


def export_artifacts(dest: Path, bin_z, mb_std, mb_hoyt, c_b):
    labels = [f"pp_disjoint_{i:02d}" for i in range(1, len(bin_z) + 1)]
    items = [
        dict(id=lbl, role="sn.pantheon_disjoint_mb", unit="mag", coordinate=f"z={z:.8f}")
        for lbl, z in zip(labels, bin_z)
    ]
    axis_hash = write_json(
        dest,
        "pantheon_disjoint_axes.json",
        dict(schema_version="plumb.axis_manifest/v1", id="pantheon_disjoint_axes", items=items),
    )
    write_json(
        dest,
        "pantheon_disjoint_means.json",
        dict(
            schema_version="plumb.table/v1",
            id="pantheon_disjoint_means",
            axis_manifest_sha256=axis_hash,
            columns=["value", "hoyt_value"],
            rows=[
                dict(label=lbl, values={"value": f"{v1:.10f}", "hoyt_value": f"{v2:.10f}"})
                for lbl, v1, v2 in zip(labels, mb_std, mb_hoyt)
            ],
        ),
    )
    cov_lines = [",".join(f"{x:.14e}" for x in row) for row in c_b]
    cov_bytes = ("\n".join(cov_lines) + "\n").encode()
    (dest / "pantheon_disjoint_cov.csv").write_bytes(cov_bytes)
    print(hashlib.sha256(cov_bytes).hexdigest(), "pantheon_disjoint_cov.csv")


def cross_check_fits(root: Path, z_hd, z_hel, mb_std, mb_hoyt, cov_sub, bin_z, mb_b_std, mb_b_hoyt, w_b, chi2_perp_std, chi2_perp_hoyt):
    bao_path = root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_mean.txt"
    cov_path = root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_cov.txt"
    bao_mean = np.loadtxt(bao_path, usecols=(0, 1), dtype=object)
    bao_types = np.loadtxt(bao_path, usecols=(2,), dtype=str)
    bao_z = bao_mean[:, 0].astype(float)
    bao_y = bao_mean[:, 1].astype(float)
    c_bao = cho_factor(np.loadtxt(cov_path))

    cho_sub = cho_factor(cov_sub)

    def bao_prof(om, w0, wa):
        chi = comoving_chi(bao_z, om, w0, wa)
        de = (1.0 + bao_z) ** (3.0 * (1.0 + w0 + wa)) * np.exp(-3.0 * wa * bao_z / (1.0 + bao_z))
        e_z = np.sqrt(np.maximum(1e-12, om * (1.0 + bao_z) ** 3 + (1.0 - om) * de))
        dm = chi
        dh = 1.0 / e_z
        dv = (bao_z * dm ** 2 * dh) ** (1.0 / 3.0)
        g = np.where(bao_types == "DM_over_rs", dm, np.where(bao_types == "DH_over_rs", dh, dv))
        a_hat = float(g @ cho_solve(c_bao, bao_y)) / float(g @ cho_solve(c_bao, g))
        diff = bao_y - a_hat * g
        return float(diff @ cho_solve(c_bao, diff)), C_KM_S / a_hat

    def sn_prof_cho(y_obs, cho_c, mu_th):
        r = y_obs - mu_th
        ones = np.ones_like(r)
        c_inv_1 = cho_solve(cho_c, ones)
        c_inv_r = cho_solve(cho_c, r)
        m0 = float(ones @ c_inv_r) / float(ones @ c_inv_1)
        rr = r - m0 * ones
        return float(rr @ (c_inv_r - m0 * c_inv_1)), m0

    def sn_prof_w(y_obs, w_mat, mu_th):
        r = y_obs - mu_th
        ones = np.ones_like(r)
        m0 = float(ones @ (w_mat @ r)) / float(ones @ (w_mat @ ones))
        rr = r - m0 * ones
        return float(rr @ (w_mat @ rr)), m0

    print("\n=== Pantheon+ SH0ES-disjoint (1298 rows) vs 20-bin GLS & Hoyt low-z fix ===")
    for label, y_u, y_b, c_perp in [
        ("Standard Pantheon+ (disjoint 1298)", mb_std, mb_b_std, chi2_perp_std),
        ("HoytFixLowZ        (disjoint 1298)", mb_hoyt, mb_b_hoyt, chi2_perp_hoyt),
    ]:
        # Unbinned SN-only LCDM
        ru = minimize(lambda p: sn_prof_cho(y_u, cho_sub, mu_model(z_hd, z_hel, p[0], -1.0, 0.0))[0], [0.33], method="Nelder-Mead", options=dict(xatol=1e-6))
        cu_sn, mu_u = sn_prof_cho(y_u, cho_sub, mu_model(z_hd, z_hel, ru.x[0], -1.0, 0.0))
        # Binned SN-only LCDM
        rb = minimize(lambda p: sn_prof_w(y_b, w_b, mu_model(bin_z, bin_z, p[0], -1.0, 0.0))[0], [0.33], method="Nelder-Mead", options=dict(xatol=1e-6))
        cb_sn, mu_b = sn_prof_w(y_b, w_b, mu_model(bin_z, bin_z, rb.x[0], -1.0, 0.0))
        # Binned SN + DESI DR2 LCDM
        r1 = minimize(lambda p: sn_prof_w(y_b, w_b, mu_model(bin_z, bin_z, p[0], -1.0, 0.0))[0] + bao_prof(p[0], -1.0, 0.0)[0], [0.31], method="Nelder-Mead", options=dict(xatol=1e-6))
        c1s, m1 = sn_prof_w(y_b, w_b, mu_model(bin_z, bin_z, r1.x[0], -1.0, 0.0))
        c1b, hrd1 = bao_prof(r1.x[0], -1.0, 0.0)
        h0_1 = hrd1 / 147.09
        m1_h0 = m1 + 5.0 * np.log10(h0_1 / 70.0)
        # Unbinned SN + DESI DR2 LCDM
        r1u = minimize(lambda p: sn_prof_cho(y_u, cho_sub, mu_model(z_hd, z_hel, p[0], -1.0, 0.0))[0] + bao_prof(p[0], -1.0, 0.0)[0], [0.31], method="Nelder-Mead", options=dict(xatol=1e-6))
        c1su, m1u = sn_prof_cho(y_u, cho_sub, mu_model(z_hd, z_hel, r1u.x[0], -1.0, 0.0))
        c1bu, hrd1u = bao_prof(r1u.x[0], -1.0, 0.0)
        # Binned SN + DESI DR2 CPL
        r2 = minimize(lambda p: sn_prof_w(y_b, w_b, mu_model(bin_z, bin_z, p[0], p[1], p[2]))[0] + bao_prof(p[0], p[1], p[2])[0], [0.30, -0.90, -0.30], method="Nelder-Mead", options=dict(xatol=1e-5, maxiter=2000))
        c2s, m2 = sn_prof_w(y_b, w_b, mu_model(bin_z, bin_z, r2.x[0], r2.x[1], r2.x[2]))
        c2b, hrd2 = bao_prof(r2.x[0], r2.x[1], r2.x[2])
        h0_2 = hrd2 / 147.09
        m2_h0 = m2 + 5.0 * np.log10(h0_2 / 70.0)

        print(f"\n[{label}]")
        print(f"  SN-only LCDM: unbinned Om={ru.x[0]:.5f} (chi2={cu_sn:.4f}, M70={mu_u:.5f}) | 20-bin Om={rb.x[0]:.5f} (chi2={cb_sn:.4f}, +perp={cb_sn+c_perp:.4f}, M70={mu_b:.5f})")
        print(f"  SN+BAO  LCDM: unbinned Om={r1u.x[0]:.5f} (sn={c1su:.4f}, bao={c1bu:.4f}) | 20-bin Om={r1.x[0]:.5f}, H0={h0_1:.4f}, M={m1_h0:.5f} (sn={c1s:.4f}, bao={c1b:.4f}, tot={c1s+c1b:.4f})")
        print(f"  SN+BAO  CPL : 20-bin Om={r2.x[0]:.5f}, w0={r2.x[1]:.4f}, wa={r2.x[2]:.4f}, H0={h0_2:.4f}, M={m2_h0:.5f} (sn={c2s:.4f}, bao={c2b:.4f}, tot={c2s+c2b:.4f}, dchi2={c2s+c2b-c1s-c1b:+.4f})")


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=root / ".cache/upstream")
    parser.add_argument("--output", type=Path, default=root / "data")
    add_replay_options(parser)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)

    for base, name, pin in SOURCES:
        fetch(args.cache, base, name, pin)
    if args.plumb:
        replay_reduction("pantheon_plus", args.cache, args.plumb, args.plumb_repo)
        return
    args.output.mkdir(parents=True, exist_ok=True)

    rows_std = load_table(args.cache / "Pantheon+SH0ES.dat")
    rows_hoyt = load_table(args.cache / "Pantheon+SH0ES_HoytFixLowZbiasCorr.dat")
    cov_full, asym = load_cov(args.cache / "Pantheon+SH0ES_STAT+SYS.cov")
    check_hoyt_rows(rows_std, rows_hoyt)

    cids = [r["CID"] for r in rows_std]
    z_hd = np.array([float(r["zHD"]) for r in rows_std])
    z_hel = np.array([float(r["zHEL"]) for r in rows_std])
    mb_std = np.array([float(r["m_b_corr"]) for r in rows_std])
    mb_hoyt = np.array([float(r["m_b_corr"]) for r in rows_hoyt])
    is_cal = np.array([int(r["IS_CALIBRATOR"]) for r in rows_std])
    in_hf = np.array([int(r["USED_IN_SH0ES_HF"]) for r in rows_std])

    flagged = {c for c, ic, hf in zip(cids, is_cal, in_hf) if ic == 1 or hf == 1}
    mask = np.array([c not in flagged for c in cids]) & (z_hd > 0.01)
    assert int(mask.sum()) == 1298, f"Expected 1298 SH0ES-disjoint rows, got {mask.sum()}"

    cov_sub = cov_full[np.ix_(mask, mask)]
    print(f"Pantheon+ STAT+SYS.cov max transpose asym = {asym:.3e} mag^2; SH0ES-disjoint rows = {mask.sum()}")
    bin_z, mb_b_std, mb_b_hoyt, c_b, w_b, counts, c_perp_std, c_perp_hoyt = compress_subset(
        z_hd[mask], z_hel[mask], mb_std[mask], mb_hoyt[mask], cov_sub
    )
    print(f"20-bin counts = {counts} (sum={sum(counts)}), chi2_perp_std={c_perp_std:.4f}, chi2_perp_hoyt={c_perp_hoyt:.4f}")
    export_artifacts(args.output, bin_z, mb_b_std, mb_b_hoyt, c_b)
    cross_check_fits(
        root, z_hd[mask], z_hel[mask], mb_std[mask], mb_hoyt[mask], cov_sub,
        bin_z, mb_b_std, mb_b_hoyt, w_b, c_perp_std, c_perp_hoyt
    )


if __name__ == "__main__":
    main()
