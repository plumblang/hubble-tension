"""Quantitative cross-checks for Timescape cosmology and nonlinear GR Lambda-LTB voids.

1. Timescape tracker (Wiltshire 2009; research/06 §§1-2):
   - Certifies bracketed root x(z) of P(x; F, z) = 0 and Wiltshire Eq. 41 vs quadrature.
   - Reproduces conditional DESI DR2 13-row BAO screening (global min F, H0*r_d, chi2).
   - Evaluates Timescape vs flat LCDM on the 20-bin SH0ES-disjoint Pantheon+ (standard
     and Hoyt low-z bias fix), 22-bin DES-Dovekie (common & free delta_M_legacy), and
     15-row correlated Moresco cosmic chronometers.

2. Nonlinear GR Lambda-LTB ray solver (Camarena et al. 2022 Eqs. 2-13; research/06 §3.2):
   - Flat LCDM exterior (H_bg = 67.4 km/s/Mpc, Om_bg = 0.315, Ol_bg = 0.685), common
     bang time t_B(r) = 0, compact C^inf curvature profile k(r) = k_c * P_3(r / r_B)
     with P_3(x) = 1 - exp(-(1-x)^3 / x) on 0 < x < 1.
   - Verifies central regularity, no shell crossing (R' > 0), exact null limit to flat
     LCDM, linear vs nonlinear central Hubble-rate shift, and exact SN Ia residuals
     against Pantheon+ SH0ES-disjoint and DES-Dovekie.
"""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import brentq, minimize

C_KM_S = 299792.458
# 1 / (1 km/s/Mpc) in Gyr: 3.0856775814913673e19 km / (365.25 * 86400 * 1e9 s)
KM_S_MPC_TO_GYR_INV = 977.7922216807891
XG, WG = np.polynomial.legendre.leggauss(32)
TG = 0.5 * (XG + 1.0)
WT = 0.5 * WG


# ---------------------------------------------------------------------------
# 1. Timescape tracker
# ---------------------------------------------------------------------------
def ts_s(x, f0):
    return 1.0 - f0 + f0 * x ** 3


def ts_f(x, f0):
    return f0 * x ** 3 / ts_s(x, f0)


def ts_n(f):
    return 4.0 * f ** 2 + f + 4.0


def ts_z_of_x(x, f0):
    s = ts_s(x, f0)
    return (2.0 * (1.0 - f0) + 3.0 * f0 * x ** 3) / ((2.0 + f0) * x ** 2 * s ** (4.0 / 3.0)) - 1.0


def ts_x_of_z(z, f0):
    if z <= 0.0:
        return 1.0
    return brentq(lambda x: ts_z_of_x(x, f0) - z, 1e-6, 1.0, xtol=1e-14, rtol=1e-14)


def ts_da_shape_closed(x, f0):
    k = (2.0 * (1.0 - f0) / (3.0 * f0)) ** (1.0 / 3.0)

    def prim(u):
        return (
            2.0 * u
            + (k / 6.0) * np.log((u + k) ** 2 / (u ** 2 - k * u + k ** 2))
            + (k / np.sqrt(3.0)) * np.arctan((2.0 * u - k) / (np.sqrt(3.0) * k))
        )

    return x ** 2 * (prim(1.0) - prim(x))


def ts_da_shape_quad(x, f0):
    u = x + (1.0 - x) * TG
    return x ** 2 * (1.0 - x) * float(np.sum(WT * 6.0 / (2.0 + ts_f(u, f0))))


def ts_observables(z_arr, f0, h0):
    t0 = ts_n(f0) / (6.0 * h0)  # in (km/s/Mpc)^{-1}
    xs = np.array([ts_x_of_z(float(z), f0) for z in z_arr])
    da_shape = np.array([ts_da_shape_closed(float(x), f0) for x in xs])
    da = C_KM_S * t0 * da_shape  # Mpc
    dm = (1.0 + z_arr) * da
    dl = (1.0 + z_arr) ** 2 * da
    hz = h0 * ts_n(ts_f(xs, f0)) / (xs ** 3 * ts_n(f0))
    return xs, da, dm, dl, hz


def ts_wall_age_gyr(f0, h0):
    t0 = ts_n(f0) / (6.0 * h0) * KM_S_MPC_TO_GYR_INV
    b_rat = 2.0 * (1.0 - f0) / (3.0 * f0)
    return t0 * (2.0 + b_rat * np.log(1.0 + 1.0 / b_rat)) / 3.0


def lcdm_mu(z_arr, om, h0=70.0):
    u = z_arr[:, None] * TG[None, :]
    e_z = np.sqrt(om * (1.0 + u) ** 3 + (1.0 - om))
    chi = z_arr * np.sum(WT[None, :] / e_z, axis=1)
    dl = (C_KM_S / h0) * (1.0 + z_arr) * chi
    return 5.0 * np.log10(dl) + 25.0


def sn_chi2_prof(y_obs, w_mat, mu_th, leg_mask=None):
    r = y_obs - mu_th
    if leg_mask is None:
        ones = np.ones_like(r)
        m0 = float(ones @ (w_mat @ r)) / float(ones @ (w_mat @ ones))
        rr = r - m0 * ones
        return float(rr @ (w_mat @ rr)), m0, 0.0
    x = np.column_stack([np.ones_like(r), leg_mask.astype(float)])
    wx = w_mat @ x
    th = np.linalg.solve(x.T @ wx, wx.T @ r)
    rr = r - x @ th
    return float(rr @ (w_mat @ rr)), float(th[0]), float(th[1])


def run_timescape_checks(root: Path):
    print("=" * 72)
    print("1. TIMESCAPE TRACKER QUANTITATIVE CROSS-CHECKS")
    print("=" * 72)
    # Verify Eq. 41 vs Gauss-Legendre quadrature and polynomial root accuracy
    max_q_err = max(abs(ts_da_shape_closed(x, 0.695) - ts_da_shape_quad(x, 0.695)) for x in [0.4, 0.6, 0.8, 0.95])
    x_test = ts_x_of_z(1.0, 0.737)
    p_res = abs((1.0 + 1.0) ** 3 * (2.0 + 0.737) ** 3 * x_test ** 6 * ts_s(x_test, 0.737) ** 4 - (2.0 * (1.0 - 0.737) + 3.0 * 0.737 * x_test ** 3) ** 3)
    print(f"Eq. 41 vs 32-pt GL quadrature max diff: {max_q_err:.3e}; P(x(z=1); F=0.737) residual: {p_res:.3e}")

    # 1a. Conditional DESI DR2 13-row BAO screening
    bao_mean = np.loadtxt(root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_mean.txt", usecols=(0, 1), dtype=object)
    bao_types = np.loadtxt(root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_mean.txt", usecols=(2,), dtype=str)
    bao_z = bao_mean[:, 0].astype(float)
    bao_y = bao_mean[:, 1].astype(float)
    c_bao = cho_factor(np.loadtxt(root / ".cache/upstream/desi_gaussian_bao_ALL_GCcomb_cov.txt"))

    def ts_bao_prof(f0):
        _, _, dm, _, hz = ts_observables(bao_z, f0, 70.0)
        # g = (H0 / c) * D_i is scale-free!
        g_dm = (70.0 / C_KM_S) * dm
        g_dh = 70.0 / hz
        g_dv = (bao_z * g_dm ** 2 * g_dh) ** (1.0 / 3.0)
        g = np.where(bao_types == "DM_over_rs", g_dm, np.where(bao_types == "DH_over_rs", g_dh, g_dv))
        a_hat = float(g @ cho_solve(c_bao, bao_y)) / float(g @ cho_solve(c_bao, g))
        diff = bao_y - a_hat * g
        return float(diff @ cho_solve(c_bao, diff)), C_KM_S / a_hat

    c_737, hrd_737 = ts_bao_prof(0.737)
    c_695, hrd_695 = ts_bao_prof(0.695)
    r_bao = minimize(lambda p: ts_bao_prof(float(p[0]))[0], [0.68], bounds=[(0.1, 0.92)], method="L-BFGS-B")
    f_bao_best = float(r_bao.x[0])
    c_bao_best, hrd_best = ts_bao_prof(f_bao_best)
    print(f"\nDESI DR2 BAO conditional screening (13 rows; flat LCDM min chi2 = 10.27):")
    print(f"  F = 0.737 (profiled H0*r_d = {hrd_737:.2f} km/s): chi2 = {c_737:.4f}")
    print(f"  F = 0.695 (profiled H0*r_d = {hrd_695:.2f} km/s): chi2 = {c_695:.4f}")
    print(f"  Global min F = {f_bao_best:.5f}, H0*r_d = {hrd_best:.2f} km/s: chi2 = {c_bao_best:.4f} (dchi2 vs LCDM = {c_bao_best - 10.2740:+.4f})")

    # 1b. Pantheon+ SH0ES-disjoint 20-bin (standard & Hoyt)
    pp_axes = json.loads((root / "data/pantheon_disjoint_axes.json").read_text())["items"]
    pp_means = json.loads((root / "data/pantheon_disjoint_means.json").read_text())["rows"]
    pp_z = np.array([float(it["coordinate"].split("=")[1]) for it in pp_axes])
    pp_std = np.array([float(r["values"]["value"]) for r in pp_means])
    pp_hoyt = np.array([float(r["values"]["hoyt_value"]) for r in pp_means])
    pp_cov = np.loadtxt(root / "data/pantheon_disjoint_cov.csv", delimiter=",")
    pp_w = cho_solve(cho_factor(pp_cov), np.eye(len(pp_z)))

    print("\nPantheon+ SH0ES-disjoint 20-bin SN shape (Timescape vs flat LCDM):")
    for tag, y_vec in [("Standard", pp_std), ("HoytFixLowZ", pp_hoyt)]:
        rl = minimize(lambda p: sn_chi2_prof(y_vec, pp_w, lcdm_mu(pp_z, float(p[0])))[0], [0.33], bounds=[(0.05, 0.9)])
        cl, ml, _ = sn_chi2_prof(y_vec, pp_w, lcdm_mu(pp_z, float(rl.x[0])))
        rt = minimize(lambda p: sn_chi2_prof(y_vec, pp_w, 5.0 * np.log10(ts_observables(pp_z, float(p[0]), 70.0)[3]) + 25.0)[0], [0.73], bounds=[(0.1, 0.95)])
        ct, mt, _ = sn_chi2_prof(y_vec, pp_w, 5.0 * np.log10(ts_observables(pp_z, float(rt.x[0]), 70.0)[3]) + 25.0)
        print(f"  {tag:12s}: LCDM Om={rl.x[0]:.5f} chi2={cl:.4f} | Timescape F={rt.x[0]:.5f} chi2={ct:.4f} (dchi2 TS-LCDM = {ct - cl:+.4f})")

    # 1c. DES-Dovekie 22-bin (common & free delta_M_legacy)
    dv_axes = json.loads((root / "data/dovekie_split_axes.json").read_text())["items"]
    dv_means = json.loads((root / "data/dovekie_split_means.json").read_text())["rows"]
    dv_z = np.array([float(it["coordinate"].split("=")[1]) for it in dv_axes])
    dv_y = np.array([float(r["values"]["value"]) for r in dv_means])
    dv_leg = np.array([int(r["values"]["is_legacy"]) == 1 for r in dv_means])
    dv_cov = np.loadtxt(root / "data/dovekie_split_cov.csv", delimiter=",")
    dv_w = cho_solve(cho_factor(dv_cov), np.eye(len(dv_z)))

    print("\nDES-Dovekie 22-bin SN shape (Timescape vs flat LCDM):")
    for tag, lm in [("Common intercept", None), ("Free delta_M_leg", dv_leg)]:
        rl = minimize(lambda p: sn_chi2_prof(dv_y, dv_w, lcdm_mu(dv_z, float(p[0])), lm)[0], [0.33], bounds=[(0.05, 0.9)])
        cl, _, dml = sn_chi2_prof(dv_y, dv_w, lcdm_mu(dv_z, float(rl.x[0])), lm)
        rt = minimize(lambda p: sn_chi2_prof(dv_y, dv_w, 5.0 * np.log10(ts_observables(dv_z, float(p[0]), 70.0)[3]) + 25.0, lm)[0], [0.73], bounds=[(0.1, 0.95)])
        ct, _, dmt = sn_chi2_prof(dv_y, dv_w, 5.0 * np.log10(ts_observables(dv_z, float(rt.x[0]), 70.0)[3]) + 25.0, lm)
        print(f"  {tag:16s}: LCDM Om={rl.x[0]:.5f} dM={dml:+.5f} chi2={cl:.4f} | TS F={rt.x[0]:.5f} dM={dmt:+.5f} chi2={ct:.4f} (dchi2 TS-LCDM = {ct - cl:+.4f})")

    # 1d. Moresco 15-row correlated cosmic chronometers
    cc_axes = json.loads((root / "data/cc_moresco15_axes.json").read_text())["items"]
    cc_means = json.loads((root / "data/cc_moresco15_means.json").read_text())["rows"]
    cc_cov_doc = json.loads((root / "data/cc_moresco15_cov.json").read_text())
    cc_z = np.array([float(it["coordinate"].split("=")[1]) for it in cc_axes])
    from fractions import Fraction
    cc_h = np.array([float(Fraction(r["values"]["value"])) for r in cc_means])
    cc_cov = np.array([[float(Fraction(x)) for x in row] for row in cc_cov_doc["entries"]])
    c_cc = cho_factor(cc_cov)
    for f0, h0 in [(0.695, 61.7), (0.737, 61.7), (0.737, 73.04)]:
        hz = ts_observables(cc_z, f0, h0)[4]
        diff = cc_h - hz
        c2 = float(diff @ cho_solve(c_cc, diff))
        print(f"  Moresco 15-row CC at F={f0}, H0={h0}: chi2 = {c2:.4f}, wall_age = {ts_wall_age_gyr(f0, h0):.4f} Gyr")


# ---------------------------------------------------------------------------
# 2. Nonlinear GR Lambda-LTB ray solver (Camarena+22 Eqs. 2-13)
# ---------------------------------------------------------------------------
def p3_profile(x):
    if x <= 0.0:
        return 1.0
    if x >= 1.0:
        return 0.0
    return 1.0 - np.exp(-((1.0 - x) ** 3) / x)


def p3_deriv(x):
    if x <= 1e-9 or x >= 1.0 - 1e-9:
        return 0.0
    # d/dx [-(1-x)^3 / x] = [3x(1-x)^2 + (1-x)^3] / x^2 = (1-x)^2 (1 + 2x) / x^2
    val = ((1.0 - x) ** 3) / x
    if val > 700.0:
        return 0.0
    return -np.exp(-val) * ((1.0 - x) ** 2 * (1.0 + 2.0 * x)) / (x ** 2)


def solve_ltb_shell_a(t, om_bg, ol_bg, k_val):
    """Solve (da/dT)^2 = om_bg / a - k_val + ol_bg * a^2 with T = H_bg * t, a(0) = 0.

    Returns (a, da/dT) where T is dimensionless time H_bg * t.
    """
    # Compute t(a) = integral_0^a da' / sqrt(om_bg / a' - k_val + ol_bg * a'^2)
    # Substitution a' = u^2 removes the 1/sqrt(a') singularity at u = 0:
    # t(a) = 2 * integral_0^{sqrt(a)} u^2 du / sqrt(om_bg - k_val * u^2 + ol_bg * u^6)
    def t_of_a(a_val):
        s = np.sqrt(a_val)
        u = s * TG
        denom = np.sqrt(np.maximum(1e-30, om_bg - k_val * u ** 2 + ol_bg * u ** 6))
        return 2.0 * s * float(np.sum(WT * (u ** 2) / denom))

    a_hi = 1.5
    while t_of_a(a_hi) < t:
        a_hi *= 1.5
    a_val = brentq(lambda a: t_of_a(a) - t, 1e-10, a_hi, xtol=1e-13, rtol=1e-13)
    adot = np.sqrt(om_bg / a_val - k_val + ol_bg * a_val ** 2)
    return a_val, adot


def solve_ltb_ray(k_c, r_b_mpc, h_bg=67.4, om_bg=0.315, z_max=1.2):
    """Integrate the exact past radial null geodesic for a matched Camarena+22 Lambda-LTB void.

    Coordinates: r in Mpc (with a_bg(t_0) = 1), dimensionless time T = H_bg * t.
    E(r) = -0.5 * (H_bg / c)^2 * k(r) * r^2, R(T, r) = r * a(T, r).
    """
    ol_bg = 1.0 - om_bg
    # Background age T0 = H_bg * t0 such that a_bg(T0) = 1
    u = TG
    t0 = 2.0 * float(np.sum(WT * (u ** 2) / np.sqrt(om_bg + ol_bg * u ** 6)))
    h_over_c = h_bg / C_KM_S  # Mpc^{-1}

    def k_of_r(r):
        return k_c * p3_profile(r / r_b_mpc)

    def dk_dr(r):
        return (k_c / r_b_mpc) * p3_deriv(r / r_b_mpc)

    def shell_derivs(T, r):
        kv = k_of_r(r)
        dk = dk_dr(r)
        a, adot = solve_ltb_shell_a(T, om_bg, ol_bg, kv)
        # Analytic da/dk at fixed T via implicit differentiation of T(a, k) = const:
        # dT/da * da/dk + dT/dk = 0  =>  da/dk = -(dT/dk) / (dT/da) = -adot * (dT/dk)
        # where dT/dk = 2 * integral_0^{sqrt(a)} u^4 / (2 * (om_bg - k u^2 + ol_bg u^6)^{3/2}) du
        s = np.sqrt(a)
        uu = s * TG
        rad = np.maximum(1e-30, om_bg - kv * uu ** 2 + ol_bg * uu ** 6)
        dt_dk = s * float(np.sum(WT * (uu ** 4) / (rad ** 1.5)))
        da_dk = -adot * dt_dk
        # From adot^2 = om_bg/a - k + ol_bg * a^2:
        # 2 * adot * d(adot)/dk = (-om_bg/a^2 + 2*ol_bg*a) * da_dk - 1
        dadot_dk = ((-om_bg / (a ** 2) + 2.0 * ol_bg * a) * da_dk - 1.0) / (2.0 * adot)

        r_phys = r * a
        r_prime = a + r * da_dk * dk
        rdot_prime = adot + r * dadot_dk * dk  # in units of H_bg
        two_e = -((h_over_c * r) ** 2) * kv
        return a, adot, r_phys, r_prime, rdot_prime, two_e

    # Central values at T = T0, r = 0
    a_c0, adot_c0 = solve_ltb_shell_a(t0, om_bg, ol_bg, k_c)
    # Central density contrast: rho_m(0) / rho_bg = 1 / a_c0^3 => delta_c = a_c0^{-3} - 1
    delta_c = a_c0 ** (-3) - 1.0
    h_core = h_bg * (adot_c0 / a_c0)

    def rhs(r, y):
        T, z = y
        if T <= 1e-4:
            return [0.0, 0.0]
        _, _, _, r_prime, rdot_prime, two_e = shell_derivs(T, r)
        sq = np.sqrt(1.0 + two_e)
        dT_dr = -h_over_c * r_prime / sq
        dz_dr = (1.0 + z) * h_over_c * rdot_prime / sq
        return [dT_dr, dz_dr]

    def stop_z(r, y):
        return y[1] - z_max

    stop_z.terminal = True
    stop_z.direction = 1

    sol = solve_ivp(rhs, (0.0, 6000.0), [t0, 0.0], events=stop_z, rtol=1e-9, atol=1e-11, max_step=15.0)
    rs = sol.t
    Ts = sol.y[0]
    zs = sol.y[1]
    da_list = []
    hpar_list = []
    rprime_min = float("inf")
    twoe_min = float("inf")
    for r, T in zip(rs, Ts):
        _, _, r_phys, r_prime, rdot_prime, two_e = shell_derivs(float(T), float(r))
        da_list.append(r_phys)
        hpar_list.append(h_bg * rdot_prime / r_prime)
        rprime_min = min(rprime_min, r_prime)
        twoe_min = min(twoe_min, two_e)
    da = np.array(da_list)
    dl = (1.0 + zs) ** 2 * da
    hpar = np.array(hpar_list)
    return dict(
        k_c=k_c,
        r_b=r_b_mpc,
        delta_c=delta_c,
        h_core=h_core,
        rprime_min=rprime_min,
        one_plus_2e_min=1.0 + twoe_min,
        r=rs,
        z=zs,
        da=da,
        dl=dl,
        hpar=hpar,
    )


def run_ltb_checks(root: Path):
    print("\n" + "=" * 72)
    print("2. NONLINEAR GR LAMBDA-LTB MATCHED RAY SOLVER (CAMARENA+22 P3)")
    print("=" * 72)
    h_bg, om_bg = 67.4, 0.315
    # 2a. Null test: k_c = 0 must recover exact flat LCDM
    null_ray = solve_ltb_ray(0.0, 300.0, h_bg=h_bg, om_bg=om_bg, z_max=1.1)
    mask = null_ray["z"] > 0.01
    mu_ltb_null = 5.0 * np.log10(null_ray["dl"][mask]) + 25.0
    mu_flrw_null = lcdm_mu(null_ray["z"][mask], om_bg, h0=h_bg)
    null_err = float(np.max(np.abs(mu_ltb_null - mu_flrw_null)))
    print(f"Null test (k_c = 0): H_core = {null_ray['h_core']:.6f}, max |mu_LTB - mu_LCDM| = {null_err:.3e} mag")

    # Find exact k_c for (a) delta_c = -0.30 and (b) H_core = 73.04 km/s/Mpc
    def hcore_of_kc(kc):
        u = TG
        t0 = 2.0 * float(np.sum(WT * (u ** 2) / np.sqrt(om_bg + (1.0 - om_bg) * u ** 6)))
        a, adot = solve_ltb_shell_a(t0, om_bg, 1.0 - om_bg, kc)
        return h_bg * (adot / a), a ** (-3) - 1.0

    kc_d30 = brentq(lambda k: hcore_of_kc(k)[1] - (-0.30), -1.5, 0.0)
    kc_7304 = brentq(lambda k: hcore_of_kc(k)[0] - 73.04, -2.5, 0.0)

    # Load Pantheon+ SH0ES-disjoint 20-bin & DES-Dovekie 22-bin for quantitative SN residuals
    pp_axes = json.loads((root / "data/pantheon_disjoint_axes.json").read_text())["items"]
    pp_means = json.loads((root / "data/pantheon_disjoint_means.json").read_text())["rows"]
    pp_z = np.array([float(it["coordinate"].split("=")[1]) for it in pp_axes])
    pp_y = np.array([float(r["values"]["value"]) for r in pp_means])
    pp_cov = np.loadtxt(root / "data/pantheon_disjoint_cov.csv", delimiter=",")
    pp_w = cho_solve(cho_factor(pp_cov), np.eye(len(pp_z)))
    # Restrict Pantheon+ to z <= 1.15 for ray interpolation (18 of 20 bins) or integrate to z=2.3!
    # Integrate to z_max = 2.35 so ALL 20 Pantheon+ bins and ALL 22 Dovekie bins are covered!
    dv_axes = json.loads((root / "data/dovekie_split_axes.json").read_text())["items"]
    dv_means = json.loads((root / "data/dovekie_split_means.json").read_text())["rows"]
    dv_z = np.array([float(it["coordinate"].split("=")[1]) for it in dv_axes])
    dv_y = np.array([float(r["values"]["value"]) for r in dv_means])
    dv_cov = np.loadtxt(root / "data/dovekie_split_cov.csv", delimiter=",")
    dv_w = cho_solve(cho_factor(dv_cov), np.eye(len(dv_z)))

    c2_pp_bg, _, _ = sn_chi2_prof(pp_y, pp_w, lcdm_mu(pp_z, om_bg, h0=h_bg))
    c2_dv_bg, _, _ = sn_chi2_prof(dv_y, dv_w, lcdm_mu(dv_z, om_bg, h0=h_bg))
    print(f"Flat LCDM reference (H0=67.4, Om=0.315): Pantheon+20 chi2={c2_pp_bg:.4f}, Dovekie22 chi2={c2_dv_bg:.4f}")

    for label, kc, rb in [
        ("Moderate void (delta_c = -0.30, r_B = 300 Mpc)", kc_d30, 300.0),
        ("SH0ES-rate void (H_core = 73.04, r_B = 300 Mpc)", kc_7304, 300.0),
        ("Wide SH0ES void (H_core = 73.04, r_B = 450 Mpc)", kc_7304, 450.0),
    ]:
        ray = solve_ltb_ray(kc, rb, h_bg=h_bg, om_bg=om_bg, z_max=2.35)
        dl_pp = np.interp(pp_z, ray["z"], ray["dl"])
        mu_pp = 5.0 * np.log10(dl_pp) + 25.0
        dl_dv = np.interp(dv_z, ray["z"], ray["dl"])
        mu_dv = 5.0 * np.log10(dl_dv) + 25.0
        c2_pp, _, _ = sn_chi2_prof(pp_y, pp_w, mu_pp)
        c2_dv, _, _ = sn_chi2_prof(dv_y, dv_w, mu_dv)
        # Check residual step between z=0.02 and z=0.15 relative to flat LCDM background
        z_probe = np.array([0.02, 0.05, 0.10, 0.15, 0.50])
        mu_probe = 5.0 * np.log10(np.interp(z_probe, ray["z"], ray["dl"])) + 25.0
        dmu_probe = mu_probe - lcdm_mu(z_probe, om_bg, h0=h_bg)
        print(f"\n[{label}]")
        print(f"  k_c = {kc:.6f}, delta_c = {ray['delta_c']:.5f}, H_core = {ray['h_core']:.4f} km/s/Mpc (+{100*(ray['h_core']/h_bg-1):.2f}%)")
        print(f"  Regularity: min(R') = {ray['rprime_min']:.5f} (>0 no shell crossing), min(1+2E) = {ray['one_plus_2e_min']:.6f}")
        print(f"  Delta mu vs flat LCDM at z={list(z_probe)}: {[round(float(x), 5) for x in dmu_probe]} mag")
        print(f"  Pantheon+20 chi2 = {c2_pp:.4f} (dchi2 = {c2_pp - c2_pp_bg:+.4f}) | Dovekie22 chi2 = {c2_dv:.4f} (dchi2 = {c2_dv - c2_dv_bg:+.4f})")


def main():
    root = Path(__file__).resolve().parents[1]
    run_timescape_checks(root)
    run_ltb_checks(root)


if __name__ == "__main__":
    main()
