"""Generate publication-grade vector PDF figures for the astro-ph.CO preprint.

Run from the repository root:
    uv run --with matplotlib --with numpy --with scipy paper/make_figures.py
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, Patch
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
from scipy.integrate import quad
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
FIGDIR = Path(__file__).resolve().parent / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

# Clean journal typography matching NewTX / Times serif
mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["STIXGeneral", "DejaVu Serif", "Times New Roman"],
    "mathtext.fontset": "stix",
    "font.size": 9.5,
    "axes.titlesize": 10,
    "axes.labelsize": 10,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "legend.fontsize": 7.8,
    "axes.linewidth": 0.85,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
    "xtick.major.size": 4.2,
    "ytick.major.size": 4.2,
    "xtick.minor.visible": True,
    "ytick.minor.visible": True,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.04,
})

# Colorblind-safe muted journal palette
NAVY = "#1b4f72"
CRIMSON = "#b03a2e"
TEAL = "#117864"
AMBER = "#b9770e"
SLATE = "#4d5656"


def load_json(rel: str):
    return json.loads((ROOT / rel).read_text())


def _early_physics():
    c_km, H100 = 299792.458, 100.0
    kB, hbar, c_si, G = 1.380649e-23, 1.054571817e-34, 299792458.0, 6.67430e-11
    Mpc = 3.0856775814913673e22
    H100_si = 100e3 / Mpc
    rho_crit_h2 = 3 * H100_si**2 / (8 * math.pi * G)
    a_rad = math.pi**2 * kB**4 / (15 * hbar**3 * c_si**3)
    omega_g = (a_rad * 2.7255**4 / c_si**2) / rho_crit_h2
    u_nu = omega_g * (7.0 / 8.0) * (4.0 / 11.0) ** (4.0 / 3.0)
    omega_r = omega_g + 3.046 * u_nu
    light = omega_r - u_nu
    omega_nu = 0.000644
    m_nu_1 = math.sqrt(u_nu**2 + omega_nu**2)

    def z_drag(b, bc):
        return (1.0 + 428.169 * b**0.256459 * bc**0.616388 + 925.56 * bc**0.751615) / bc**0.714129 + 0.10

    def z_star(b, bc):
        return (391.672 * bc**(-0.372296) + 937.422 * b**(-0.97966)) / (bc**(-0.0192951) * b**(-0.93681)) + bc**(-0.731631) + 1.14

    def rs(z, b, bc):
        val, _ = quad(lambda a: 1.0 / math.sqrt(3.0 * (1.0 + 0.75 * b / omega_g * a) * (omega_r + bc * a)), 0.0, 1.0 / (1.0 + z))
        return (c_km / H100) * val

    def dm(z, bc, h):
        om_L = h**2 - bc - light - m_nu_1
        val, _ = quad(lambda a: 1.0 / math.sqrt(light + math.sqrt(u_nu**2 + (omega_nu * a)**2) + bc * a + om_L * a**4), 1.0 / (1.0 + z), 1.0)
        return (c_km / H100) * val

    def dh(z, bc, h):
        om_L = h**2 - bc - light - m_nu_1
        a = 1.0 / (1.0 + z)
        H_a = H100 * math.sqrt(light + math.sqrt(u_nu**2 + (omega_nu * a)**2) + bc * a + om_L * a**4) / (a * a)
        return c_km / H_a

    return z_drag, z_star, rs, dm, dh


# =============================================================================
# Figure 1: Where the local and inverse distance ladders separate
# =============================================================================
def make_fig1():
    z_drag, z_star, rs_fn, dm_fn, dh_fn = _early_physics()

    # Load R22, early CMB, and DESI DR2 BAO
    r22_tab = load_json("data/r22.table.json")
    y_r22 = np.array([float(r["values"]["value"]) for r in r22_tab["rows"]])
    C_r22 = np.array([[float(x) for x in row] for row in load_json("data/r22.cov.json")["entries"]])
    iC_r22 = np.linalg.inv(C_r22)

    y_cmb = np.array([float(r["values"]["value"]) for r in load_json("data/cmb.table.json")["rows"]])
    C_cmb = np.array([[float(x) for x in row] for row in load_json("data/cmb.cov.json")["entries"]])
    iC_cmb = np.linalg.inv(C_cmb)

    bao_lines = [l.strip().split() for l in open(ROOT / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_mean.txt") if l.strip() and not l.startswith("#")]
    bao_z = [float(x[0]) for x in bao_lines]
    y_bao = np.array([float(x[1]) for x in bao_lines])
    bao_q = [x[2] for x in bao_lines]
    iC_bao = np.linalg.inv(np.loadtxt(ROOT / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_cov.txt"))

    def chi2_cmb_bao(p):
        H0, b, bc = p
        h = H0 / 100.0
        zs = z_star(b, bc)
        zd = z_drag(b, bc)
        th = rs_fn(zs, b, bc) / dm_fn(zs, bc, h)
        rd = rs_fn(zd, b, bc)
        rc = y_cmb - np.array([th, b, bc])
        pred_bao = []
        for zi, q in zip(bao_z, bao_q):
            dmv = dm_fn(zi, bc, h)
            dhv = dh_fn(zi, bc, h)
            if q == "DM_over_rs":
                pred_bao.append(dmv / rd)
            elif q == "DH_over_rs":
                pred_bao.append(dhv / rd)
            else:
                pred_bao.append((zi * dmv**2 * dhv) ** (1.0 / 3.0) / rd)
        rb = y_bao - np.array(pred_bao)
        return float(rc @ iC_cmb @ rc + rb @ iC_bao @ rb)

    # Profiled CMB + DESI DR2 best fit and Fisher covariance (nominal dz_d = dz_* = 0)
    bnds = [(60.0, 80.0), (0.018, 0.028), (0.11, 0.17)]
    res_inv = minimize(chi2_cmb_bao, [68.37, 0.0224, 0.140], method="L-BFGS-B", bounds=bnds)
    H0_inv, b_inv, bc_inv = [float(x) for x in res_inv.x]
    # Finite-difference Hessian for exact 1sigma H0 error
    eps = np.array([1e-3, 1e-6, 1e-5])
    H_mat = np.zeros((3, 3))
    f0 = res_inv.fun
    for i in range(3):
        ei = np.zeros(3); ei[i] = eps[i]
        H_mat[i, i] = (chi2_cmb_bao(res_inv.x + ei) - 2 * f0 + chi2_cmb_bao(res_inv.x - ei)) / (eps[i] ** 2)
        for j in range(i + 1, 3):
            ej = np.zeros(3); ej[j] = eps[j]
            val = (
                chi2_cmb_bao(res_inv.x + ei + ej)
                - chi2_cmb_bao(res_inv.x + ei - ej)
                - chi2_cmb_bao(res_inv.x - ei + ej)
                + chi2_cmb_bao(res_inv.x - ei - ej)
            ) / (4 * eps[i] * eps[j])
            H_mat[i, j] = H_mat[j, i] = val
    cov_inv = 2.0 * np.linalg.inv(H_mat)
    sig_H0_inv = math.sqrt(cov_inv[0, 0])

    # Joint CMB + DESI DR2 + full R22 best fit (profiling M_B analytically at each H0)
    ones2 = np.array([1.0, 1.0])
    def chi2_joint(p):
        H0, b, bc = p
        off = np.array([0.0, -5.0 * math.log10(H0)])
        d = y_r22 - off
        MB = float((ones2 @ iC_r22 @ d) / (ones2 @ iC_r22 @ ones2))
        rr = d - MB * ones2
        return chi2_cmb_bao(p) + float(rr @ iC_r22 @ rr)

    res_j = minimize(chi2_joint, [68.8, 0.0225, 0.139], method="L-BFGS-B", bounds=bnds)
    H0_j = float(res_j.x[0])
    d_j = y_r22 - np.array([0.0, -5.0 * math.log10(H0_j)])
    MB_j = float((ones2 @ iC_r22 @ d_j) / (ones2 @ iC_r22 @ ones2))
    print(f"Fig 1 dynamic fit: inv H0={H0_inv:.3f}+-{sig_H0_inv:.3f} (chi2={f0:.2f}), joint H0={H0_j:.3f}, MB={MB_j:.4f} (chi2={res_j.fun:.2f}, dchi2={res_j.fun - f0:.2f})")

    # Transform R22 (M_B, a_flow) -> (H0, M_B)
    v = np.array([1.0, -1.0])
    five_log_H0 = float(v @ y_r22)
    H0_shoes = 10.0 ** (five_log_H0 / 5.0)
    sig_5logH0 = math.sqrt(float(v @ C_r22 @ v))
    sig_H0_shoes = H0_shoes * math.log(10.0) / 5.0 * sig_5logH0
    MB_shoes = y_r22[0]
    sig_MB_shoes = math.sqrt(C_r22[0, 0])
    a_flow = y_r22[1]
    sig_aflow = math.sqrt(C_r22[1, 1])

    jac_scale = H0_shoes * math.log(10.0) / 5.0
    J = np.array([[jac_scale, -jac_scale], [1.0, 0.0]])
    C_H0_MB = J @ C_r22 @ J.T

    # Load rigorous 4-band floor & CMB ceiling from early_inverse_t1 receipt
    rec = load_json("receipts/early_inverse_t1/receipt.json")["body"]["findings"]
    ceil_val = float(Fraction(rec["cmb_angle_ceiling"]["measures"]["value.hi"]))
    band_keys = [
        "cmb_r22_exclusion_band_one",
        "cmb_r22_exclusion_band_two",
        "cmb_r22_exclusion_band_three",
        "cmb_r22_exclusion_band_four",
    ]
    band_floors = [float(Fraction(rec[k]["measures"]["value.lo"])) for k in band_keys]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.25), gridspec_kw={"wspace": 0.28})

    # --- Panel (a): (H0, M_B) calibration clash ---
    H_grid = np.linspace(64.0, 77.5, 300)
    MB_ridge = 5.0 * np.log10(H_grid) + a_flow
    ax1.fill_between(
        H_grid,
        MB_ridge - 2 * sig_aflow,
        MB_ridge + 2 * sig_aflow,
        color=AMBER,
        alpha=0.22,
        lw=0,
        label=r"SH0ES Hubble flow ($\pm 2\sigma$)",
    )
    ax1.plot(H_grid, MB_ridge, color=AMBER, lw=1.2, ls="-")

    ax1.axhspan(MB_shoes - sig_MB_shoes, MB_shoes + sig_MB_shoes, color=CRIMSON, alpha=0.14, lw=0)
    ax1.axhline(MB_shoes, color=CRIMSON, lw=1.0, ls="--", label=r"SH0ES $M_B$ ($\pm 1\sigma$)")

    ax1.axvspan(H0_inv - 2 * sig_H0_inv, H0_inv + 2 * sig_H0_inv, color=NAVY, alpha=0.10, lw=0)
    ax1.axvspan(H0_inv - sig_H0_inv, H0_inv + sig_H0_inv, color=NAVY, alpha=0.22, lw=0)
    ax1.axvline(H0_inv, color=NAVY, lw=1.2, label=r"CMB + DESI DR2 ($\pm 1, 2\sigma$)")

    eigvals, eigvecs = np.linalg.eigh(C_H0_MB)
    angle = math.degrees(math.atan2(eigvecs[1, 1], eigvecs[0, 1]))
    for scale, alpha, lw in [(math.sqrt(5.991), 0.18, 0.9), (math.sqrt(2.296), 0.38, 1.3)]:
        ell = Ellipse(
            (H0_shoes, MB_shoes),
            width=2 * scale * math.sqrt(eigvals[1]),
            height=2 * scale * math.sqrt(eigvals[0]),
            angle=angle,
            facecolor=CRIMSON,
            edgecolor=CRIMSON,
            alpha=alpha,
            lw=lw,
        )
        ax1.add_patch(ell)
    ax1.plot(H0_shoes, MB_shoes, "o", color=CRIMSON, ms=4.2, zorder=5)
    ax1.plot(H0_j, MB_j, "*", color=NAVY, ms=8.5, mec="white", mew=0.5, zorder=6, label="Joint best fit")

    MB_at_inv = 5.0 * math.log10(H0_inv) + a_flow
    ax1.annotate(
        "",
        xy=(67.3, MB_at_inv),
        xytext=(67.3, MB_shoes),
        arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.95),
    )
    ax1.text(67.08, 0.5 * (MB_at_inv + MB_shoes), r"$0.14\,\mathrm{mag}$", ha="right", va="center", fontsize=8.0, color=SLATE)

    ax1.set_xlim(64.2, 77.6)
    ax1.set_ylim(-19.48, -19.15)
    ax1.set_xlabel(r"$H_0\;[\mathrm{km\,s^{-1}\,Mpc^{-1}}]$")
    ax1.set_ylabel(r"$M_B\;[\mathrm{mag}]$")
    ax1.text(0.03, 0.94, "(a)", transform=ax1.transAxes, fontweight="bold", va="top")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, edgecolor="none", fontsize=7.4, handlelength=1.45)

    # --- Panel (b): Acoustic-angle floor vs CMB ceiling + zoomed inset ---
    mu_2 = y_cmb[1:]
    C_2 = C_cmb[1:, 1:]
    L_2 = np.linalg.cholesky(C_2)
    phis = np.linspace(0, 2 * math.pi, 36, endpoint=False)
    ring = np.array([mu_2 + 3.0 * (L_2 @ np.array([math.cos(p), math.sin(p)])) for p in phis])

    Hs = np.linspace(65.0, 75.5, 45)
    th_lo, th_hi, th_mid = [], [], []
    for H_val in Hs:
        h = H_val / 100.0
        zc = z_star(mu_2[0], mu_2[1])
        th_mid.append(100.0 * rs_fn(zc, mu_2[0], mu_2[1]) / dm_fn(zc, mu_2[1], h))
        vals = []
        for b_pt, bc_pt in ring:
            z0 = z_star(b_pt, bc_pt)
            vals.append(100.0 * rs_fn(z0 + 0.55, b_pt, bc_pt) / dm_fn(z0 + 0.55, bc_pt, h))
            vals.append(100.0 * rs_fn(z0 - 0.55, b_pt, bc_pt) / dm_fn(z0 - 0.55, bc_pt, h))
        th_lo.append(min(vals))
        th_hi.append(max(vals))

    th_obs = 100.0 * y_cmb[0]
    sig_th = 100.0 * math.sqrt(C_cmb[0, 0])
    ax2.axhspan(th_obs - 3 * sig_th, 100.0 * ceil_val, color=NAVY, alpha=0.10, lw=0)
    ax2.axhspan(th_obs - sig_th, th_obs + sig_th, color=NAVY, alpha=0.22, lw=0)
    ax2.axhline(100.0 * ceil_val, color=NAVY, lw=1.0, ls="--", label=r"CMB $\theta_*$ ($\pm 1, 3\sigma$)")

    ax2.axvspan(70.08, H0_shoes + 3 * sig_H0_shoes, color=CRIMSON, alpha=0.09, lw=0)
    ax2.axvspan(H0_shoes - sig_H0_shoes, H0_shoes + sig_H0_shoes, color=CRIMSON, alpha=0.20, lw=0)
    ax2.axvline(70.08, color=CRIMSON, lw=1.0, ls=":", label=r"SH0ES $H_0$ ($\pm 1, 3\sigma$)")

    ax2.fill_between(Hs, th_lo, th_hi, color=TEAL, alpha=0.26, lw=0, label=r"Flat $\Lambda$CDM (sampled $3\sigma$)")
    ax2.plot(Hs, th_mid, color=TEAL, lw=1.35)
    floor_min = 100.0 * min(band_floors)
    ax2.plot(70.08, floor_min, "s", color=TEAL, ms=4.5, zorder=6, label="4-band lower floor")

    # Zoomed inset showing the separation at H0 = 70.08 cleanly
    axin = inset_axes(ax2, width="36%", height="34%", loc="upper left", bbox_to_anchor=(0.17, -0.02, 0.82, 0.96), bbox_transform=ax2.transAxes)
    axin.axhspan(th_obs - 3 * sig_th, 100.0 * ceil_val, color=NAVY, alpha=0.14, lw=0)
    axin.axhline(100.0 * ceil_val, color=NAVY, lw=0.95, ls="--")
    axin.axvspan(70.08, 70.6, color=CRIMSON, alpha=0.12, lw=0)
    axin.axvline(70.08, color=CRIMSON, lw=0.95, ls=":")
    axin.plot(Hs, th_lo, color=TEAL, lw=1.0)
    axin.fill_between(Hs, th_lo, 1.045, color=TEAL, alpha=0.22, lw=0)
    axin.plot(70.08, floor_min, "s", color=TEAL, ms=3.8, zorder=6)
    axin.set_xlim(69.85, 70.35)
    axin.set_ylim(1.04160, 1.04220)
    axin.set_xticks([70.0, 70.2])
    axin.set_yticks([1.0418, 1.0421])
    axin.tick_params(labelsize=6.6, length=2.4)
    axin.minorticks_off()
    axin.text(70.09, 1.04165, "No overlap", fontsize=6.1, color=SLATE, va="bottom")

    ax2.set_xlim(65.2, 75.5)
    ax2.set_ylim(1.0355, 1.055)
    ax2.set_xlabel(r"$H_0\;[\mathrm{km\,s^{-1}\,Mpc^{-1}}]$")
    ax2.set_ylabel(r"$100\,\theta_*$")
    ax2.text(0.95, 0.95, "(b)", transform=ax2.transAxes, fontweight="bold", ha="right", va="top")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.94, edgecolor="none", fontsize=7.1, handlelength=1.4)

    fig.savefig(FIGDIR / "fig1_ladder_squeeze.pdf")
    plt.close(fig)
    print("Wrote fig1_ladder_squeeze.pdf")


# =============================================================================
# Figure 2: Same-host Cepheid, TRGB, and JAGB comparison anchored to NGC 4258
# =============================================================================
def make_fig2():
    paired = load_json("data/cchp_r24_paired.table.json")["rows"]
    jagb_rows = {r["label"]: r["values"] for r in load_json("data/f25_jagb.table.json")["rows"]}

    hosts = sorted(paired, key=lambda r: float(r["values"]["mu_trgb_f115w"]))
    labels = [r["label"].replace("N", "NGC ") if r["label"].startswith("N") else r["label"] for r in hosts]
    raw_labels = [r["label"] for r in hosts]
    y_pos = np.arange(len(labels))

    diff_ct = np.array([float(r["values"]["mu_ceph_r24_printed"]) - 0.001 - float(r["values"]["mu_trgb_f115w"]) for r in hosts])
    err_ct = np.array([math.hypot(float(r["values"]["sigma_ceph_h0dn_host"]), float(r["values"]["sigma_trgb_host"])) for r in hosts])
    in_jagb7 = np.array([int(r["values"]["in_jagb7"]) == 1 for r in hosts])

    C_d = np.diag(err_ct**2) + (2.0 * 0.025**2) * np.ones((len(hosts), len(hosts)))
    iC_d = np.linalg.inv(C_d)
    ones = np.ones(len(hosts))
    gls_mean = float((ones @ iC_d @ diff_ct) / (ones @ iC_d @ ones))
    gls_err = math.sqrt(1.0 / float(ones @ iC_d @ ones))
    chi2_zero = float(diff_ct @ iC_d @ diff_ct)
    print(f"Fig 2 check: GLS mean = {gls_mean:.5f} +- {gls_err:.5f}, chi2(0) = {chi2_zero:.5f}")

    j_idx, j_diff, j_err = [], [], []
    for i, lbl in enumerate(raw_labels):
        if lbl in jagb_rows:
            v = jagb_rows[lbl]
            j_idx.append(i)
            j_diff.append(float(v["mu_jagb_f115w"]) - float(v["mu_trgb_f115w"]))
            j_err.append(math.hypot(float(v["sigma_jagb_reported"]), float(v["sigma_trgb_host"])))

    fig, ax = plt.subplots(figsize=(7.0, 4.15))

    ax.axvspan(gls_mean - gls_err, gls_mean + gls_err, color=NAVY, alpha=0.14, lw=0)
    ax.axvline(gls_mean, color=NAVY, lw=1.15, ls="-", label=rf"GLS mean (${gls_mean:+.3f} \pm {gls_err:.3f}\,\mathrm{{mag}}$)")
    ax.axvline(0.0, color=SLATE, lw=0.9, ls=":")

    def d_fifth(xi, B=3.85):
        c_shift = 2.5 * (0.65 + B) * math.log10(1.0 + xi)
        f_rat = (1.0 - 0.04663 * (1.0 + xi) ** 8.389) / (1.0 - 0.04663)
        return -c_shift + 2.5 * math.log10(f_rat)

    # Exact 95% CL (Delta-chi2 = 4) and 95% CL GoF (chi2 = 18.31) lines
    d_95 = d_fifth(0.0236)
    d_gof = d_fifth(0.0388)
    ax.axvline(d_95, color=AMBER, lw=1.1, ls="-.", label=r"Fifth force 95% CL ($\Delta G/G_{\rm N} = 0.024$)")
    ax.axvline(d_gof, color=CRIMSON, lw=1.1, ls="--", label=rf"GoF $p=0.05$ limit ($\Delta G/G_{{\rm N}} = 0.039$)")

    for mask, mfc, lbl in [
        (in_jagb7, NAVY, "Cepheid $-$ TRGB (7 converged JAGB hosts)"),
        (~in_jagb7, "white", "Cepheid $-$ TRGB (other 3 hosts)"),
    ]:
        ax.errorbar(
            diff_ct[mask],
            y_pos[mask] + 0.10,
            xerr=err_ct[mask],
            fmt="o",
            color=NAVY,
            mfc=mfc,
            mec=NAVY,
            ms=5.0,
            elinewidth=1.05,
            capsize=2.3,
            label=lbl,
            zorder=4,
        )

    ax.errorbar(
        j_diff,
        np.array(j_idx) - 0.14,
        xerr=j_err,
        fmt="s",
        color=TEAL,
        mfc=TEAL,
        ms=4.2,
        elinewidth=0.95,
        capsize=2.0,
        alpha=0.9,
        label="JAGB $-$ TRGB (7 hosts)",
        zorder=3,
    )

    ax.set_yticks(y_pos)
    ax.set_yticklabels([f"{lbl}  ($\\mu_T={float(r['values']['mu_trgb_f115w']):.2f}$)" for lbl, r in zip(labels, hosts)])
    ax.invert_yaxis()
    ax.set_xlim(-0.34, 0.20)
    ax.set_xlabel(r"Host distance-modulus difference $\Delta\mu\;[\mathrm{mag}]$")
    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.48, 1.02),
        ncol=2,
        frameon=False,
        fontsize=8.0,
        columnspacing=1.2,
        handletextpad=0.5,
    )

    fig.savefig(FIGDIR / "fig2_local_ladder.pdf")
    plt.close(fig)
    print("Wrote fig2_local_ladder.pdf")


# =============================================================================
# Figure 3: H0DN 72 null-basis contrasts (6 nonzero hosts + all 72 ranked)
# =============================================================================
def _pretty_host(h: str) -> str:
    if h == "M1337":
        return "Mrk 1337"
    if h.startswith("N"):
        return "NGC " + h[1:]
    if h.startswith("U"):
        return "UGC " + h[1:]
    return h


def make_fig3():
    cat = load_json(".cache/h0dn/null_catalog.json")
    by_host: dict[str, dict[str, float]] = {}
    for entry in cat:
        by_host.setdefault(entry["host"], {})[entry["anchor"]] = float(entry["contrast_mag"])

    # Keep the 6 hosts with |contrast| >= 0.01 mag (the other 30 hosts are <= 0.003 mag rounding)
    big_hosts = sorted(
        [h for h, d in by_host.items() if max(abs(d["LMC"]), abs(d["MW"])) >= 0.01],
        key=lambda h: 0.5 * (by_host[h]["LMC"] + by_host[h]["MW"]),
        reverse=True,
    )
    mat = np.array([[by_host[h]["LMC"], by_host[h]["MW"]] for h in big_hosts])

    vmax = 0.16
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.65), gridspec_kw={"width_ratios": [1.05, 1.42], "wspace": 0.52})

    # Panel (a): Annotated 6 x 2 heatmap of the six hosts exceeding rounding
    im = ax1.imshow(mat, cmap="RdBu_r", vmin=-vmax, vmax=vmax, aspect="auto", interpolation="nearest")
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["LMC vs.\nNGC 4258", "MW vs.\nNGC 4258"], fontsize=8.1)
    ax1.set_yticks(np.arange(len(big_hosts)))
    ax1.set_yticklabels([_pretty_host(h) for h in big_hosts], fontsize=8.4)
    ax1.tick_params(top=False, right=False, which="both", length=2.0)
    ax1.minorticks_off()
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            val = mat[i, j]
            txt_col = "white" if abs(val) > 0.09 else "#1a1a1a"
            sign = "+" if val >= 0 else "\u2212"
            ax1.text(j, i, f"{sign}{abs(val):.3f}", ha="center", va="center", fontsize=8.3, color=txt_col, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax1, fraction=0.06, pad=0.05)
    cbar.set_label(r"Null-basis contrast [mag]", fontsize=8.3)
    cbar.ax.tick_params(labelsize=7.6)
    ax1.set_title("Six hosts above rounding", fontsize=9.0, pad=6)
    ax1.text(-0.28, 1.03, "(a)", transform=ax1.transAxes, fontweight="bold", va="bottom")

    # Panel (b): All 72 basis contrasts ranked, with +-0.003 mag rounding band
    entries_sorted = sorted(cat, key=lambda e: float(e["contrast_mag"]))
    vals = np.array([float(e["contrast_mag"]) for e in entries_sorted])
    anchors = [e["anchor"] for e in entries_sorted]
    idx = np.arange(len(vals))

    ax2.axvspan(-0.003, 0.003, color=SLATE, alpha=0.16, lw=0, label=r"3-decimal rounding ($\pm 0.003\,\mathrm{mag}$)")
    ax2.axvline(0.0, color=SLATE, lw=0.85, ls="--")
    for anc, col, mk in [("LMC", NAVY, "o"), ("MW", CRIMSON, "s")]:
        m = np.array([a == anc for a in anchors])
        ax2.hlines(idx[m], 0.0, vals[m], color=col, alpha=0.55, lw=0.9)
        ax2.scatter(vals[m], idx[m], color=col, marker=mk, s=15, label=f"{anc} vs. NGC 4258", zorder=4)

    label_specs = [
        ("N3147", "MW", 0.015, 72.5, "left", "NGC 3147 (+0.150, +0.151)"),
        ("M1337", "MW", 0.058, 56.5, "left", "Mrk 1337/MW (+0.128)"),
        ("N1015", "MW", 0.058, 49.0, "left", "NGC 1015/MW (+0.117)"),
        ("N1365", "LMC", 0.016, 4.5, "left", "NGC 1365/LMC (\u22120.051)"),
    ]
    for target_h, target_a, x_txt, y_txt, ha, txt in label_specs:
        for k, e in enumerate(entries_sorted):
            if e["host"] == target_h and e["anchor"] == target_a:
                ax2.annotate(
                    txt,
                    xy=(e["contrast_mag"], k),
                    xytext=(x_txt, y_txt),
                    fontsize=7.1,
                    ha=ha,
                    va="center",
                    color=SLATE,
                    arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.55, shrinkA=1, shrinkB=2),
                )

    ax2.set_xlim(-0.072, 0.195)
    ax2.set_ylim(-2.0, 76.5)
    ax2.set_xlabel(r"Discarded contrast $v^\top Y\;[\mathrm{mag}]$")
    ax2.set_ylabel("Basis rectangle rank (1 to 72)")
    ax2.set_title("All 72 basis rectangles", fontsize=9.0, pad=6)
    ax2.text(0.03, 0.96, "(b)", transform=ax2.transAxes, fontweight="bold", va="top")
    ax2.legend(loc="center right", bbox_to_anchor=(0.98, 0.34), frameon=True, framealpha=0.94, edgecolor="none", fontsize=7.1)

    fig.savefig(FIGDIR / "fig3_h0dn_nullspace.pdf")
    plt.close(fig)
    print("Wrote fig3_h0dn_nullspace.pdf")


# =============================================================================
# Figure 4: DES-Dovekie Hubble residual step vs CPL & Delta-chi2 comparison
# =============================================================================
def make_fig4():
    axes = load_json("data/dovekie_split_axes.json")["items"]
    means = load_json("data/dovekie_split_means.json")["rows"]
    cov = np.loadtxt(ROOT / "data/dovekie_split_cov.csv", delimiter=",")
    icov = np.linalg.inv(cov)

    z = np.array([float(it["coordinate"].split("=")[1]) for it in axes])
    mu = np.array([float(r["values"]["value"]) for r in means])
    is_leg = np.array([int(r["values"]["is_legacy"]) == 1 for r in means])
    sigma = np.sqrt(np.diag(cov))

    c_km = 299792.458

    def mu_shape(z_arr, om, w0=-1.0, wa=0.0):
        out = []
        for zi in z_arr:
            val, _ = quad(
                lambda zp: 1.0 / math.sqrt(om * (1 + zp) ** 3 + (1 - om) * (1 + zp) ** (3 * (1 + w0 + wa)) * math.exp(-3 * wa * zp / (1 + zp))),
                0.0,
                zi,
            )
            dl = (1 + zi) * (c_km / 70.0) * val
            out.append(5.0 * math.log10(dl) + 25.0)
        return np.array(out)

    bao_lines = [l.strip().split() for l in open(ROOT / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_mean.txt") if l.strip() and not l.startswith("#")]
    bao_z = [float(x[0]) for x in bao_lines]
    y_bao = np.array([float(x[1]) for x in bao_lines])
    bao_q = [x[2] for x in bao_lines]
    iC_bao = np.linalg.inv(np.loadtxt(ROOT / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_cov.txt"))

    def bao_chi2(om, w0=-1.0, wa=0.0):
        pred = []
        for zi, q in zip(bao_z, bao_q):
            ez = math.sqrt(om * (1 + zi) ** 3 + (1 - om) * (1 + zi) ** (3 * (1 + w0 + wa)) * math.exp(-3 * wa * zi / (1 + zi)))
            dm, _ = quad(lambda zp: 1.0 / math.sqrt(om * (1 + zp) ** 3 + (1 - om) * (1 + zp) ** (3 * (1 + w0 + wa)) * math.exp(-3 * wa * zp / (1 + zp))), 0.0, zi)
            dh = 1.0 / ez
            if q == "DM_over_rs":
                pred.append(dm)
            elif q == "DH_over_rs":
                pred.append(dh)
            else:
                pred.append((zi * dm**2 * dh) ** (1.0 / 3.0))
        p = np.array(pred)
        A = float((p @ iC_bao @ y_bao) / (p @ iC_bao @ p))
        r = y_bao - A * p
        return float(r @ iC_bao @ r)

    ones = np.ones_like(mu)
    leg_vec = is_leg.astype(float)

    def sn_prof_common(om, w0=-1.0, wa=0.0):
        m0 = mu_shape(z, om, w0, wa)
        d = mu - m0
        M = float((ones @ icov @ d) / (ones @ icov @ ones))
        r = d - M
        return float(r @ icov @ r), M

    def sn_prof_free(om, w0=-1.0, wa=0.0):
        m0 = mu_shape(z, om, w0, wa)
        d = mu - m0
        X = np.column_stack([ones, leg_vec])
        beta = np.linalg.solve(X.T @ icov @ X, X.T @ icov @ d)
        r = d - X @ beta
        return float(r @ icov @ r), float(beta[0]), float(beta[1])

    res_l0 = minimize(lambda x: sn_prof_common(x[0])[0] + bao_chi2(x[0]), [0.30], bounds=[(0.15, 0.5)])
    om_l0 = float(res_l0.x[0])
    _, M_l0 = sn_prof_common(om_l0)

    res_lf = minimize(lambda x: sn_prof_free(x[0])[0] + bao_chi2(x[0]), [0.30], bounds=[(0.15, 0.5)])
    om_lf = float(res_lf.x[0])
    _, M_lf, dM_lf = sn_prof_free(om_lf)

    res_c0 = minimize(lambda x: sn_prof_common(x[0], x[1], x[2])[0] + bao_chi2(x[0], x[1], x[2]), [0.30, -0.84, -0.57], method="Nelder-Mead")
    om_c0, w0_c0, wa_c0 = [float(v) for v in res_c0.x]
    _, M_c0 = sn_prof_common(om_c0, w0_c0, wa_c0)

    mu_ref = mu_shape(z, om_l0) + M_l0
    resid = mu - mu_ref

    z_plot = np.geomspace(0.022, 1.15, 220)
    ref_plot = mu_shape(z_plot, om_l0) + M_l0
    cpl_curve = (mu_shape(z_plot, om_c0, w0_c0, wa_c0) + M_c0) - ref_plot
    step_des = (mu_shape(z_plot, om_lf) + M_lf) - ref_plot
    step_leg = step_des + dM_lf

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.3, 3.55), gridspec_kw={"width_ratios": [1.35, 1.0], "wspace": 0.56})

    # --- Panel (a): DES-Dovekie Hubble residual step vs CPL ---
    ax1.axvspan(0.073, 0.087, color=SLATE, alpha=0.14, lw=0)
    ax1.text(0.080, 0.126, "Survey\noverlap", ha="center", va="top", fontsize=7.2, color=SLATE)
    ax1.axhline(0.0, color=SLATE, lw=0.85, ls=":")

    m_lo = z_plot <= 0.080
    m_hi = z_plot >= 0.080
    ax1.plot(z_plot[m_lo], step_leg[m_lo], color=CRIMSON, lw=1.45, ls="--", label=rf"$\Lambda$CDM + $\Delta M_{{\rm legacy}}$ (${dM_lf:+.3f}\,\mathrm{{mag}}$)")
    ax1.plot(z_plot[m_hi], step_des[m_hi], color=CRIMSON, lw=1.45, ls="--")
    ax1.plot([0.080, 0.080], [step_leg[m_lo][-1], step_des[m_hi][0]], color=CRIMSON, lw=1.0, ls=":")

    ax1.plot(z_plot, cpl_curve, color=NAVY, lw=1.5, ls="-", label=rf"$w_0 w_a$ common ($w_0={w0_c0:.2f},\,w_a={wa_c0:.2f}$)")

    ax1.errorbar(z[is_leg], resid[is_leg], yerr=sigma[is_leg], fmt="s", color=CRIMSON, ms=4.5, elinewidth=1.0, capsize=2.0, label="Low-$z$ legacy (6 bins, 197 SNe)", zorder=5)
    ax1.errorbar(z[~is_leg], resid[~is_leg], yerr=sigma[~is_leg], fmt="o", color=NAVY, ms=4.2, elinewidth=0.95, capsize=2.0, label="DES-5YR (16 bins, 1,623 SNe)", zorder=5)

    ax1.set_xscale("log")
    ax1.set_xlim(0.022, 1.15)
    ax1.set_ylim(-0.128, 0.138)
    ax1.set_xlabel(r"Redshift $z$")
    ax1.set_ylabel(r"$\mu - \mu_{\Lambda\mathrm{CDM}}\;[\mathrm{mag}]$")
    ax1.text(0.03, 0.94, "(a)", transform=ax1.transAxes, fontweight="bold", va="top")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="none", fontsize=7.0, handlelength=1.45)

    # --- Panel (b): Paired CPL improvement I = chi2_LCDM - chi2_CPL ---
    row_labels = [
        "Dovekie\n(22 bins)",
        "Dovekie\n(all 1,820)",
        "Dovekie\n(1,738, $\\sigma_\\mu < 1$)",
        "Pantheon+ std\n(20 bins)",
        "Pantheon+ Hoyt\n(20 bins)",
    ]
    I_common = [7.45, 7.16, 7.16, 5.47, 7.57]
    I_free = [0.41, 0.40, 0.40, None, None]
    y_rows = np.arange(len(row_labels))

    ax2.axvline(0.0, color=SLATE, lw=0.8, ls=":")
    ax2.axhline(2.5, color=SLATE, lw=0.65, ls="--", alpha=0.5)

    for i, (ic, ifr) in enumerate(zip(I_common, I_free)):
        if ifr is not None:
            ax2.annotate(
                "",
                xy=(ifr + 0.20, i),
                xytext=(ic - 0.20, i),
                arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.0),
            )
            ax2.plot(ifr, i, "s", color=CRIMSON, ms=5.8, zorder=5, label=r"Free $\Delta M_{\rm legacy}$" if i == 0 else None)
            ax2.text(ifr + 0.22, i + 0.29, f"{ifr:.2f}", fontsize=7.6, color=CRIMSON, ha="left", va="bottom")
        ax2.plot(ic, i, "o", color=NAVY, ms=5.8, zorder=5, label="Common intercept" if i == 0 else None)
        ax2.text(ic + 0.25, i, f"{ic:.2f}", fontsize=7.6, color=NAVY, ha="left", va="center")

    ax2.set_yticks(y_rows)
    ax2.set_yticklabels(row_labels, fontsize=7.7)
    ax2.invert_yaxis()
    ax2.set_xlim(-0.35, 9.6)
    ax2.set_ylim(4.65, -0.82)
    ax2.set_xlabel(r"CPL fit gain $\chi^2_{\Lambda\mathrm{CDM}} - \chi^2_{w_0 w_a}$")
    ax2.text(0.10, 0.96, "(b)", transform=ax2.transAxes, fontweight="bold", va="top")
    ax2.legend(
        loc="lower center",
        bbox_to_anchor=(0.48, 1.02),
        ncol=2,
        frameon=False,
        fontsize=7.4,
        columnspacing=0.9,
        handletextpad=0.35,
    )

    fig.savefig(FIGDIR / "fig4_dovekie_cpl.pdf")
    plt.close(fig)
    print("Wrote fig4_dovekie_cpl.pdf")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
