# 01 — Geometric anchors and primary (Pop I/II) distance indicators

Snapshot date: 2026-11-30. Gaia DR4 is scheduled for **2 December 2026** (ESA, Gaia Bulletin #09), so this file predates it. Every DR3-based number below will need a superseding revision.

Conventions: μ is in mag; ϖ and parallax offsets are in μas (an offset `zp` is *added* to the L21-corrected parallax, so `zp < 0` means L21 over-corrects); γ is in mag/dex; HST/JWST magnitudes are Vega (JWST is Vega–Sirius unless stated otherwise); `M_{H,1}^W` is the NIR Wesenheit absolute magnitude at log P = 1, with `m_H^W = F160W − 0.386 (F555W − F814W)` (R21 Eq. 1).

Provenance tags:
- **[P]** read from the primary paper or its abstract in this session.
- **[R]** taken from the June 2026 review by Chen & Wang (arXiv:2606.26831) or the H0DN report (arXiv:2510.23823), with the primary not re-read.
- **UNVERIFIED** means recalled from memory or seen only in a secondary summary.

---

## 1. Role in the ladder DAG

This rung sets the absolute zero point of every primary indicator and transfers it to the hosts of SN Ia calibrators. It carries no cosmology. Its outputs feed rung 2 (SN Ia M_B^0) and, through rung 2, H0.

```text
 L0 geometric anchors                  L1 indicator calibration              L1→L2 host distances
 ───────────────────────               ─────────────────────────             ────────────────────
 MW: Gaia EDR3 field Cepheids ─┐
 MW: Gaia cluster Cepheids ────┤
 MW: HST spatial-scan ϖ ───────┼──► Cepheid PLZ {M_H1^W, b_W, γ_W, R} ──► μ_i^Ceph (37 hosts / 42 SNe, R22;
 LMC: 20 DEBs (SBCR) ──────────┤        ▲ ancillary slope/γ: M31, LMC/SMC ground      19 hosts / 24 SNe JWST, 2025)
 SMC: Δμ(LMC−SMC) DEBs ────────┤
 NGC 4258: H2O maser disk ─────┼──► TRGB M^{F814W}, M^{F090W}, M^{F115W} (+colour slope) ──► μ_i^TRGB (24 CCHP; 35 Li+26)
                               ├──► JAGB M_J (LF-mode / estimator) ──► μ_i^JAGB (≤15 gal / 18 SNe)
                               └──► Mira O-rich PLR ──► μ_i^Mira (NGC 1559, M101)
                                                         │
                         rung 2:  M_B^0 = m_B,i^0 − μ_i  ▼  ;  rung 3: 5 log10 H0 = M_B^0 + 5 a_B + 25
```

Forward models (R22 §2, Eqs. 2–8; review 2606.26831 Eqs. 3, 8–10):
- Cepheids in extragalactic hosts and anchors: `m_{H,ij}^W = μ_{0,i} + M_{H,1}^W + b_W (log P_ij − 1) + γ_W [O/H]_ij`.
- MW Cepheids are fitted in parallax space, not μ space, to avoid the Lutz–Kelker bias (R22 §4.1): `ϖ_j^{EDR3} − ϖ_j^{L21} + zp = 10^{−0.2 (m^W_j − M^W_j − 10)}` in mas. Here `M^W_j` is the PLZ prediction.
- TRGB: `μ_i = m_{TRGB,i}^{band} − M_{TRGB}^{band} − β_band [(colour) − c_0]`. The colour slope β is nearly zero in F814W for blue/old RGB, small in F090W, and large in F115W.
- JAGB: `μ_i = m_J^{mode/estimator} − M_J`.
- Miras: `m = μ + a_0 + a_1 (log P − 2.3) [+ a_2 (log P − 2.3)^2]`, with the coefficient form as in Huang+18/20 (UNVERIFIED exact form).

**Quantity that should flow upward.** The interface should be the **host distance vector μ_host with its covariance decomposed into named shared terms**. It should not be M_B^0, and it should not be a host covariance with those terms already marginalized. R22 Fig. 16 shows that the host-μ covariance (37 hosts, built from rungs 1–2 only) has an off-diagonal systematic floor of **0.019 mag (0.9 % in distance)** [P]. That floor comes from common anchors, common PL parameters and the metallicity scale. If the Cepheid and TRGB rungs each fold the NGC 4258 maser error into an anonymous covariance, a joint fit double-counts it, and a same-host Cepheid−TRGB difference fails to cancel it. Both are exactly what Plumb's P0315 and symbol pooling exist to prevent.

The global SH0ES solution is a linear system `y = L q`, `χ² = (y − Lq)^T C^{-1} (y − Lq)` (R22 Eq. 6). Its public release has:
- `y`: 3492 rows.
- `L`: 3492 × 47. This shape is inferred from the FITS byte sizes (659,520 B ≈ 3492·47·4 B + header), so it is UNVERIFIED beyond that arithmetic.
- `C`: 3492².

The rung therefore already exists as a single GLS problem. Plumb could re-verify it with an LDLT kernel if the kernel gains a fitting/profiling step (§6).

---

## 2. Key measurements

### 2a. Geometric anchors

| Quantity | Value ± stat ± sys | Units | Reference | N |
|---|---|---|---|---|
| μ_LMC (DEB, SBCR) | 18.477 ± 0.004 ± 0.026 (D = 49.59 ± 0.09 ± 0.54 kpc) | mag | Pietrzyński+19, arXiv:1903.08096, Nature 567, 200 [R]; R22 adopts ± 0.0263 total (§4.3, §4.7) [P] | 20 DEBs |
| μ_SMC (DEB, SBCR) | 18.977 ± 0.016 ± 0.028 (62.44 ± 0.47 ± 0.81 kpc) | mag | Graczyk+20, arXiv:2010.08754, ApJ 904, 13 (abstract) [P] | 15 DEBs (10 new + 5) |
| Δμ(LMC − SMC) | 0.500 ± 0.017 (SBCR and photometric zero points cancel) | mag | Graczyk+20 via R22 §4.4 [P] | — |
| μ_N4258 (maser) | 29.397 ± 0.032 (D = 7.576 ± 0.082 ± 0.076 Mpc); CCHP splits it as ± 0.024 stat ± 0.022 sys; R22 §4.7 quotes 29.398 ± 0.032 | mag | Reid+19, arXiv:1908.05625, ApJL 886, L27 [R]; Freedman+25 §V [P] | 1 disk |
| H0DN-adopted anchors | LMC 18.477 ± 0.024; SMC 18.977 ± 0.032; N4258 29.397 ± 0.032 | mag | H0DN, arXiv:2510.23823, Table 1 [P] | — |
| MW Gaia EDR3 field Cepheids → M_{H,1}^W | −5.915 ± 0.022 (b_W fixed −3.26, Z_W fixed −0.17); M_{H,1,Gaia}^W = −5.903 ± 0.024 in R22 global PLZ | mag | Riess+21, arXiv:2012.08534, Table 2 [P]; R22 Table 4 [R] | 75 (G = 6.1–11.2, median 8.3) |
| Residual Gaia offset, field Cepheids | zp = −14 ± 6 ("modest over-correction" by L21) | μas | Riess+21 §3.1, Table 2 [P] | 75 |
| Residual Gaia offset, cluster Cepheids | zp = −3 ± 4 (cluster-member mean parallaxes, G > 13, where \|zp\| < 5 is the consensus); all-anchor H0 = 73.01 ± 0.99 (zp marginalized) or 73.15 ± 0.97 | μas | Riess+22c, arXiv:2208.01045 (abstract) [P] | 17 cluster Cepheids |
| Residual offset, cluster + field | Δϖ = −19 ± 3 (26 Gold cluster + 225 field); cluster-only −13 ± 5 | μas | Cruz Reyes & Anderson 23, arXiv:2208.09403, A&A 672, A85 [P abstract] | 251 |
| Asteroseismic test of L21 | L21-corrected ϖ exceeds asteroseismic ϖ by 15 ± 3 for G ≲ 10.8; EDR3 σ_ϖ underestimated by 22 ± 6 % | μas | Zinn 21, arXiv:2101.07252, AJ 161, 214 [P abstract] | Kepler RGs |
| Gaia EDR3 angular-covariance floor | V_ϖ(0) ≈ 106 μas², i.e. a σ_s = 10.3 μas floor per star or compact cluster | μas | Maíz Apellániz+21, arXiv:2101.10206, A&A 649, A13 [P abstract] | — |
| C-MetaLL joint zp + PLZ fit | additional offset −22 ± 4 (C-MetaLL III); ≈ 10 μas average counter-correction (C-MetaLL IX) | μas | Molinaro+23, arXiv:2302.03455; Ripepi+26, arXiv:2508.17447, A&A 708, A216 [P abstract] | 275 |
| Full-ladder zp | zp_Gaia = −16 ± 6; the prior lowers H0 by ≈ 0.6 (≈ 1.4 with MW as sole anchor) | μas | Högås & Mörtsell 25, arXiv:2412.07840 [R] | — |
| HST WFC3 spatial-scan parallaxes | 7 long-P (P > 10 d) Cepheids at 1.7–3.6 kpc, mean σ 45 μas (best 29 μas); H0 = 73.48 ± 1.66 added to R16; R22 uses 8 scan Cepheids | μas | Riess+18b, arXiv:1801.01120, ApJ 855, 136 [R]; R22 §4.1 [P] | 7–8 |
| Lindegren+21 zero-point model | depends on (G, ν_eff or pseudocolour, ecliptic latitude β), fitted for 5p and 6p solutions; QSO median ≈ −17 μas (UNVERIFIED value); valid range ≈ 6 < G < 21 (UNVERIFIED range) | μas | Lindegren+21, arXiv:2012.01742, A&A 649, A4 | QSOs, LMC, pairs |

### 2b. Cepheid PL/PLZ (HST; JWST checks)

| Quantity | Value | Units | Reference | N |
|---|---|---|---|---|
| R22 baseline | b_W = −3.299 ± 0.015; γ_W (Z_W) = −0.217 ± 0.046; M_{H,1}^W = −5.894 ± 0.017; M_B^0 = −19.253 ± 0.027; a_B = 0.714158; H0 = 73.04 ± 1.01 (stat+sys in C) → 1.04 after adding 0.3 variant scatter in quadrature | mag/dex, mag | Riess+22, arXiv:2112.04510, Table 5 Fit 1, §6.14 [P] | χ²/dof = 1.03, N = 3445; 42 SNe in 37 hosts; 443 N4258 Cepheids, 70 LMC (HST), 75 + 8 MW |
| R22 single/double-anchor H0 (NIR) | N4258 72.51 ± 1.54; MW 73.02 ± 1.19; LMC 73.59 ± 1.36; N4258+MW 73.00 ± 1.09; N4258+LMC 73.35 ± 1.17; MW+LMC 73.25 ± 1.05 | km/s/Mpc | R22 Table 5 Fits 10–15 [P] | — |
| R22 single-anchor H0 (optical Wesenheit) | N4258 74.85 ± 2.31; MW 71.93 ± 1.15; LMC 74.26 ± 1.39 | km/s/Mpc | R22 Table 5 Fits 64–66 [P] | — |
| R22 H0 budget | anchor μ: LMC 1.2 %, MW 1.0 %, N4258 1.5 %; anchor-to-host zero points: 0.1 / 0.1 / 0.0 %; metallicity: 0.5 / 0.15 / 0.15 %; all-anchor subtotal 0.7 %; total 1.35 % | % in H0 | R22 Table 7 [P] | — |
| SMC as 4th anchor (HST) | σ_PL = 0.102; γ = −0.234 ± 0.052; SMC-only H0 = 74.1 ± 2.1; four anchors 73.17 ± 0.86 | — | Breuval+24, arXiv:2404.08038, ApJ 973 [P abstract] | 88 SMC Cepheids |
| γ from geometric multi-galaxy fits | γ_Ks = −0.221 ± 0.051 | mag/dex | Breuval+21, ApJ 913, 38 [R] | — |
| γ from C-MetaLL (HR spectroscopy) | ≈ −0.5 (optical PW), ≈ −0.4 (NIR PW) | mag/dex | Ripepi+26, arXiv:2508.17447 [P abstract]; Trentin+24, arXiv:2310.03603 | 275 / 910 |
| γ ≈ 0 claim | multiplicative parallax rescale (ϖ_corr ≈ 1.127 ϖ per the rebuttal) to reconcile historic parallaxes at the 1.6σ level gives γ ≈ 0 | — | Madore & Freedman 25, ApJ 983, 161 (arXiv ID UNVERIFIED); rebuttal Breuval+25, arXiv:2507.15936, ApJ 994, 111 [P abstract] | — |
| PL break at 10 d | slope difference 0.10 ± 0.05 → H0 = 72.68 ± 1.04 (−0.45); mean slopes below/above 10 d: −3.33 ± 0.02 / −3.21 ± 0.06 (1.8σ); LMC slope −3.284 ± 0.017 | mag/dex | R22 §4.6, Table 5 Fit 24 [P] | — |
| Period-matched resampling / variable slope | H0 = 72.18 ± 1.76 (≈ 700 Cepheids per resample); variable slope 72.35 ± 0.91 (broken PL preferred, p < 0.001) | km/s/Mpc | Högås & Mörtsell 25, arXiv:2412.07840 [P abstract] | — |
| JWST crowding test | HST − JWST = −0.01 ± 0.03 mag; unrecognized crowding rejected at 8.2σ; PL scatter reduced ×2.5 | mag | Riess+24a, arXiv:2401.04773, ApJL 962, L17 [P abstract] | > 1000 Cepheids, N4258 + 5 hosts (8 SNe) |
| JWST Cepheids, cycles 1–2 | 19 hosts / 24 SNe, no bias vs HST; Cepheids + HST H0 = 73.49 ± 0.93; adding 35 TRGB (55 SNe) gives 73.18 ± 0.88; clean test in NGC 3447 | km/s/Mpc | Riess+25, arXiv:2509.01667, ApJL [P abstract] | > 100 Cepheids in NGC 3447 |
| Background tests | amplitude test bounds background misestimation at ≤ 0.03 mag; associated flux ≈ 7 mmag; dense vs sparse N4258 intercept differs by 0.01 mag; residual-vs-background slope 0.010 ± 0.014 mag/mag | mag | R22 §3.3, App. B [P] | — |
| Cepheid-only two-rung H0 | 71.1 ± 1.4 (SN-magnitude-selected host model, Manticore/BORG velocity field) | km/s/Mpc | Stiskalek+25, arXiv:2509.09665, MNRAS [P abstract] | SH0ES hosts |
| MW forward model with selection | PL agrees with SH0ES ML to < 0.5σ; a uniform-volume prior without a selection model biases the PL zero point by ≈ 0.05 mag | mag | Stiskalek, Riess+26, arXiv:2603.09880, MNRAS [P abstract] | MW sample |

### 2c. TRGB

| Quantity | Value ± stat ± sys | Units | Reference | N |
|---|---|---|---|---|
| CCHP F19 (LMC zp) | M_I = −4.049 ± 0.022 ± 0.039; H0 = 69.8 ± 0.8 ± 1.7 | mag | Freedman+19, arXiv:1907.05922, ApJ 882, 34 [R] | 18 SNe / 15 hosts |
| CCHP F20 (LMC/SMC/IC 1613 multi-λ) | M_I = −4.047 ± 0.022 ± 0.039; H0 = 69.6 ± 0.8 ± 1.7 | mag | Freedman+20, arXiv:2002.01550, ApJ 891, 57 [R] | — |
| CCHP F21 adopted (MW+N4258+LMC+SMC) | M_F814W = −4.049 ± 0.015 ± 0.035 | mag | Freedman 21, arXiv:2106.15656, §II.6 [P search snippet] | — |
| SH0ES-side LMC on HST system | M_F814W = −3.97 ± 0.046; H0 = 72.4 ± 2.0 (difference traced to LMC A_I) | mag | Yuan+19, arXiv:1908.00993, ApJ 886, 61 [P abstract] | — |
| NGC 4258 (HST) | F814W_0 = 25.347 ± 0.014 ± 0.042 → M = −4.050 ± 0.028 ± 0.048 | mag | Jang+21 (CCHP IX), arXiv:2008.04181 [R] | — |
| LMC with young regions masked | M_I ≈ −4.050 ± 0.030 ± 0.039 (removes a 0.05–0.10 mag faint bias); another compilation gives −4.038 ± 0.012 ± 0.032, so the discrepancy is UNVERIFIED | mag | Hoyt 23, Nat. Astron. 7, 590 (arXiv ID UNVERIFIED) [R] | — |
| LMC SARG B-sequence | M_F814W,0 = −4.025 ± 0.014 ± 0.033; SARG tip 0.039 mag fainter, A-sequence 0.085 mag fainter | mag | Anderson, Koblischke & Eyer 24, arXiv:2303.04790, ApJL 963, L43 [P abstract] | — |
| SMC SARG B-sequence | M_F814W,syn = −4.057 ± 0.019 ± 0.029 | mag | Koblischke & Anderson 24, arXiv:2406.19375 [P search snippet] | — |
| MW (Gaia DR3) | −4.042 ± 0.041 ± 0.031 | mag | Li, Casertano & Riess 23, arXiv:2305.09215 (authorship UNVERIFIED) | — |
| CATS standardized TRGB | H0 = 73.22 ± 2.06; median over 108 variants 72.94 ± 1.98, plus 0.83 algorithmic | km/s/Mpc | Scolnic+23, ApJL 954, L31 (arXiv:2304.06693, UNVERIFIED ID) [R] | — |
| Tip-contrast relation | ≈ 0.3 mag range of unstandardized F814W tips across N4258 fields; slope −0.021 ± 0.004 mag per unit contrast ratio | mag | Li+23, arXiv:2306.10103 [R] | — |
| JWST F090W, SH0ES | M = −4.362 ± 0.033 ± 0.045 (Vega); TRGB − Cepheid = 0.01 ± 0.06 (NGC 1559, NGC 5584) | mag | Anand+24, arXiv:2401.04776, ApJ 966, 89 [P abstract] | — |
| JWST TRGB II, SH0ES | TRGB − HST Cepheid = 0.01 ± 0.04 ± 0.04 | mag | Li+24, arXiv:2408.00065, ApJ 976, 177 [R] | 8 hosts / 10 SNe |
| JWST F090W, CCHP | M = −4.336 ± 0.020 ± 0.032 (Vega–Sirius, N4258 only) | mag | Freedman+25, arXiv:2408.06153v3, ApJ 985, 203 [P] | — |
| CCHP H0, TRGB (HST+JWST) | 70.39 ± 1.22 ± 1.33 ± 0.70 (σ_SN), CSP B band; JWST-only 68.81 ± 1.79 ± 1.32; Pantheon+ B: 69.29 (11 calibrators); budget in Table 6: random 1.7 %, sys 1.9 % (1.5 % of it from N4258), σ_SN 1 % | km/s/Mpc | Freedman+25 Tables 5–6 [P] | 24 SNe |
| CCHP JWST JAGB − TRGB | −0.003 ± 0.019 (weighted; scatter 0.046) | mag | Freedman+25 §VIII, Table 2 [P] | 8 galaxies |
| CCHP Cepheid vs TRGB | −0.025 ± 0.021 (scatter 0.08). The text and caption give **opposite sign conventions** | mag | Freedman+25 §IX.1, Table 3 [P] | 17 galaxies |
| R22 Cepheid − TRGB (HST, same N4258 anchor) | EDD 0.000 ± 0.030; CCHP 0.002 ± 0.030 | mag | R22 §6.7, Fig. 23 [P] | 7 hosts |
| CCHP F115W | 68.4 < H0 < 69.6 across 4 SN photometry sets (11 SNe); F115W vs HST TRGB distances agree to 1 % mean, 4 % per galaxy; Pantheon+ calibration +2 km/s/Mpc (3.1σ) | km/s/Mpc | Hoyt+25, arXiv:2503.11769 [P abstract] | 10 hosts |
| Complete TRGB sample | N = 35; H0 = 72.1–73.3 ± 1.8 (method-dependent); the 11 hosts not in CCHP's 24 give 74.1 (≈ 2σ above); peculiar-velocity choice 0.6; HST Cepheid with same anchor 72.5 ± 1.5 (42 SNe) | km/s/Mpc | Li, Riess+26, arXiv:2504.08921, ApJ 997, 115 [P abstract; journal via R] | 35 |
| R22 + TRGB | adding EDD TRGB + N4258 tip → 72.76 ± 0.95; adding CCHP → 72.29 ± 0.94 | km/s/Mpc | R22 Table 5 Fits 31–32 [P] | +10 hosts / 11 SNe |

### 2d. JAGB and Miras

| Quantity | Value | Units | Reference | N |
|---|---|---|---|---|
| JAGB zp (MW/LMC/SMC era) | M_J = −6.20 ± 0.01 ± 0.04 (MW clusters, average of 3); LMC −6.22 ± 0.01; Gaia −6.18 ± 0.02 ± 0.04 | mag | Lee+ arXiv:2209.08127; Madore & Freedman 20, ApJ 899, 66; arXiv:2110.04576 (search snippets; UNVERIFIED) | — |
| JAGB LF shape (JWST) | width ≈ 0.32 mag | mag | Lee+24, ApJ 961, 132 [R] | — |
| CCHP JWST JAGB | H0 = 67.80 ± 2.17 ± 1.64 (N4258-only zp; three hosts dropped because radial convergence failed: NGC 3972, 4038, 4424); Pantheon+ JAGB 68.80 (8 calibrators) | km/s/Mpc | Freedman+25 [P]; Lee+25, ApJ 985, 182 (arXiv:2408.03474, UNVERIFIED ID) | 7–8 hosts |
| SH0ES "JAGB 2.0" | JAGB − Cepheid = −0.03 ± 0.02 ± 0.05; **N4258 field-to-field mode difference 0.11 ± 0.02 mag**; H0 = 73.3 ± 1.4 ± 2.0 (sys dominated by that field difference) | mag; km/s/Mpc | Li+25b, arXiv:2502.05259 [P abstract] | 15 gal / 18 SNe |
| JWST JAGB/TRGB/Cepheid (SH0ES subsets) | Cepheid 73.4 ± 2.1; JAGB 72.2 ± 2.2; TRGB 72.1 ± 2.2; combined 72.6 ± 2.0 (HST Cepheids in the same galaxies: 72.8); HST distance linearity 0.994 ± 0.010; mean method differences ≈ 0.03 mag | km/s/Mpc | Riess+24b, arXiv:2408.11770, ApJ 977, 120 [P abstract] | ≈ ¼ of HST sample |
| Miras, NGC 1559 | H0 = 72.7 ± 4.6 (SN only); 73.3 ± 4.0 (N4258 + LMC) | km/s/Mpc | Huang+20, arXiv:1908.10883, ApJ 889, 5 [P search snippet] | 1 host |
| Miras, M101 | H0 = 72.37 ± 2.97 (4.1 %); 211 Miras with 240 < P < 400 d; observed PL σ ≈ 0.24 mag vs 0.12 local | km/s/Mpc | Huang+24, arXiv:2312.08423, ApJ 963, 83 [P search snippet; R] | 2 hosts total |

### 2e. Network-level checks (for consistency obligations, not inputs)

The H0DN baseline (arXiv:2510.23823, Table 4) [P] is 73.50 ± 0.81. Variants:

| Variant | Code | H0 (km/s/Mpc) |
|---|---|---|
| no Cepheids | V08 | 72.51 ± 1.30 |
| no MW parallaxes | V10 | 73.61 ± 0.93 |
| no DEBs | V11 | 73.34 ± 0.85 |
| no N4258 | V12 | 73.08 ± 0.92 |
| no JWST | V17 | 73.00 ± 0.86 |
| no Cepheid metallicity term | V28 | 73.08 ± 0.80 |
| everything | V99 | 73.99 ± 0.70 |

The direction of the "no metallicity" shift is the opposite of R22's: R22 Fit 29 moves 73.04 → 73.52, while H0DN V28 moves 73.50 → 73.08. The sign of the γ effect therefore depends on how the anchors are weighted, so it is not a fixed property of γ.

---

## 3. Public data products

| Product | URL / locator | Format, size | Terms | Raw vs compressed; notes |
|---|---|---|---|---|
| **SH0ES R22 ladder system** (y, L, C) | github.com/PantheonPlusSH0ES/DataRelease → `SH0ES_Data/` | FITS, float32 (BITPIX −32). `ally_…_112221.fits` 17,280 B (NAXIS1 = 3492). `alll_…` 659,520 B. `allc_…` **48,781,440 B, git-LFS, oid sha256:a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172** | No LICENSE file (GitHub API reports `license: null`). Treat as "cite R22; pin by hash; don't vendor" | Compressed but exact for the linear ladder. The slope parameter is relative to −3.285 (README). README notes optical-W errors are ~15 % overestimated. **Smallest faithful artifact for the full Cepheid rung** |
| R22 Cepheid photometry | same repo: `R22_orig19_NIR.out` (130,117 B), `optical_wes_R22_for19fromR16.dat` (115,019 B), `.wm31` variants, `table2.tex` (329,678 B, all hosts) | ASCII | as above | Per-Cepheid P, colour, F160W, σ_tot, [O/H]. Raw-ish: background corrections are already applied |
| R21 MW Cepheids | ApJL 908, L6, Table 1 (75 stars: EDR3 ϖ, L21 zp, HST m_H^W, [Fe/H]) | MRT / VizieR (catalogue ID UNVERIFIED) | AAS journal tables, free with citation | Raw parallaxes + HST photometry, so the zp/M_H^W fit can be re-done |
| R22c cluster Cepheids | arXiv:2208.01045 tables (17 Cepheids, cluster mean ϖ) | MRT (journal page UNVERIFIED) | as above | small |
| Gaia DR3 astrometry | gea.esac.esa.int/archive (ADQL on `gaiadr3.gaia_source` for ≈ 400 target rows) | VOTable/CSV, KB | "open and free to use, credit ESA/Gaia/DPAC". The ESA Science Archives T&C list CC BY-NC 3.0 IGO; this conflict is unresolved, so check before redistributing | Raw. L21 correction code: `gaiadr3_zeropoint` (PyPI; repo URL UNVERIFIED) |
| **Gaia DR4** | cosmos.esa.int/web/gaia/data-release-4 | 66 months, ~2.8 × 10⁹ sources; scheduled **2026-12-02**; DR5 not before end 2030 | as DR3 | Requires a new artifact revision with explicit supersession of every DR3/EDR3 pin |
| LMC DEBs | Pietrzyński+19 Nature Extended Data (per-system distances) | tables, KB | Nature terms | Only the per-DEB distances are public. A full re-derivation needs light/RV curves plus the SBCR. **Use as a scalar `inference`** |
| SMC DEBs | Graczyk+20, ApJ 904, 13 tables | KB | AAS | as above. Δμ(LMC−SMC) = 0.500 ± 0.017 is the useful scalar |
| NGC 4258 maser | Reid+19 (scalar only); disk data Humphreys+13 (VizieR ID UNVERIFIED) | — | — | Scalar `inference`. Re-modelling the disk is out of scope (backend) |
| OGLE-III/IV LMC/SMC Cepheids | ogle.astrouw.edu.pl (OCVS) | ASCII, MB | free with citation | Ground; ancillary slope/γ only (R22 σ_grnd = 0.10) |
| CCHP 2025 | ApJ 985, 203 Tables 2, 3, 5 (TRGB/JAGB distances, Cepheid comparison, H0 variants) | MRT, KB | AAS | No public pipeline/code found (UNVERIFIED) |
| SH0ES TRGB compilation | Li+26 (arXiv:2504.08921) tables, 35 hosts | KB | AAS | Distances and per-measurement provenance |
| JAGB 2.0 | Li+25b (arXiv:2502.05259) tables | KB | — | — |
| Miras | VizieR J/ApJ/889/5 (NGC 1559); Huang+24 tables | KB | CDS | — |
| H0DN network | arXiv:2510.23823, App. A/B (data vector + covariance) | Release location UNVERIFIED (check for Zenodo/GitHub) | A&A open access | Would be the ideal cross-check artifact for the whole network |
| JWST/HST images | MAST: CCHP GO-1995 (verified); SH0ES GO-1685 / GO-2875 (IDs UNVERIFIED) | GB–TB | public after proprietary period | **Do not ingest**; photometry is the artifact boundary |

Recommendation: the minimal faithful pin set is the following.
1. R22 `y`, `L` and `C`. `C` is 48.8 MB and float32 (see §6, gap 11).
2. R21 Table 1 plus the R22c cluster table, re-derived from Gaia DR3 ADQL rows so the zp can be refitted.
3. Scalar anchor inferences.
4. TRGB/JAGB host tables from Li+26, Freedman+25 and Li+25b.

---

## 4. Systematics catalogue

In the "Type" column, **G** = shared Gaussian nuisance (pool by symbol), **B** = bounded deterministic, **P** = fitted parameter, **M** = model choice (alternative theory/bridge), and **S** = selection. Kinds use Plumb's five assumption kinds.

| # | Name | Typical size | Type | Shared by (cross-rung correlation) | Kind |
|---|---|---|---|---|---|
| 1 | NGC 4258 maser distance | 0.032 mag (1.5 % in H0) | G | **Every** N4258-anchored calibration: SH0ES HST Cepheids (443), SH0ES/CCHP JWST TRGB F090W/F115W, JAGB (both teams), Miras, HST TRGB (Jang+21). It cancels exactly in same-host Cepheid − TRGB/JAGB differences when both are N4258-anchored | RegimeApproximation (Keplerian warped disk) + StatisticalModel |
| 2 | DEB SBCR + V/K zero point | ≈ 0.026 mag LMC, 0.028 SMC (mostly common) | G | LMC and SMC absolute distances (≈ fully correlated, hence the use of Δμ = 0.500 ± 0.017); all LMC-calibrated TRGB (F19/F20/Hoyt/Anderson), JAGB LMC zp, LMC HST Cepheids | CalibrationAndInstrument |
| 3 | LMC planar geometry / SMC depth | mmag (SMC core: 2 mmag offset, σ_depth 0.024) | B | LMC/SMC Cepheids vs DEB centroids; TRGB/JAGB fields in the Clouds (different field geometry, so different loading) | RegimeApproximation |
| 4 | Gaia L21 zero-point model | tens of μas, f(G, ν_eff, β) | transform | All Gaia-based MW anchors (Cepheids, TRGB, JAGB, Miras) | CalibrationAndInstrument |
| 5 | Residual bright-star parallax offset | −14 ± 6 μas (G 6–11) → 0.9 % at ⟨ϖ⟩ = 650 μas; cluster G > 13: −3 ± 4 | G (in ϖ space) | MW field Cepheids (R21, HST scan sample does not share it). **Distinct symbols per magnitude regime**: cluster mean ϖ and MW TRGB/JAGB samples occupy different G ranges and must not pool with the G < 11 symbol. Degenerate with M_{H,1}^W and with γ in MW-only fits | CalibrationAndInstrument |
| 6 | Gaia angular-covariance systematics | σ_s = 10.3 μas, V(0) ≈ 106 μas² | G field (kernel) | Members of the same cluster; close Cepheid pairs | StatisticalModel |
| 7 | Gaia σ_ϖ under-estimation | ×1.22 ± 0.06 (bright) | transform on noise | All Gaia samples | StatisticalModel |
| 8 | MW distance prior + selection function | ≈ 0.05 mag zp if mis-specified | M / S | MW anchor only (Högås & Mörtsell 26 vs Stiskalek+26) | StatisticalModel |
| 9 | HST WFC3 F555W/F814W/F160W zero points | ~0.01–0.02 mag; net 0.0–0.1 % in H0 | G, loading +1 on anchors' and hosts' Cepheids | Anchors vs hosts on the same system → cancels (R22 Table 7). Does **not** cancel for ground LMC/SMC (σ_grnd 0.10 mag, separate symbol), for M31 PHAT F110W, or for HST-anchor ↔ JWST-host mixes | CalibrationAndInstrument |
| 10 | WFC3-IR count-rate non-linearity (CRNL) | per dex of flux ratio; coefficient from Riess+19b (value UNVERIFIED, ≈ 0.75 %/dex); LMC spans ≈ 5 dex | B along log10(flux_Cepheid / host background) | MW and LMC anchors vs hosts. N4258 has nearly zero loading (same regime as hosts) | CalibrationAndInstrument |
| 11 | Crowding/background (artificial-star) | per-host, correlated within host (R22 Eq. 8); amplitude bound ≤ 0.03 mag; JWST −0.01 ± 0.03 | G (in C) + B (residual, along host background level) | All Cepheids in one host; distance-dependent part shared across far hosts. N4258 inner field is a same-regime control | CalibrationAndInstrument |
| 12 | Cepheid metallicity term γ_W | −0.217 ± 0.046 (≤ 0.5 % in H0) | P (global) | **All Cepheid rungs**: MW, LMC, SMC, N4258, M31, all hosts. Also enters the anchor-consistency test (R22 §6.2: the consistency "is a direct consequence of" γ) | RegimeApproximation (linear PLZ) |
| 13 | Abundance scale ([O/H] strong-line PP04 vs average of 9 scales) | ≈ 0.05 dex mean offset → C_ij = Z_W Δ_i Δ_j (R22 Eq. 9); LMC/SMC mean metallicity 0.05 dex each | G, rank-1 along Δ[O/H] column | All extragalactic hosts (HII-region scale) vs MW/LMC/SMC (stellar spectroscopy scale) | CalibrationAndInstrument |
| 14 | Reddening law / Wesenheit R | NIR: R_V 2.5 vs 3.3 → 0.01 mag; optical: 0.09 mag; ΔE(V−I) anchors − hosts = 0.08 mag; R22 Fits 16–22 give H0 73.09–73.85 | M (or B along E(V−I)) | All Cepheid rungs, anchor-host differential | RegimeApproximation |
| 15 | PL linearity / break / period mismatch | −0.45 (break) to −1 km/s/Mpc (H&M) | M | Anchors (short P, MW/LMC/SMC) vs hosts (long P) | RegimeApproximation |
| 16 | Cepheid completeness at faint end | not quantified; worst at μ ≈ 33 | S | Distant hosts only | StatisticalModel |
| 17 | Ground→HST photometric transform | σ_grnd = 0.10 mag common | G | Ground LMC (785 → 270 P > 5 d) and SMC samples; slope/γ only | CalibrationAndInstrument |
| 18 | TRGB F814W absolute zp: LMC A_I | 0.077 mag (−4.047 vs −3.97) | M / G | All hosts on the LMC-calibrated F814W scale (CCHP F19–F21) | CalibrationAndInstrument |
| 19 | TRGB population/sequence and young-region masking | 0.04–0.085 mag (SARG/A-seq); 0.05–0.10 (masking) | M | LMC/SMC zp ↔ old halo fields in hosts | RegimeApproximation |
| 20 | TRGB colour slope per band | F115W large; F090W small; F814W ≈ 0 for blue RGB | P / transform | All hosts in that band; anchor and host must use the same β | RegimeApproximation |
| 21 | TRGB edge-detection algorithm (smoothing, Sobel weighting, contrast) | 0.03–0.05 mag; CATS 0.83 km/s/Mpc algorithmic; contrast slope −0.021 mag/unit | **B** (algorithm choice, not noise). Cancels partially if anchor and host use the same algorithm at similar contrast | Anchor field ↔ host field per team | StatisticalModel |
| 22 | TRGB/JAGB field selection | per-host; CCHP claims > 0.4 mag in some CATS fields (Hoyt+26) | B per host (independent, box) | Team-specific | StatisticalModel |
| 23 | JWST NIRCam zero points / filter system | ~0.02–0.03 mag (UNVERIFIED size); Vega vs Vega–Sirius | G | All JWST N4258-anchored measures (cancels in JWST-only ladders, not in HST↔JWST mixes) | CalibrationAndInstrument |
| 24 | JAGB LF location estimator and anchor-field variance | 0.11 ± 0.02 mag between N4258 fields | B | Every JAGB host through the N4258 zp | StatisticalModel |
| 25 | Mira period window, O/C-rich mix, phase sampling | ~0.05–0.1 mag (UNVERIFIED) | B | Mira hosts + N4258/LMC zp | RegimeApproximation |
| 26 | SN calibrator m_B^0 (rung 2, listed for pairing) | ≈ 0.1–0.15 mag per SN | G | Shared by all indicators in the same host (M101, N1365, N1448, N4038, N4424, N4536, N5643 have Cepheid + TRGB). Same-host μ differences cancel it; joint M_B^0 fits must not double-count it | StatisticalModel |
| 27 | Calibrator host selection | CCHP 24 vs Li+26 35 SNe → ΔH0 ≈ 3.7 between subsets | S | Rung 2 (but chosen at rung 1) | StatisticalModel |
| 28 | Published "variant scatter" added in quadrature | 0.3 (R22), 0.83 (CATS) | **must be B**. Adding it in quadrature is a P0312 pattern | — | — |

---

## 5. Circularity and conditioning traps

1. **Anchor consistency is conditioned on γ.** R22 §6.2 shows each anchor's geometric μ against the value predicted from the other two (Fits 13–15, Fig. 19). It states that this consistency follows from the fitted γ, and the remaining line fit has χ² = 0.18 with one remaining dof. γ is itself fitted on those anchors' geometric distances, so "anchors agree" and "γ = −0.22" cannot both be presented as independent checks. Plumb should treat anchor consistency as a `compare` with γ either profiled or fixed from a disjoint dataset, for example MW-only C-MetaLL. It should never be a validation of a γ that was fitted to the same anchors.
2. **The Gaia residual offset is fitted from the Cepheids it then calibrates.** R21 fits zp and M_{H,1}^W jointly. This is identifiable only because zp is additive in ϖ while M acts multiplicatively, with a lever arm from the spread in parallax (a StructuralProperty that should be proved, §6). If zp is instead fixed using a PL calibrated on the LMC or N4258, as in some C-MetaLL and joint analyses, the MW is no longer an independent anchor, and the graph pass must see a `derived from` edge.
3. **The parallax model conditions γ, and γ conditions the Cloud distances.** MF25's multiplicative ϖ rescale (≈ ×1.127) gives γ ≈ 0. The Breuval+25 rebuttal shows it implies a Pleiades distance that is too short and negative quasar parallaxes. Any γ ≈ 0 theory must carry `conditioned on mf25_parallax_scale`, and the QSO and Pleiades constraints become intended-conflict fixtures for it.
4. **L21 uses LMC sources.** The magnitude/colour terms of the L21 zero-point model were mapped partly with LMC stars at an assumed LMC parallax (≈ 20 μas). This creates a formal LMC → MW-anchor edge. Its size is ≈ 0.2 μas for a 1 % change in μ_LMC, which is negligible, but the graph should record it. Which LMC distance L21 adopted is UNVERIFIED.
5. **The LMC TRGB extinction comes from the multi-wavelength TRGB method.** F20 references SMC and IC 1613, so the F814W zp is conditioned on the SMC DEB distance and on IC 1613 (details UNVERIFIED). It is not an LMC-only calibration.
6. **The JAGB composite LF and zero point are built on galaxies with TRGB distances.** In the Lee+24 composite this likely holds (UNVERIFIED). JAGB-vs-TRGB agreement at −0.003 ± 0.019 mag is then partly by construction. Lineage must be explicit before such a comparison can count as a test.
7. **Shared anchors between "independent" methods.** CCHP JWST TRGB, CCHP JAGB, SH0ES JWST TRGB/JAGB, Miras and the N4258-only Cepheid fit all use μ_N4258. Their mutual agreement says nothing about the maser error. The F21 adopted F814W zp (−4.049) averages MW, N4258, LMC and SMC. If it is then compared with an N4258+LMC Cepheid ladder, two anchors are double-used.
8. **Sample selection is chosen on SN properties.** Hosts enter only if they host a well-observed SN Ia (R22 cuts: |c| < 0.15, |x1| < 2; CCHP's own criteria; distance ≲ 23 Mpc for the CCHP JWST sample). The "Cepheids-only" two-rung H0 (Stiskalek+25) uses SN-magnitude selection plus a BORG/Manticore velocity field built with ΛCDM priors. That makes it an `inference ... conditioned on` cold dark matter, and it cannot be a `measurement`. It may *not* be compared against CMB+ΛCDM as if it were independent of ontology.
9. **Variant scatter used as a systematic.** "Systematics = spread of analysis variants" (R22 0.3, CATS 0.83) is a deterministic model-choice envelope. If it is added in quadrature to statistical variance, Plumb's P0312 must refuse it.
10. **No cosmology in the anchors themselves.** The maser model is Keplerian with relativistic corrections, DEBs use the SBCR, and Gaia is astrometry. That is good. But rung 3 inherits a cosmographic q0, j0 through a_B (R22 Fits 58–59 move H0 by ≤ 0.6). Keep that assumption at rung 3.
11. **Blinding.** CCHP report blinded JAGB and TRGB. SH0ES/CATS algorithm variants were explored post hoc. Record this as a `StatisticalModel` assumption (`stat.blinded_analysis`) rather than prose.

---

## 6. Proposed Plumb encoding sketch

The modules are `std.ladder.anchors`, `std.ladder.cepheid` and `std.ladder.trgb`. Each claim, rung or bias would be its own commit per AGENTS.md rule 3. Syntax mirrors `examples/cosmology/*.plumb`. Constructs marked `(*new*)` do not exist yet.

```plumb
-- std/ladder/anchors.plumb : geometric anchors as model-conditioned scalar inferences.
import std.core
import std.photometry

assumption regime.keplerian_maser_disk  : RegimeApproximation "NGC 4258 masers trace a warped, thin Keplerian disk (Reid+19 model)."
assumption calibration.sbcr_late_giants : CalibrationAndInstrument "Late-type giant surface-brightness-colour relation (Pietrzynski+19)."
assumption regime.lmc_planar            : RegimeApproximation "LMC Cepheids and DEBs placed on one plane (R19 geometry)."
assumption regime.smc_core_depth        : RegimeApproximation "Cepheids within 0.6 deg of SMC centre sit 2 mmag from the DEB mean."
assumption stat.gaussian_anchor         : StatisticalModel

-- Anchor errors stay as named nuisances so that every rung citing an anchor pools the same symbol.
nuisance n4258_geom : mag ~ gaussian(sigma := 0.032 mag) assuming regime.keplerian_maser_disk
nuisance deb_abs    : mag ~ gaussian(sigma := 0.026 mag) assuming calibration.sbcr_late_giants

inference mu_n4258 : Scalar[anchor.distance_modulus, mag]
  value  29.397 mag
  shared n4258_geom along ones
  conditioned on maser_disk_model requires regime.keplerian_maser_disk

inference mu_lmc : Scalar[anchor.distance_modulus, mag]
  value  18.477 mag
  shared deb_abs along ones
  noise  gaussian(sigma := 0.004 mag) assuming stat.gaussian_anchor
  conditioned on deb_sbcr requires calibration.sbcr_late_giants, regime.lmc_planar

-- The LMC-SMC difference cancels the SBCR zero point: never derive the SMC from two absolute values.
inference dmu_lmc_smc : Scalar[anchor.distance_modulus_difference, mag]
  value -0.500 mag
  noise gaussian(sigma := 0.017 mag) assuming stat.gaussian_anchor
  conditioned on deb_sbcr requires calibration.sbcr_late_giants, regime.smc_core_depth
```

```plumb
-- std/ladder/gaia_mw_cepheids.plumb : compare in parallax space; the residual offset is a fitted nuisance.
import std.ladder.anchors

assumption calibration.gaia_l21_zp      : CalibrationAndInstrument "Lindegren+21 zero point, 5p/6p, f(G, nu_eff, beta)."
assumption calibration.gaia_bright_zp   : CalibrationAndInstrument "Residual offset common to G in [6, 11.2]."
assumption stat.gaia_sigma_inflation    : StatisticalModel "EDR3 sigma_parallax x 1.22 for G < 13 (Zinn 21)."

artifact r21_axes : Axes
  sha256 "<pin R21 Table 1 axis manifest>"
  rows   75
artifact r21_mw : Table   -- parallax_edr3, l21_zp, sigma_plx, logP, mHW, sigma_mHW, feh, G
  sha256 "<pin>"
  axes   r21_axes
  rows   75
artifact gaia_angcov_r21 : Matrix  -- (*new*) kernel-derived; needs `derived from` lineage to Maiz Apellaniz+21
  sha256 "<pin>"
  axes   r21_axes

nuisance gaia_zp_bright : uas ~ gaussian(sigma := 6 uas)  assuming calibration.gaia_bright_zp   -- (*new unit uas*)

measurement mw_ceph_plx : Vector[r21_axes, uas]
  value     r21_mw["parallax_edr3"]
  transform x => x - r21_mw["l21_zp"]
  transform x => x + 14 uas            -- central residual; (*new*) better as a prior mean on the nuisance
  shared    gaia_zp_bright along ones
  noise     gaussian(sigma := 1.22 * r21_mw["sigma_plx"]) assuming stat.gaia_sigma_inflation
  noise     gaussian(cov := gaia_angcov_r21) assuming stat.gaia_sigma_inflation
  select    mask covariate r21_mw["G"] < 11.2 mag
  assuming  calibration.gaia_l21_zp

-- Additive zp vs multiplicative M are separable only through the parallax lever arm.
claim mw_zp_identifiable : identifiable mw_plz_bridge in (M_H1W, gaia_zp_bright) when spread(r21_mw["parallax_edr3"]) > 0   -- (*new goal form*)
  := by exact_linear_rank
```

```plumb
-- std/ladder/cepheid.plumb : the PLZ theory and the R22 linear system.
import std.ladder.anchors
import std.ladder.gaia_mw_cepheids

assumption regime.plz_universal       : RegimeApproximation "One PLZ (slope, gamma) holds in MW, LMC, SMC, N4258 and SN hosts, 5 < P < 120 d."
assumption regime.plz_linear_logp     : RegimeApproximation "No break at P = 10 d."
assumption calibration.hst_same_system : CalibrationAndInstrument "Anchors and hosts on WFC3 F555W/F814W/F160W."
assumption calibration.oh_pp04_scale  : CalibrationAndInstrument "Host [O/H] on PP04 O3N2; MW/LMC/SMC on stellar spectroscopy."

artifact r22_axes : Axes   sha256 "<pin manifest: 3492 rows, ordered as ally>"  rows 3492
artifact r22_y    : Table  sha256 "<sha of ally FITS bytes>"  axes r22_axes rows 3492
artifact r22_L    : Matrix sha256 "<sha of alll>"              axes r22_axes   -- 3492 x 47, (*new*) rectangular design matrix
artifact r22_C    : Matrix sha256 "a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172" axes r22_axes  -- LFS oid; float32

nuisance hst_zp_f160w : mag ~ gaussian(sigma := 0.01 mag) assuming calibration.hst_same_system   -- size UNVERIFIED
nuisance oh_scale     : dex ~ gaussian(sigma := 0.05 dex) assuming calibration.oh_pp04_scale

measurement cepheid_ladder : Vector[r22_axes, mag]
  value   r22_y["y"]
  shared  hst_zp_f160w along r22_y["is_anchor_mw_or_lmc"] - r22_y["is_host"]   -- (*new*) signed loadings; must not double-count what is already in C (P0315)
  bounded crnl : abs(delta) <= 0.008 mag along r22_y["log10_flux_ratio"]       -- coefficient UNVERIFIED
  bounded background_residual : abs(delta) <= 0.03 mag along r22_y["is_host"]
  noise   gaussian(cov := r22_C) assuming stat.gaussian_anchor

theory plz_ladder
  param M_H1W : mag
  param b_W   : mag/dex
  param gamma : mag/dex
  param mu    : Vector[hosts, mag]     -- (*new*) vector-valued parameter
  param M_B0  : mag
  grants regime.plz_universal, regime.plz_linear_logp

bridge r22_linear : plz_ladder -> cepheid_ladder
  | y => r22_L * q                      -- (*new*) matrix bridge; q = (mu, M_H1W, b_W - (-3.285), gamma, M_B0, 5 a_B, ...)

-- (*new*) fit/profile: produce a stacked inference with named nuisances left unmarginalised.
inference mu_host_ceph : Vector[hosts, mag]
  derived from fit cepheid_ladder ~ r22_linear by gls_ldlt keep n4258_geom, deb_abs, gaia_zp_bright, oh_scale

compare r22_baseline_repro : cepheid_ladder ~ r22_linear
  at     M_H1W := -5.894 mag, b_W := -3.299 mag/dex, gamma := -0.217 mag/dex, M_B0 := -19.253 mag
  accept chi2 <= 3600                   -- chi2/dof = 1.03 on N = 3445 is the pass fixture
  expect compared
  := by gaussian_ldlt
```

```plumb
-- std/ladder/trgb.plumb : N4258-anchored JWST TRGB and the same-host differential test.
import std.ladder.anchors
import std.ladder.cepheid

assumption regime.trgb_old_blue_rgb   : RegimeApproximation "Tip of old, metal-poor RGB; colour slope beta_band fixed per band."
assumption stat.edge_detector_cchp    : StatisticalModel "GLOESS-smoothed LF, Sobel edge, blinded."
assumption calibration.nircam_vega_sirius : CalibrationAndInstrument

nuisance nircam_zp_f090w : mag ~ gaussian(sigma := 0.02 mag) assuming calibration.nircam_vega_sirius   -- size UNVERIFIED

measurement trgb_f090w_cchp : Vector[cchp_hosts, mag]     -- Freedman+25 Table 2 apparent tips
  value     cchp_tab["m_trgb_f090w"]
  shared    nircam_zp_f090w along ones                     -- anchor N4258 shares it: cancels in mu
  bounded   edge_algorithm : abs(delta) <= 0.04 mag along ones   -- coherent algorithm choice
  bounded   field_choice   : abs(delta) <= 0.05 mag per axis      -- (*new*) independent box per host
  noise     gaussian(sigma := cchp_tab["sigma_stat"])
  select    mask covariate cchp_tab["in_cchp_24"] == 1     -- the sample choice is an explicit stage
  assuming  regime.trgb_old_blue_rgb, stat.edge_detector_cchp

-- Same host and same anchor: SN m_B, n4258_geom and nircam_zp cancel; only method-specific terms remain.
compare ceph_minus_trgb_same_hosts : mu_host_ceph[common], mu_host_trgb_cchp[common] ~ equal_distance
  accept chi2 <= 26.296                 -- 17 galaxies, 95 % (dof 16)
  expect compared
  := by bounded_gaussian

-- The 11 hosts outside CCHP's 24 (Li+26) as an intended selection-conflict fixture at the H0 level (rung 2).
```

**Where the current language seems insufficient** (and what each gap blocks):

1. **No fit/profile step.** `compare ... at` evaluates χ² at a declared point. The ladder needs GLS solutions with ≈ 47 free parameters, producing a stacked `inference` with posterior covariance in which *named nuisances are kept* (`keep ...`) so they can cancel later. The kernel requirement is LDLT plus a rank-revealing solve, with certified residual bounds.
2. **No priors / nonzero-mean nuisances.** A Gaia residual such as N(−14, 6) μas, or a γ prior, needs `nuisance ... ~ gaussian(mean := ..., sigma := ...)`. The workaround is a `transform` shift plus a zero-mean nuisance, but that hides that the mean is itself an inference with lineage (R21).
3. **Kernel covariances.** Gaia angular covariance is a function of sky separation. A precomputed Matrix artifact is acceptable only with `derived from` lineage to the kernel parameters. Better is a kernel construct whose evaluation is checked by the kernel itself.
4. **Multi-index observables and vector parameters.** Examples are host i × star j, and `mu[i]` per host. Current bridges index by one axis variable (`z`). A matrix bridge `y => L * q` would let the R22 system enter verbatim.
5. **Signed, sample-dependent loadings for shared nuisances.** HST zero points load +1 on anchor Cepheids and effectively −1 on host μ. The language already has `along column`, but P0315 must also check against nuisances already baked into a published `C` (R22's C includes background and metallicity-scale terms). That requires `includes` declarations on the artifact, as in the p0315 fixture.
6. **Independent-per-axis bounded terms.** Field choice and edge algorithm *per host* form a box, not a single coherent direction. Vertex enumeration over 35 hosts is 2^35. A convex/QP bound for quadratic χ² over boxes is needed, or `per axis` semantics with an analytic sup.
7. **Model-choice families.** Examples are the PL break, the extinction law, γ ≈ 0 vs −0.22 vs −0.45, the TRGB detector and the JAGB estimator. These should be finite sets of alternative bridges, with a `claim` that a verdict is robust over the set (or that it is not). Encoding them as a Gaussian "variant scatter" would trip P0312, correctly.
8. **Keyed joins across artifacts.** "Same hosts" comparisons need alignment by host or SN identifiers between the SH0ES, CCHP and Li+26 tables. Positional axes are not enough. Sign conventions must also be pinned, given Freedman+25's text-vs-caption sign inconsistency in Table 3.
9. **Photometric system as part of ObservableRole.** F090W Vega–Sirius ≠ F814W Vega ≠ F160W; Wesenheit magnitudes are not magnitudes (R22 §3.4). The roles should look like `phot.f090w.vega_sirius` and `phot.wesenheit.mHW_r0386`, so a bridge cannot silently mix systems.
10. **Units.** Needed units are `uas`, `dex`, `mag/dex` (period slope per dex of P vs metallicity per dex of [O/H]: same unit but different roles), and `mag/mag` (colour slopes).
11. **Float32 artifacts at scale.** R22 C is 3492² float32 (48.8 MB). Exact-rational LDLT is infeasible at this size. It needs validated interval or ball arithmetic in floating point, plus a canonical rule for decoding float32 to rationals.
12. **Supersession across releases.** Gaia DR3 → DR4 (2 December 2026), and SH0ES R22 → JWST-era updates, require std revisions with explicit `supersedes`. The DR4 zp model will change *every* MW-anchor artifact.
13. **Ingesting published "± sys".** Many inputs come only as "value ± stat ± sys" (Pietrzyński, Reid, Freedman). Treating the sys term as Gaussian should require an explicit `StatisticalModel` assumption (e.g. `stat.published_sys_as_gaussian`) so `plumb trace` exposes it.

---

## 7. What this rung cannot establish; open disputes

**Cannot establish:**
- H0. This rung delivers μ to galaxies within ≲ 40–50 Mpc and indicator zero points. H0 needs SN Ia m_B^0 (rung 2) and the Hubble-flow intercept a_B (rung 3).
- Universality of a standard candle between environments: young/metal-rich disks vs the Clouds, old halos vs LMC bars. This is an assumption (`regime.plz_universal`, `regime.trgb_old_blue_rgb`), not a result. Cross-indicator same-host agreement constrains *differences* of population effects only.
- Anything about the maser disk model or the SBCR beyond their published uncertainties. Re-deriving them belongs to external backends.
- Independence between the γ fit and anchor consistency (§5.1). Absent a disjoint metallicity calibration, the three-anchor agreement has ~1 effective dof.
- Any discrimination between early-universe physics and local systematics. The rung's output is cosmology-free by construction, apart from the conditioned two-rung variant in §5.8.

**Open disputes, as of 2026-11-30:**
1. **SH0ES vs CCHP is a sample/SN-system issue more than a primary-indicator zero-point issue.** Same-host, same-anchor distance differences are all ≤ 0.03 mag:
   - Cepheid − TRGB: 0.002 ± 0.030 (R22, 7 hosts); −0.025 ± 0.021 (CCHP, 17 galaxies, sign convention ambiguous); 0.01 ± 0.04 ± 0.04 (Li+24).
   - JAGB − TRGB: −0.003 ± 0.019.
   - JAGB − Cepheid: −0.03 ± 0.02 ± 0.05.

   The tension is ≈ 0.17–0.18 mag. The H0 spread (70.4 vs 72.1–73.3 for TRGB) tracks which hosts are included (the 11 non-CCHP hosts give 74.1) and which SN photometry is used (CSP vs Pantheon+: +2 km/s/Mpc, Hoyt+25). CCHP counters with an effective R22 calibrator count of ≈ 31 and sensitivity to SN 2007af (≈ 1 km/s/Mpc).
2. **Metallicity γ.** Values in play are −0.22 ± 0.05 (SH0ES/Breuval), ≈ −0.4 to −0.5 (C-MetaLL IX) and ≈ 0 (MF25, rebutted by Breuval+25). The H0 impact is ≤ 0.5 km/s/Mpc, with sign depending on anchor weighting (R22 vs H0DN V28). It matters more for the Magellanic Cloud anchors and for anchor consistency than for H0 directly.
3. **Gaia bright-star offset.** Estimates are −14 ± 6 (R21), −3 ± 4 (clusters), −19 ± 3 (Cruz Reyes & Anderson), −16 ± 6 (Högås & Mörtsell), and +15 ± 3 μas of L21 over-correction (Zinn). DR4 (2 December 2026) should test this directly. Any std module must be ready to supersede.
4. **MW distance priors and selection.** Högås & Mörtsell 2026 obtain ≈ 70.6 ± 1.0 under conservative priors, which the review notes is not a pure parallax effect. Stiskalek+26 show that a uniform-volume prior without a selection model biases the zero point by 0.05 mag.
5. **PL shape and period mismatch.** The break or variable slope gives −0.45 to −1 km/s/Mpc. It is a model-choice systematic, not noise.
6. **TRGB zero point and standardization.**
   - The LMC A_I difference is 0.077 mag.
   - SARG sequence choice is worth up to 0.085 mag.
   - Edge-detector and contrast effects are 0.03–0.05 mag, and CCHP claims > 0.4 mag biases in some CATS fields (Hoyt+26).
   - F090W zero points differ: −4.336 (CCHP) vs −4.362 (SH0ES), a 0.026 mag offset partly from the filter-system definition.
7. **JAGB anchor-field variance.** The 0.11 ± 0.02 mag field-to-field difference in NGC 4258 currently dominates the JAGB systematic budget. CCHP JWST JAGB uses one anchor and 7 hosts.
8. **Crowding in the most distant hosts.** JWST now covers 19 SH0ES hosts / 24 SNe with no bias found (Riess+25). CCHP's 2024 objection (only one host near 40 Mpc in R24a) is weakened, but not formally closed for the remaining hosts at μ ≈ 33.

Sources (principal): arXiv:2112.04510; 2012.08534; 2208.01045; 2208.09403; 2101.07252; 2101.10206; 1903.08096; 2010.08754; 1908.05625; 2404.08038; 2507.15936; 2508.17447; 2412.07840; 2401.04773; 2408.11770; 2509.01667; 2408.06153; 2503.11769; 2504.08921; 2502.05259; 2401.04776; 2303.04790; 2406.19375; 1908.00993; 2312.08423; 1908.10883; 2509.09665; 2603.09880; 2510.23823; 2606.26831; ESA Gaia DR4 page (cosmos.esa.int/web/gaia/data-release-4); github.com/PantheonPlusSH0ES/DataRelease.
