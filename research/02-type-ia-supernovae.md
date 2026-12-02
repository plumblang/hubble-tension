# 02 — Type Ia supernovae as the 2nd/3rd rung of the H0 ladder

Scope: the SN Ia rung *inside the distance ladder* (calibrator ↔ Hubble-flow transfer of M_B, the intercept a_B, H0),
not SN cosmology for w(z) (covered by the separate compilation survey). Dated 2026-11-30.

Conventions: "R22" = Riess et al. 2022, arXiv:2112.04510 (ApJL 934 L7). "P+" = Pantheon+ (Scolnic+22
arXiv:2112.03863; Brout+22 arXiv:2202.04077). Numbers I recomputed from public files are marked **[recomputed]**
(scripts and downloads under the session scratchpad; nothing was written to the Plumb repo). Anything I could not
check against a primary source is marked **UNVERIFIED**.

---

## 1. Role in the ladder DAG

```text
 rung 0 geometry           rung 1 primary indicators           rung 2 (SN calibrators)          rung 3 (Hubble flow)
 ─────────────────         ─────────────────────────           ───────────────────────          ────────────────────
 N4258 maser μ  ─┐         Cepheid PL (M_H^W, b_W, Z_W)  ─┐    m_B,i^0 = μ_0,host(i) + M_B^0     m_B,k^0 = M_B^0 − 5 log H0
 LMC DEB μ      ─┼──────▶  TRGB M_I / M_F090W            ─┼──▶  (Eq. 3 R22)                      + 5 log[c z_k {q0, j0}] + 25
 MW parallaxes  ─┤         JAGB M_J                      ─┘        │                             (Eq. 4–5 / 17 R22)
 SMC DEB (Δ)    ─┘                                                 ▼                                   │
                                     μ_host (37 values + full cov, Fig. 16 R22)   ──▶  M_B^0  ──────────┼──▶ H0
                                                                                                        │
                       uncalibrated SN Hubble-diagram shape (0.023<z<2.3)  ──▶  q0, Ω_m, w(z)  ──▶ (inverse ladder)
```

What flows **in**: host distance moduli μ_0,host (and their covariance) from the Cepheid/TRGB/JAGB rung; these are
*inferences* conditioned on anchor geometry and PL/TRGB calibration.

What flows **out**:
- **M_B^0** — the fiducial standardized SN Ia absolute magnitude. It is *standardization-specific*: −19.253 ± 0.027
  for P+ (SALT2-B22 + BS21 scatter + BBC; R22 §5), −19.214 ± 0.037 for original Pantheon with R21 Cepheids
  (Efstathiou 2021, arXiv:2103.08723, Eq. 6), CSP/SNooPy B-band zero point P0 = −19.18 ± 0.04 (Freedman+25,
  arXiv:2408.06153, Table 4). These are **not** interchangeable observables (different ObservableRole).
- **a_B** — intercept of the m–z relation, a_B = log cz{1 + ½(1−q0)z − ⅙(1−q0−3q0²+j0)z²} − 0.2 m_B^0 (R22 Eq. 4);
  R22 baseline a_B = 0.714158 (Table 5, fit 1). Then log H0 = 0.2 M_B^0 + a_B + 5 (Eq. 5).
- **5 log H0** — the last element of the GLS parameter vector q; R22: 5 log H0 = 9.318 ± 0.031 → H0 = 73.04 ± 1.04.
- **Uncalibrated shape**: the same standardized m_B over 0.01 < z < 2.26 constrains E(z) (or q0) up to the degenerate
  combination M_B − 5 log H0. This is the hook for the *inverse ladder*: BAO (+ r_d from CMB/BBN) calibrates absolute
  D(z), SNe transfer it down to z → 0, predicting M_B (Efstathiou 2021: M_B = −19.387 ± 0.021, Table 1;
  Camarena & Marra 2021, arXiv:2101.08641) — the "M_B tension" framing (§7).

Key structural fact: in SH0ES the 2nd and 3rd rungs are **not** separable — R22 solves Eqs. (1)–(5) simultaneously
because P+ SN magnitudes in calibrators and Hubble flow share systematic covariance (survey zero points, scatter
model, MW extinction, …). Any Plumb encoding that treats "M_B from calibrators" and "a_B from Hubble flow" as
independent measurements silently drops off-diagonal covariance (empirically small for H0: H0DN variant V27, which
ignores off-diagonal SN covariance, moves H0 by −0.09; arXiv:2510.23823 Table 4).

---

## 2. Key measurements

| Quantity | Value ± stat ± sys | Units | Reference | N |
|---|---|---|---|---|
| H0, SH0ES baseline (Cepheid–SN) | 73.04 ± 1.01 (fit) → ± 1.04 incl. 0.3 variant sys | km/s/Mpc | R22 Eq. 10, Table 5 fit 1 | 42 SNe / 37 hosts; 277 HF rows |
| 5 log H0 | 9.318 ± 0.031 | mag | R22 §5 | — |
| M_B^0 (P+ standardization) | −19.253 ± 0.027 | mag | R22 §5 | 42 |
| a_B | 0.714158 | — | R22 Table 5 fit 1 | 277 |
| b_W, Z_W, M_H,1^W | −3.299 ± 0.015, −0.217 ± 0.046, −5.894 ± 0.017 | mag/dex, mag | R22 §5 | 3445 dof |
| ΔμN4258, ΔμLMC (nuisances) | −0.013 ± 0.022, 0.010 ± 0.019 | mag | R22 §5 | — |
| H0 with high-z SNe, q0 free | 73.30 ± 1.04; q0 = −0.51 ± 0.024 | km/s/Mpc | R22 §5.2, Fig. 17 | +0.15<z<0.8 |
| H0 SH0ES + TRGB (EDD / CCHP) | 72.76 ± 0.95 / 72.29 ± 0.94 | km/s/Mpc | R22 Table 5 fits 31, 32 | 46 SNe |
| H0, 4 anchors (+SMC) | 73.17 ± 0.86 | km/s/Mpc | Breuval+24, arXiv:2404.08038 | 42 |
| H0, HST+JWST Cepheids | 73.49 ± 0.93 | km/s/Mpc | Riess+25, arXiv:2509.01667 | 19 JWST hosts (24 SNe) + 37 HST hosts |
| H0, Cepheids + all TRGB | 73.18 ± 0.88 | km/s/Mpc | Riess+25, arXiv:2509.01667 | 55 SNe (abstract count; overlap UNVERIFIED) |
| JWST-only, 3 methods (SH0ES+CCHP data) | 72.6 ± 2.0 (Ceph 73.4 ± 2.1, JAGB 72.2 ± 2.2, TRGB 72.1 ± 2.2) | km/s/Mpc | Riess+24, arXiv:2408.11770 | ~¼ of HST sample, N4258 only |
| HST−JWST Cepheid distance offset | −0.01 ± 0.03 | mag | Riess+24, arXiv:2401.04773 | 5 hosts / 8 SNe |
| TRGB complete sample | 72.1–73.3 ± 1.8 | km/s/Mpc | Li+25, arXiv:2504.08921 | 35 hosts |
| JAGB (JWST, all measures) | 73.3 ± 1.4 ± 2.0 | km/s/Mpc | Li+25, arXiv:2502.05259 | 15 hosts / 18 SNe |
| CCHP TRGB (HST+JWST) | 70.39 ± 1.22 ± 1.33 ± 0.70 (σ_SN) | km/s/Mpc | Freedman+25, arXiv:2408.06153 | 24 SNe (N_eff ≈ 21); CSP HF 287–291 |
| CCHP TRGB JWST-only | 68.81 ± 1.79 ± 1.32 | km/s/Mpc | ibid. | 11 SNe / 10 hosts |
| CCHP JAGB JWST-only | 67.80 ± 2.17 ± 1.64 (text ±1.49 stat; inconsistent) | km/s/Mpc | ibid., Table 4 | 8 SNe / 7 hosts |
| CCHP with P+ HF (M_B rescaled to N4258) | 69.29 (TRGB), 68.80 (JAGB) | km/s/Mpc | ibid. §X.5 | 277 |
| H0DN consensus baseline | 73.50 ± 0.81 (V00); "everything" 73.99 ± 0.70 | km/s/Mpc | H0DN, arXiv:2510.23823, Table 4 | 55 SN calibrators |
| H0DN SN-variant spread | P+ 73.50; CSP-SNooPy 73.35 ± 0.96; BayeSN 73.82 ± 1.07; SALT3 73.45 ± 0.81; H-band 72.46 ± 1.10; J 72.71 ± 1.16; no SNe 73.43 ± 1.80 | km/s/Mpc | ibid. V22–V26, V13 | — |
| P+ & SH0ES, flat ΛCDM | 73.6 ± 1.1 | km/s/Mpc | Brout+22, arXiv:2202.04077, Table 3 | 1701 LCs |
| CSP-I/II all calibrators (B / H) | 71.76 ± 0.58 ± 1.19 / 73.22 ± 0.68 ± 1.28 | km/s/Mpc | Uddin+23, arXiv:2308.01875 | — |
| BayeSN opt+NIR (Ceph / TRGB) | 74.82 ± 0.97 ± 0.84 / 70.92 ± 1.14 ± 1.49 | km/s/Mpc | Dhawan+23, arXiv:2211.07657 | 41 SNe/37 hosts; 18/15; 67 HF |
| Spectroscopic-similarity (SIP) | 73.01 ± 0.92 (cov rescale) → 73.29 ± 0.90 | km/s/Mpc | Murakami+23, arXiv:2306.00070 | R22 sample |
| Two-population (stretch/dust) | 70.59 ± 1.15; conservative 71.45 ± 1.03 | km/s/Mpc | Wojtak & Hjorth 25, arXiv:2506.22150 | P+ |
| Blue SNe only | 70 ± 2.1 and 70.3 ± 3.0 | km/s/Mpc | Gall+24, arXiv:2411.05642 | ~6 calibrators |
| ZTF DR2 HF + SH0ES calibrators | 71.6 ± 1.5 (flat q0); 72.3 ± 1.1 (P+ Ω_m prior) | km/s/Mpc | Karchev+26, arXiv:2610.36051 | 772 ZTF; 42 cal. **Disputed**, see §7 |
| SN "twins" | 72.38 ± 1.54 ± 1.33 | km/s/Mpc | Ruiz-Lapuente+25, arXiv:2512.02391 | 12 HF |
| Two-rung (no HF SNe) | 73.1 +2.6/−2.3 | km/s/Mpc | Kenworthy+22, arXiv:2204.10866 | 35 hosts, cz < 3300 |
| Inverse-ladder M_B | −19.387 ± 0.021 | mag | Efstathiou 21, arXiv:2103.08723 Table 1 | Pantheon+BAO |
| Inverse-ladder M_B injected into SH0ES y | −19.401 ± 0.027 → H0 = 70.5 ± 0.7 | mag | Perivolaropoulos & Skara 22, arXiv:2208.11169 Table 2 | public R22 files |
| SH0ES-calibrated M_B priors (R22) | Pantheon −19.2478 ± 0.0294; DES-3YR −19.2432 ± 0.0245 | mag | CalPriorSNIa README (Camarena & Marra) | — |
| P+ Tripp coefficients (BS21 baseline) | α = 0.148(4), β = 3.09(4), γ = −0.003(7) | —, —, mag | Brout+22 Table 2 (read via ar5iv) | 1701 LCs |

Error budget (R22 Table 7, % in H0): σ_SN/√n (calibrator SN scatter) 0.9; σ_m–z (HF intercept) 0.4; P–L in hosts 0.4;
all-anchor 0.7; analysis variants 0.3; total 1.35. The SN rung's dominant term is the *number of calibrators*, not
SN systematics. Calibrator–Cepheid dispersion 0.130 mag vs HF Hubble-residual dispersion 0.135 mag (R22 §5).

---

## 3. Public data products

### 3.1 Pantheon+SH0ES DataRelease (primary target for re-derivation)

`https://github.com/PantheonPlusSH0ES/DataRelease`, HEAD `c447f0fea703fcd0fff57de5000947b5ca81286b`
(2022-12-21). **No license file** (`license: null` via GitHub API) — redistribution terms unclear; pin by hash, do
not vendor. Repo ≈ 516 MB, 3223 tree entries.

**`SH0ES_Data/` — the R22 GLS system (R22 §2.1, Eq. 6; README dated 2022-05-19)**

| File | Size (B) | sha256 | Content |
|---|---|---|---|
| `ally_shoes_ceph_topantheonwt6.0_112221.fits` | 17 280 | `10bb034ca3fff53f6625c9fe47ebd054b37ef45d1140af1c766831cfa6871433` [recomputed] | y, float32 BE, NAXIS1 = 3492 |
| `alll_shoes_ceph_topantheonwt6.0_112221.fits` | 659 520 | `9a2ce872dd20ed4fdf5005ce62a805d3eefbbb0b20b0c614013e7c0094009db8` [recomputed] | L, float32, NAXIS1 = 3492, NAXIS2 = 47 → numpy shape (47, 3492); model = qᵀL |
| `allc_shoes_ceph_topantheonwt6.0_112221.fits` | 48 781 440 | `a42778672d25df7a559bd2949b1e412b99b2e35dd9a36895f6b38828be019172` (Git-LFS oid = content sha256) | C, 3492 × 3492 float32. **Git LFS**: `raw.githubusercontent.com` returns a 133-byte pointer; fetch from `media.githubusercontent.com/media/PantheonPlusSH0ES/DataRelease/main/SH0ES_Data/…` (verified 48 781 440 B, not downloaded) |
| `lstsq_results.txt` | 721 | — | 47 rows "value σ", used only as MCMC prior centre |
| `MCMC_utils.py`, `run_mcmc.py`, `read_chains_example.py` | — | — | emcee wrapper; χ² = rᵀC⁻¹r with r = y − θ·L |
| `table2.tex` + `table2.README` | 329 678 | — | R22 Table 2 Cepheid data; README warns *not* to refit from it (no off-diagonals) |
| `R22_orig19_NIR.out`, `optical_wes_R22_for19fromR16.dat` (+ `.wm31`) | ~130 k | — | R16-style 19-host subsets |

Exact structure of the released system **[recomputed from y, L; cross-checked against Perivolaropoulos & Skara 2022,
arXiv:2208.11169 §2.1 and Table 2, who reproduce 73.04 ± 1.04 from these files]** (0-based indices):

Parameters q (47):

| idx | parameter | lstsq/P&S value |
|---|---|---|
| 0–36 | μ_0 of 37 SN hosts (M101 first, …, U9391) | e.g. M101 29.16 |
| 37 | Δμ_N4258 | −0.01 |
| 38 | M_H,1^W | −5.89 |
| 39 | Δμ_LMC (SMC tied to it via differential DEB) | 0.01 |
| 40 | μ_M31 | 24.37 |
| 41 | Δb_W (add b_W⁰ = −3.285 per README; −3.286 per P&S) | −0.013 |
| 42 | M_B^0 | −19.25 |
| 43 | Z_W | −0.22 |
| 44 | dummy X (only an external row y = 0, σ ≈ 1e-9; undocumented in R22, confirmed by Riess to P&S) | 0 |
| 45 | Δzp (ground-vs-HST zero point, LMC/SMC ground Cepheids) | −0.07 |
| 46 | 5 log H0 | 9.318 |

Rows y (3492), identified by L's sparsity pattern:

| rows | n | L columns used | meaning | y range |
|---|---|---|---|---|
| 0–2149 | 2150 | host_i, 38, 41 (log P−1), 43 ([O/H]) | Cepheids in SN hosts, m_H^W − b_W⁰(log P−1) | 22.3–29.9 |
| 2150–2592 | 443 | 37, 38, 41, 43 | N4258 Cepheids, m_H^W − μ_N4258(geom) | −7.1 to −4.5 |
| 2593–2647 | 55 | 38, 40, 41, 43 | M31 Cepheids | 18.2–18.8 |
| 2648–3060 | 413 | 38, 39, 41, 43, 45 | ground LMC (270) + SMC (143, [O/H] = −0.70) | −6.2 to −5.5 |
| 3061–3129 | 69 | 38, 39, 41, 43 | HST LMC Cepheids ([O/H] = −0.29) | −6.0 to −5.7 |
| 3130–3206 | 77 | host_i, 42 | **SN calibrator light-curve rows** (42 SNe, 37 hosts; survey duplicates kept) | 9.75–15.3 |
| 3207–3208 | 2 | 38 | MW parallax constraints on M_H,1^W (HST-FGS/HST-scan; Gaia EDR3) | −5.80, −5.90 |
| 3209–3214 | 6 | 43; 44; 45; 41; 37; 39 | external constraints Z_W (y = −0.215), X, Δzp, Δb_W, Δμ_N4258, Δμ_LMC (y = 0) | — |
| 3215–3491 | 277 | 42 (+1), 46 (−1) | **HF SN rows**: m_B^0 − 5 log[c z{q0,j0}] − 25 = M_B^0 − 5 log H0 | −29.2 to −28.1 |

dof = 3492 − 47 = 3445 = R22 Table 5 fit 1 N. Solution: q̂ = (LᵀC⁻¹L)⁻¹LᵀC⁻¹y, Σ_q = (LᵀC⁻¹L)⁻¹; H0 from q̂[46]
and √Σ_q[46,46] (R22 below Eq. 6). The 0.3 km/s/Mpc variant systematic (R22 §6.14) is added in quadrature *outside*
C — that is the "± 1.04" vs "± 1.01".

Traps found in the release:
- **q0 = −0.55, j0 = 1 are baked into y** (rows 3215–3491). Re-deriving H0 under any other H(z) requires rebuilding
  those rows from m_B and z, which the GLS files do not contain.
- `lstsq_results.txt` gives 5 log H0 = 9.32599 → H0 = 73.32, *not* the paper's 9.318 (73.04); host μ's also differ at
  the 0.01 mag level. It is a prior centre, not the solution. Do not pin it as a target. **[recomputed]**
- **The 277 HF rows are 277 light curves of 238 unique SNe** (30 SNe observed by >1 survey); the 77 calibrator rows
  are 43 CIDs = 42 SNe (2005df and 2005df_ANU are one object). R22's "277 SNe Ia" is a row count. **[recomputed from
  Pantheon+SH0ES.dat flags]**
- The GLS y (dated 2021-11-22) and the later Pantheon+SH0ES.dat are **different versions**: sorted HF rows rebuilt from
  `.dat` (m_b_corr, zHD, q0 = −0.55, j0 = 1) differ from y by up to 0.018 mag (mean −0.0076); calibrator rows by up
  to 0.055 mag (mean −0.0054). The unweighted differential is 0.002 mag in 5 log H0 (~0.07 km/s/Mpc). **[recomputed]**
  A Plumb artifact must pin one version and must not mix them.
- External-constraint weights (rows 3207–3214) live only in diag(C); identities of rows 3209/3212 (priors on Z_W,
  Δb_W) are inferred from sparsity and P&S, and their σ's are UNVERIFIED until C is read.

**`Pantheon+_Data/4_DISTANCES_AND_COVAR/`**

| File | Size (B) | Notes |
|---|---|---|
| `Pantheon+SH0ES.dat` | 579 283 (sha256 `1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8` [recomputed]) | 1701 rows × 47 cols, whitespace. Key cols: `zHD` (CMB + PV corrected), `zCMB`, `zHEL`, `m_b_corr` (Tripp + bias corrected), `MU_SH0ES`, `CEPH_DIST`, `IS_CALIBRATOR`, `USED_IN_SH0ES_HF`, SALT2 `x1,c,mB,x0` + covariances, `VPEC/VPECERR`, `MWEBV`, `HOST_LOGMASS`, `biasCor_m_b`, `biasCor_m_b_COVSCALE`, `biasCor_m_b_COVADD` |
| `Pantheon+SH0ES_STAT+SYS.cov` | 33 284 960 | text; line 1 = N (1701), then N² values row-major. Includes Cepheid-host covariance in the calibrator block (README) |
| `Pantheon+SH0ES_STATONLY.cov` | 31 827 416 | stat only; includes intrinsic-scatter off-diagonals for duplicate LCs |
| `sytematic_groupings/Pantheon+SH0ES_122221_{BS21,C11,G10,SCATTERMOD,CALIB,CSP_RECAL,HSTCALSPEC,JLA_SALT2,MASSSTEP,MWCOLORLAW,MWEBV,SPECEFF,VPEC,ZSHIFT}.cov` | ~32–33 MB each | per-source covariances. Whether each is "stat + group" or "group only" is UNVERIFIED (sizes suggest dense full matrices) — must be checked before mapping groups to Plumb nuisances |

`5_COSMOLOGY/cosmosis_likelihoods/Pantheon+SH0ES_cosmosis_likelihood.py`: keeps rows with `zHD > 0.01` or
`IS_CALIBRATOR` (1657 rows [recomputed]); calibrator "theory" = `CEPH_DIST`, HF theory = 5 log10[(1+zHD)(1+zHEL) D_A(zHD)] + 25;
model + M. This is the **compressed two-rung → three-rung** route (Brout+22): host μ from rungs 0–1 enter as fixed
theory with their covariance added to the SN covariance. Chains for Flat/Λ/w/w0wa ± SH0ES in `5_COSMOLOGY/chains/`.
Also: `1_DATA/all_redshifts_PVs.csv` (279 kB; Carr+22 redshifts, Peterson+22 PVs), `2_CALIBRATION/` (SNANA kcor FITS
for Fragilistic), `3_SALT2/SALT2_B21trained_withsys/` (10 retrained surfaces), `6_SIMULATIONS/` (BBC sims).

R22 promises "SN-independent host distances and their covariance matrix at pantheonplussh0es.github.io" (§5.2);
that 37-vector + 37×37 cov is the cleanest rung-2 output to stack on. Location of the file not verified (UNVERIFIED).

#### Calibrator-only refit and covariance with the excised sample (2026-12-02)

The 3,215-row fit retains the first 46 columns of the R22 design and the principal covariance of those rows. It gives $M_B=-19.25180737$ mag with variance $0.00085508396$ mag². Removing the flow equations increases the formal standard error from 0.02889869 to 0.02924182 mag. In the full fit the sum of the absolute flow-row coefficients of the linear $M_B$ estimator is 0.31218992. The 77 × 277 R22 calibrator–flow covariance block has 21,329 nonzero entries. [Released equation system](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/SH0ES_Data)

The excision removes all light curves of each flagged CID, then applies $z_{HD}>0.01$. Of the 1,228 retained Pantheon+ CIDs (1,298 rows), zero are among the 43 calibrator or 238 flow CIDs. DES-Dovekie shares 116 literal CIDs with the flagged flow sample, 223 with the retained sample and zero with the flagged calibrators. These are release-table intersections. The anonymous R22 FITS indices do not identify individual CIDs. [Reproducible intersection and covariance calculations](../scripts/r22_dependence.py)

Let $P$ be the retained Pantheon+ common magnitude offset at fixed distance-redshift shape. Its GLS uncertainty is 0.00425645 mag. For any linear summary $P=v^T m$, positivity of the joint covariance requires $|\mathrm{Cov}(M_B,P)|\leq\sigma_{M_B}\sqrt{v^TC_{PP}v}$. For this offset, the calibrator-only bound is $1.24467\times10^{-4}$ mag². If every non-SN ladder equation has zero cross-covariance with Pantheon+, only the 77 SN coefficients contribute. Substituting their variance contribution $w_{SN}^TC_{SN}w_{SN}=0.000314103$ mag² gives a tighter bound of $7.54368\times10^{-5}$ mag². The script also gives the bounds for each of the 20 bins. No R22-to-Pantheon+ covariance sign or point estimate follows from those bounds.

One can measure a cross-block entirely inside the Pantheon+ release. Fit a common absolute magnitude to the 77 values of `m_b_corr - CEPH_DIST` using their STAT+SYS principal covariance (which includes host-distance uncertainties). Project the released calibrator-to-retained block with those GLS weights and the retained 20-bin weights. This gives $M_B=-19.24888454\pm0.03010569$ mag with $\mathrm{Cov}(M_B,P)=-1.4866150\times10^{-6}$ mag². The 21 × 21 covariance of this compressed vector is positive definite. This calculation describes the Pantheon+ host-distance likelihood. Transferring its cross-block to the November R22 FITS refit would require a source-aligned cross-release covariance or shared systematic responses. [Pantheon+ data and covariance definition](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/README) · [Author likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py)

To regenerate the calibrator magnitude, variance and 1 × 20 nominal cross-covariance, run the command below with the pinned source files. The projection checks its 20-bin marginal against the supplied covariance, lifts all 21 estimates back onto the 1,701 original rows, and checks the serialized joint covariance for positive definiteness.

```sh
python scripts/r22_dependence.py .cache/upstream --retained-cov ../plumb/std/data/pantheon_disjoint_cov.csv --output .cache/pantheon-calibration
```

For the Hoyt low-redshift sensitivity, both source files have 1,701 rows in the same order. Three CID strings use alternate spellings. All numerical fields other than `m_b_corr` agree, including the flags, redshifts and Cepheid distances. All 77 calibrator magnitudes agree. Of the 114 shifted magnitudes, 61 survive the identical 1,298-row cut. The retained bin design and calibrator weighting therefore agree under Hoyt's prescription to hold the published STAT+SYS covariance fixed. The same 1 × 20 cross-block then applies. The nominal and Hoyt factors are alternative reductions of the same events. [Hoyt correction and covariance prescription](https://github.com/tjhoyt/panplus_CorrectedLowZ/blob/59ccc4bbee7764094840477f5fee7b00d44ed645/README.md#covariance-matrix) · [Source-row checks](../scripts/project_pantheon.py)

### 3.2 Other products

| Product | URL / access | Format | Notes |
|---|---|---|---|
| CSP-I DR3 light curves | Krisciunas+17; csp.obs.carnegiescience.edu (UNVERIFIED URL) | ASCII | CSP-II individual LCs "in preparation" (Suntzeff+26 per H0DN A.3.1) — CCHP HF not fully public |
| CCHP SNooPy fits | Uddin+23 (arXiv:2308.01875) tables | ASCII | max_model params |
| ZTF SN Ia DR2 | Rigault+25, arXiv:2409.04346 (A&A special issue) | LC tables | 3628 LCs; volume-limited z < 0.06. **Absolute calibration vs SH0ES calibrators not established** (Rigault+26 comment, arXiv:2611.07794). DR2.5 (~3500 SNe) planned 2025, DR3 (~8000) fall 2026 per ZTF cosmo slides — not released as of this note |
| DEBASS DR0.5 | Sherman+25 arXiv:2508.10878; Acevedo+25 arXiv:2508.10877 (ApJ 996, 7) | LC tables | 77 SNe (62 cosmology), DECam, 0.001<z<0.08; DES/PS1 tertiary agreement 10 mmag. Full sample >400 (>500 observed) |
| Foundation DR1 | Foley+18 / Jones+19 | — | already inside P+ (IDSURVEY 150) |
| BayeSN H0 inputs | Dhawan+23 | — | 67 HF, opt+NIR |
| H0DN network | arXiv:2510.23823 | — | no SN data repository URL given |

---

## 4. Systematics catalogue

R22 variant shifts are quoted relative to fit 2 (global 3.3σ clip, H0 = 73.19), the reference R22 itself uses in §6.
Δ in mag is the effective shift of the calibrator–HF magnitude difference; ΔH0 ≈ 0.461 × Δ(mag) × H0 ≈ 34 km/s/Mpc per mag.
"Kind" = proposed Plumb assumption kind. "Encoding" = Gaussian `nuisance` (pooled by symbol) vs `bounded` (deterministic,
never in quadrature) vs `conditioned on` (model-dependent transform).

| Systematic | Typical size | ΔH0 (km/s/Mpc) | Encoding | Shared by / cancels between | Kind |
|---|---|---|---|---|---|
| Survey photometric zero points (Fragilistic, 25 systems/105 filters) | 5–25 mmag per filter | ≤ 0.2 (Brout+22b arXiv:2112.03864; Brownsberger+21 arXiv:2110.03486); 0.06 for 25 mmag, 0.15 for 0.1 mag (R22 §6.10) | `nuisance` per (survey, filter), cov from Fragilistic fit | **Cancels** to the extent calibrators and HF come from the same survey: calibrator LCs span 13 surveys (CSP 11, LOSS2 13, SOUSA 12, LOWZ 9, LOSS1 7, CfA* 17, Foundation 4, CNIa0.02 4); HF adds SDSS 37, PS1MD 20 with **no** calibrators [recomputed]. Non-cancelling for SDSS/PS1 rows | CalibrationAndInstrument |
| Single-survey HF vs mixed calibrators (CCHP: CSP HF, heterogeneous calibrators) | 25 mmag realistic | 0.8 expected (Brownsberger+21 via R22 §6.10); CSP-only HF lowers SH0ES H0 by 0.5 (R22 §6.10) | `nuisance` that does **not** cancel | breaks the "same survey both rungs" premise | CalibrationAndInstrument |
| HST CALSPEC fundamental scale | ~1.5% over 4000 Å (Brout+22b) | small; sub-group `HSTCALSPEC` | `nuisance`, shared globally (also with Cepheid HST photometry? — no, SN optical vs WFC3 NIR, separate) | colour-dependent, partially cancels | CalibrationAndInstrument |
| SALT2 surface (B22 retrain vs JLA) | model choice | ≲0.1 (sub-group `JLA_SALT2`; H0DN SALT3 variant −0.05) | **`bounded`** envelope over model alternatives (not Gaussian) | fully shared; cancels to first order if x1, c distributions match | StatisticalModel |
| Intrinsic-scatter model (BS21 dust vs G10/C11 monochromatic) | model choice | +0.35 (R22 fit 55: 73.54 vs fit 2 73.19) | **`bounded`** (model alternatives); P+ encodes as Gaussian cov (`SCATTERMOD`, `BS21`, `C11`, `G10`) — Plumb must not | shared; affects bias corrections differently for calibrators (bright, low-z) vs HF | StatisticalModel |
| Dust2Dust parent-distribution parameters | 12 params | σ = 0.145 (Popovic+21 arXiv:2112.04456) | `nuisance` (fit posterior) | shared | StatisticalModel |
| Colour–luminosity β, R_V variation by host mass (BS21) | β = 3.09 ± 0.04 | coupled to c-distribution mismatch: Δc̄(cal − HF) = +0.008 [recomputed, row-weighted] → β Δc ≈ 0.024 mag if β were wrong by 100%; real sensitivity ∝ δβ·Δc̄ | `nuisance` (α, β) shared | cancels only if colour distributions match; calibrator Cepheid hosts are dusty late types | StatisticalModel / PhysicalOntology (dust law) |
| Host-mass step γ | P+ γ = −0.003 ± 0.007 (BS21 absorbs it); classic 0.05–0.07 | calibrators 65% log M>10 vs HF 47% (unique SNe) [recomputed] → 0.05 × 0.18 ≈ 0.009 mag ≈ 0.3 if a classic step were real and unmodelled. R22: HF log M>10 only → 72.97 (fit 37, −0.22); calibrators log M>10 only → 73.54 (fit 40, +0.35) | `nuisance` γ shared by symbol; step location/width `bounded` | does **not** cancel when mass distributions differ | PhysicalOntology (population) / StatisticalModel |
| Local sSFR / age step | 0.163 ± 0.029 mag (Rigault+20 arXiv:1806.03849) | claimed ~−3% historically; P+/SH0ES spiral-only HF matching is the countermeasure | `nuisance` or scenario | calibrators are all star-forming spirals; HF restricted to Sa–Sd, i<75° (R22 §6.8) | PhysicalOntology |
| Two stretch populations / R_B ≈ 4 for one population | — | −1.6 to −2.5 (Wojtak & Hjorth 25) | competing model; `conditioned on` population model | calibrator vs HF population mixing | PhysicalOntology |
| HF host-type selection | — | all host types: +0.13 (fit 33, 482 SNe) | `select` stage on HF | defines HF subpopulation | StatisticalModel |
| Light-curve quality cuts | \|c\| ≤ 0.15, \|x1\| < 2, first obs ≤ +5 d, σ_μ ≤ 0.2, 3.5σ clip (R22 §6.8) | — | `select` stages, identical on both rungs (calibrators were *selected by distance*, not by these cuts — UNVERIFIED whether all cuts apply to calibrators) | must be identical | StatisticalModel |
| Selection bias / BBC δ_bias | mean biasCor: calibrators −0.0041, HF −0.0058 mag [recomputed, row-weighted] → differential 0.0017 mag ≈ 0.06 | `conditioned on` sims (fiducial flat ΛCDM Ω_m = 0.3, w = −1; Brout+22) + `SPECEFF` nuisance | partly shared | StatisticalModel |
| Malmquist on calibrators | calibrators are volume-limited z ≤ 0.011 (40 of 42; R22 §6.9) | fit 38 (drop 1999dq, 2007A, i.e. strictly z ≤ 0.011): +0.11 | `select` by distance not flux; must not get flux-limited bias correction | — | StatisticalModel |
| Peculiar velocities (2M++, Carrick+15 β = 0.431 + V_ext; group z) | σ_v = 250 km/s per SN (VPECERR median 250 [recomputed]) | CMB-frame only: −0.5 (fit 57: 72.70 vs fit 2 73.19); 2MRS instead: −0.05 (fit 56); residual sys 0.06–0.11 (Peterson+22 arXiv:2110.03487); ignoring PV correlations in ZTF: ~1.0 (Carreres+24 arXiv:2405.20409); CCHP applies none (σ_v = 240) | `conditioned on` flow model (linear theory, f = Ω_m^0.55 in β); PV covariance as Gaussian `noise` with cosmic-variance correlations | HF only (calibrators use μ_host, not z); TRGB sample: PV correction +0.6 (Li+25) | PhysicalOntology (linear growth, galaxy bias) + CalibrationAndInstrument |
| Redshift catalogue errors | RMS Δz ~ 3e-3 on updated 990 SNe | −0.11 (Carr+22 arXiv:2112.01471) | `bounded` or `nuisance` (`ZSHIFT`) | HF only | CalibrationAndInstrument |
| Local void / Hubble bubble | δ < 27% at 5σ on >69 h⁻¹ Mpc; σ_H0 empirical 0.60%, cosmic variance 0.42% (Kenworthy+19 arXiv:1901.08681) | z > 0.06 only: +0.03 (fit 35 vs 33) | `nuisance` (cosmic variance) for monopole; void scenario as `conditioned on` LTB | HF only | PhysicalOntology |
| Cosmography q0 (fixed −0.55) | Δq0 = 0.1 | −0.27% per +0.1 in q0 (≈ −0.2) [recomputed, unweighted over 277 rows]; R22 fit 58 (q0 = −0.52) shows no change at quoted precision | `conditioned on` cosmography; or free `param` with SN-shape constraint | HF only | RegimeApproximation |
| Cosmography j0 (fixed 1) | Δj0 = 0.1 | 1.4e-4 mag → negligible [recomputed] | as q0 | HF only | RegimeApproximation |
| O(z³) truncation of Eq. 4 | ≤ 1.1e-4 mag for z ≤ 0.15 (flat ΛCDM Ω_m = 0.3 as truth); 1.2e-3 at z = 0.3; 0.03 at z = 0.8 [recomputed] | < 0.01 for z ≤ 0.15 | **`bounded`** (deterministic remainder; bound itself conditioned on a snap-parameter premise) | HF only | MathematicalPremise |
| Heliocentric vs CMB (1+z) factor in D_L | (1+zHEL)/(1+zCMB) up to ~1.002 → ≤ 0.004 mag per SN, dipolar | ~0 on average; whether R22 y includes it: UNVERIFIED (rebuild with/without differs by 3e-4 mag in mean) | `transform` | HF only | MathematicalPremise |
| MW extinction E(B−V), colour law | `MWEBV`, `MWCOLORLAW` groups | small | `nuisance` | shared (all-sky) | CalibrationAndInstrument |
| SN Ia sample variance (σ_int ≈ 0.10–0.13 mag) | per-SN | 0.9% via σ_SN/√42 (R22 Table 7) | `noise` | independent per SN, but duplicate-survey LCs correlated | StatisticalModel |
| Pantheon+ cov overestimate | ~7% in SH0ES parameter space | −0.03, error 0.92 (Murakami+23) | StatisticalModel premise | — | StatisticalModel |
| Calibrator sample selection (CCHP vs SH0ES) | 24 vs 35 TRGB hosts | 11 non-CCHP hosts alone → 74.1 vs 70.4 (Li+25) | not a systematic per se: a `select` over calibrators that must be frozen in a `scope` before evaluation | — | StatisticalModel |

Encoding note (rule 6): P+ STAT+SYS is Σ_k (∂μ/∂p_k)(∂μ/∂p_k)ᵀ σ_k² over *all* systematics, including discrete model
choices (scatter model, SALT surface, PV map) with σ = "full shift". That turns deterministic model-choice
envelopes into Gaussian variance. The grouping files are what make a split possible; the STAT+SYS matrix as a single
artifact cannot.

---

## 5. Circularity and conditioning traps

1. **Fiducial cosmology in BBC bias sims.** δ_bias is computed from SNANA sims in flat ΛCDM (Ω_m = 0.3, w = −1;
   Brout+22). At z < 0.15 the cosmology dependence is weak, but it is formally an `inference ... conditioned on
   fiducial_lcdm_sims` (same shape as the DESI template conditioning in `examples/cosmology/desi_bao.plumb`). Using
   P+ m_b_corr to *test* ΛCDM at low z is a mild epistemic cycle; for H0 the differential calibrator–HF bias
   (~0.002 mag) bounds its impact.
2. **q0/j0 in the HF intercept.** q0 = −0.55 is described as "historically a good fit to high-z SNe" (R22 §5.2
   footnote 7: "also the expectation for a consensus ΛCDM with Ω_M = 0.3"). Taking it from the *same* P+ SNe and then
   using H0 to test late-time models double-counts SN shape — the Efstathiou/Camarena–Marra objection. With q0 baked
   into y, a Plumb `compare` of a non-ΛCDM H(z) against "H0 = 73.04" is invalid; it must use the M_B (or rebuilt-y)
   form. The graph pass should flag: SH0ES-H0 consumed by a bridge whose theory changes H(z) at z < 0.15.
3. **Peculiar velocities from a ΛCDM-growth reconstruction.** 2M++ corrections assume linear theory with
   β = f/b and an external bulk flow fitted to the same kind of tracers; f(Ω_m) is model-dependent. zHD is therefore
   conditioned on gravity + galaxy bias. Testing modified gravity at z < 0.05 with zHD-corrected SNe is circular.
4. **SALT2 training set overlap.** The B22-retrained SALT2 surface is trained on low-z LCs that include nearby
   well-sampled SNe; whether specific calibrators (e.g. 2011fe, 2005cf, 1994ae) are in the training set is
   UNVERIFIED. Training on calibrators induces a weak correlation between the model and the M_B calibration; it is
   absorbed only if the `JLA_SALT2`/`CALIB` systematics are propagated through retraining (Brout+22b does this for
   calibration, not for training-set membership).
5. **Calibrator SNe inside the HF/shape sample.** In the cosmosis P+SH0ES likelihood the calibrators enter only via
   CEPH_DIST, but in an SN-only shape fit (z > 0.01 cut) calibrators at z < 0.01 are excluded. Must ensure no SN
   appears both as a calibrator and as a HF/shape point (Plumb: disjointness obligation on axes).
6. **Host-mass/dust standardization fitted on the full sample including calibrators.** α, β, γ and the BS21 dust
   parameters are fit on P+; calibrators are a small fraction, but the standardization is not independent of them.
7. **Inverse-ladder M_B uses SN shape + BAO + CMB r_d.** Feeding Efstathiou's M_B = −19.387 back into the SH0ES GLS
   (as P&S 2022 did → H0 = 70.5 ± 0.7) re-uses the HF SNe that already set a_B: the HF rows and the inverse-ladder
   constraint share SN data. A proper encoding conditions the inverse M_B on the *same* SN axes (shared nuisances)
   rather than appending it as an independent row.
8. **Cepheid-host covariance hidden in the SN covariance.** P+SH0ES STAT+SYS embeds μ_host covariance in the
   calibrator block; combining it with a separate rung-2 μ_host covariance double counts (Plumb P0315).
9. **Standardization-specific M_B.** Comparing M_B across P+, Pantheon, CSP/SNooPy, BayeSN, ZTF-SALT2 without a
   cross-calibration bridge is a role mismatch; the ZTF dispute (§7) is exactly this.
10. **Variant systematic (0.3) added in quadrature.** R22's final ±1.04 adds a dispersion-of-variants term in
    quadrature; many variants are model choices (deterministic). This is a rule-6 tension to record, not fix.

---

## 6. Proposed Plumb encoding sketch (pseudo-.plumb)

Two levels: (A) the R22 GLS system as a single pinned linear inference, re-derivable today with an extension;
(B) a factorised rung-2/rung-3 form that stacks on the Cepheid/TRGB modules and keeps q0/j0, PVs and SN
systematics explicit. Syntax beyond the current examples is flagged `-- GAP`.

### 6A. R22 GLS ladder as a pinned linear system

```plumb
-- SH0ES R22 distance ladder, y = L q (arXiv:2112.04510 §2.1, Eq. 6); DataRelease c447f0fe.
import std.statistics

assumptions RegimeApproximation {
  -- HF rows use D_L = cz[1 + (1-q0)z/2 - (1-q0-3q0^2+j0)z^2/6]/H0 with q0 = -0.55, j0 = 1.
  regime.r22_kinematic_q0j0 "SH0ES HF cosmography (q0 = -0.55, j0 = 1, 0.0233 < z < 0.15)"
  regime.sn_luminosity_universality "Same standardized M_B^0 in Cepheid and Sa-Sd HF hosts"
  regime.bbc_fiducial_lcdm_sims "Bias corrections simulated in flat LCDM (Omega_m = 0.3)"
}

assumption ontology.carrick15_2mpp: PhysicalOntology "2M++ linear-theory peculiar-velocity flows (beta = 0.431)"
assumption calibration.pplus_standardization: CalibrationAndInstrument "Shared SALT2-B22 + BS21 + BBC + Fragilistic chain"
assumption stat.gaussian_ladder: StatisticalModel "Gaussian covariance C including Cepheid background and SN sys"

artifact shoes_rows: Axes                -- 3492-row manifest: block, role, host, survey, CID
  from "data/shoes_r22.axes.json"
  rows 3492

artifact shoes_params: Axes              -- 47 entries; index 44 is the undocumented dummy X
  from "data/shoes_r22_params.axes.json"
  rows 47

artifact shoes_y: Table
  from "data/ally_shoes_ceph_topantheonwt6.fits"
  axes shoes_rows
  rows 3492

artifact shoes_L: Matrix                 -- GAP: rectangular Matrix[shoes_params, shoes_rows]; FITS float32 BE reader
  from "data/alll_shoes_ceph_topantheonwt6.fits"
  axes shoes_params, shoes_rows

artifact shoes_C: Matrix
  from "data/allc_shoes_ceph_topantheonwt6.fits"
  axes shoes_rows

-- The record itself is conditioned: HF rows carry the cosmography and flow model inside y.
inference shoes_ladder: Vector[shoes_rows, mag] {
  value shoes_y["y"]
  noise gaussian(cov = shoes_C) assuming stat.gaussian_ladder
  conditioned on r22_cosmography requires regime.r22_kinematic_q0j0
    valid when rows(shoes_rows["block"] == "hf") and z <= 0.15        -- GAP: row-scoped validity
  conditioned on carrick15_flows requires ontology.carrick15_2mpp
  conditioned on pplus_bbc requires calibration.pplus_standardization, regime.bbc_fiducial_lcdm_sims
  assuming regime.sn_luminosity_universality
}

theory r22_linear_ladder {
  q: Vector[shoes_params, mag]                                         -- GAP: vector-valued params
  assume regime.r22_kinematic_q0j0, ontology.carrick15_2mpp, calibration.pplus_standardization,
         regime.sn_luminosity_universality, regime.bbc_fiducial_lcdm_sims
  predict r22_design {
    shoes.row(row) = linear(shoes_L, q)[row]                           -- GAP: linear prediction from a matrix artifact
  }
}

-- Certify rather than search: the GLS optimum is unique (L full column rank, C SPD), so stationarity
-- L C^-1 (y - L^T q_hat) = 0 is a sufficient optimality certificate checkable by LDLT.
claim r22_gls_optimum: r22_linear_ladder.r22_design attains min chi2 at q = r22_qhat   -- GAP: gls_ldlt kernel + certificate
  by gls_ldlt

def h0_r22 = 10^(r22_qhat[46] / 5) km/s/Mpc                            -- derived, interval-propagated

-- Fixed-point compare is expressible with today's kernel once q is a vector param:
compare r22_baseline: shoes_ladder ~ r22_linear_ladder.r22_design
  at q = r22_qhat                                                      -- 47 published/re-solved values
  accept chi2 <= 3638.0                                                -- ~chi2_3445 99th pct; R22 chi2 = 1.03 x 3445
  expect compared
  by gaussian_ldlt
```

Intended triad (rule 4): **pass** — re-solved q̂ reproduces 5 log H0 = 9.318 ± 0.031 and χ²/dof ≈ 1.03;
**conflict** — append the inverse-ladder row M_B = −19.401 ± 0.027 (P&S 2022) and evaluate at the SH0ES q̂
(χ² jump ≈ ((−19.253 + 19.401)/√(0.027² + 0.027²))² ≈ 15 for one extra dof) → `expect conflict`; **refusal** — a theory
with w0waCDM consuming `shoes_ladder` must be `blocked incompatible_conditioning from regime.r22_kinematic_q0j0`.

### 6B. Factorised rung-2 → rung-3 with explicit kinematics

```plumb
import ladder.cepheid_hosts          -- exports inference mu_host : Vector[sn_hosts, mag] with its 37x37 cov
import std.astronomy.photometry.fragilistic    -- nuisance zp[survey, filter] pooled by symbol

assumption regime.cosmography_low_z: RegimeApproximation "Third-order kinematic D_L expansion for z <= 0.15"
assumption math.snap_bound: MathematicalPremise "|s0| <= 2 gives O(z^3) remainder <= 2e-4 mag for z <= 0.15"

artifact pplus_dat: Table
  from "data/Pantheon+SH0ES.dat"
  rows 1701
artifact pplus_cov_stat: Matrix
  from "data/Pantheon+SH0ES_STATONLY.cov"
  axes pplus_axes

nuisance zp_found_g: mag ~ gaussian(sigma = 0.007 mag)                 -- one per (survey, filter); Fragilistic cov in reality
  assuming calibration.fragilistic_crosscal
nuisance gamma_mass: mag ~ gaussian(sigma = 0.007 mag)                 -- P+ gamma = -0.003(7)

inference sn_calib_mb: Vector[sn_calib_lcs, mag] {                     -- 77 LC rows, 42 SNe
  value pplus_dat["m_b_corr"] where IS_CALIBRATOR == 1                 -- GAP: row filters on artifacts
  shared zp_found_g along pplus_dat["dmb_dzp_found_g"]                 -- response vectors from retraining
  shared gamma_mass along pplus_dat["mass_step_response"]
  bounded scatter_model: abs(delta) <= 1 along pplus_dat["d_scattermod"]   -- BS21 vs G10/C11 envelope, not variance
  noise gaussian(cov = pplus_cov_stat[calib])
  select by_distance z_hel <= 0.011                                    -- volume-limited; no flux-limited bias stage
  conditioned on pplus_bbc requires regime.bbc_fiducial_lcdm_sims
}

inference sn_hf_mb: Vector[sn_hf_lcs, mag] {                           -- 277 LC rows, 238 SNe
  value pplus_dat["m_b_corr"] where USED_IN_SH0ES_HF == 1
  shared zp_found_g along pplus_dat["dmb_dzp_found_g"]                 -- same symbol: cancels in M_B - a_B
  shared gamma_mass along pplus_dat["mass_step_response"]
  bounded scatter_model: abs(delta) <= 1 along pplus_dat["d_scattermod"]
  noise gaussian(cov = pplus_cov_stat[hf] + pv_cov(sigma_v = 250 km/s)) -- GAP: PV covariance constructor
  select truncate observed abs(c) <= 0.15, abs(x1) < 2, host_type in Sa..Sd
  conditioned on carrick15_flows requires ontology.carrick15_2mpp
  conditioned on pplus_bbc requires regime.bbc_fiducial_lcdm_sims
}

theory sn_ladder_kinematic {
  M_B: mag
  H0: km/s/Mpc
  q0
  j0
  mu: Vector[sn_hosts, mag]          -- tied to ladder.cepheid_hosts.mu_host by a shared-parameter edge
  predict sn.calib_m_b(host) = mu[host] + M_B
  predict sn_hf {
    sn.hf_m_b(z) = M_B + 5 * log10(c * z * (1 + (1 - q0) * z / 2 - (1 - q0 - 3 * q0^2 + j0) * z^2 / 6) / (H0 * 10 pc))
  }
}

-- Structural claim: SN data alone constrain only M_B - 5 log10 H0 (cf. free_ruler_scaling in desi_bao.plumb).
claim sn_hf_degeneracy: forall s in (0, inf), invariant sn_ladder_kinematic.sn_hf under (H0, M_B) -> (s * H0, M_B + 5 * log10(s) * 1 mag)
  by exact_scaling

compare ladder_joint: ladder.cepheid_hosts.mu_host, sn_calib_mb, sn_hf_mb ~ sn_ladder_kinematic
  at M_B = -19.253 mag, H0 = 73.04 km/s/Mpc, q0 = -0.55, j0 = 1, mu = ladder.cepheid_hosts.mu_hat
  accept chi2 <= <chi2 quantile>
  by gaussian_ldlt
```

Inverse-ladder hook: a `prediction mb_inverse` derived from `bao ∘ sn_shape` (same SN axes, same nuisance symbols,
`conditioned on` CMB r_d) lets the graph pass find the M_B conflict core {cepheid_hosts.mu_host, sn_calib_mb} vs
{desi_bao, r_d, sn_shape} without an H0 prior ever being formed.

### Language gaps (ranked)

1. **Linear estimation kernel**: `gls_ldlt` returning q̂, Σ_q with a stationarity/residual certificate, plus analytic
   marginalisation (Schur complement) of nuisance parameters. Current `compare` only evaluates χ² at a declared point
   (cf. comment in `examples/cosmology/joint_mean.plumb`).
2. **Vector/matrix-valued theory parameters and linear bridges** from a pinned design-matrix artifact (3492 × 47).
3. **Row-scoped stages**: conditioning, `select`, PV covariance and the truncation bound apply only to HF rows of a
   joint vector; needs per-row role/block metadata on `Axes` and stage scoping by role.
4. **Covariance decomposition**: ingest a published C as stat + named groups so groups map to `nuisance` symbols
   (pooled across rungs) or to `bounded` envelopes; must refuse when a group is model-choice but delivered only as
   Gaussian covariance (rule 6).
5. **Nonlinear derived quantities** (H0 = 10^(q/5)) with validated-interval propagation; asymmetric errors
   (R22: −0.98/+1.03).
6. **Data transforms recorded in the artifact** (y already has 5 log cz{q0,j0} subtracted): a `transform` provenance
   stage that can be inverted to rebuild y under another H(z).
7. **Disjointness / overlap obligations** across axes (same SN in calibrator, HF, shape and SALT training sets).
8. **FITS float32 big-endian and SNANA `.cov` (N then N² lines)** readers in the artifact I/O layer; Git-LFS-aware
   fetch is a tooling concern, not language.
9. **Scope freezing of calibrator selection** (CCHP-24 vs SH0ES-35 TRGB hosts) before evaluation — `scope` exists; it
   needs to range over sample memberships.

---

## 7. What this rung cannot establish; open disputes

Cannot establish:
- **Absolute distance**: SNe transfer a calibration; M_B is undetermined without rung-1 μ_host (exact scaling
  degeneracy, §6B claim). The SN rung cannot test anchor geometry, PL metallicity, or crowding.
- **That M_B^0 is universal** between Cepheid/TRGB hosts and the HF; it can only test consistency of standardized
  residuals within the calibrator–HF overlap in (x1, c, host mass, sSFR). The calibrator set is 42 star-forming spirals.
- **H(z) shape at z < 0.15 independently of the SNe** used for H0, unless HF and shape samples are disjoint.
- **Late-time resolutions**: the HF intercept with fixed q0 is blind to models that change H(z) at z ≲ 0.1; only the
  M_B (or full-shape) formulation tests them (Efstathiou 2021; Camarena & Marra 2021).
- **Cross-survey absolute calibration below ~0.01 mag** without shared calibrators (the ZTF dispute).

Open disputes (2024–2026):
1. **CCHP vs SH0ES (~3 km/s/Mpc).** CCHP 70.39 ± 1.22 ± 1.33 ± 0.70 (TRGB, 24 SNe, CSP HF, no PV model) vs SH0ES
   73.0–73.5. SH0ES attributes ΔH0 ≈ 2.5 to calibrator sample selection (Riess+24 arXiv:2408.11770; Li+25: the 11
   TRGB hosts CCHP did not select give 74.1). CCHP attributes it to Cepheid systematics and notes TRGB/JAGB/P+ with
   N4258-only M_B gives 69.3/68.8. Formalization lever: freeze calibrator membership in a `scope`; compare the same
   SN subsample across indicators (the JWST cross-checks show ~0.03 mag mean distance agreement).
2. **ZTF DR2 H0.** Karchev+26 (arXiv:2610.36051): 71.6 ± 1.5 / 72.3 ± 1.1 with SH0ES calibrators and 772 ZTF SNe.
   Rigault+26 comment (arXiv:2611.07794, 20 authors): the SH0ES-vs-ZTF relative zero point is fully degenerate with
   H0 and not determinable from public data; ZTF absolute calibration not yet cosmology-grade. A search summary
   attributed "up to 0.1 mag → 3.5 km/s/Mpc" to the comment — not on the abstract page, UNVERIFIED. This is a textbook
   case for a Plumb refusal: `blocked unconsumed_bias` / non-identifiable zero point when calibrator and HF share no
   photometric system.
3. **Dust/population modelling.** Wojtak & Hjorth (70.6–71.5), Gall+24 blue SNe (~70, N ≈ 6 calibrators) vs SH0ES
   robustness tests (fit 55 scatter model +0.35; Murakami+23 SIP raises H0). The mean R_B of the "transfer"
   population (~4 vs SH0ES/BS21 effective β ≈ 3.1) is the crux; it is a PhysicalOntology choice, not a covariance term.
4. **Optical vs NIR SNe.** H/J-band variants are lower (H0DN V25 72.46, V26 72.71; Uddin+23 B 71.76 vs H 73.22 —
   opposite ordering between analyses, CSP vs P+ standardization). Not a resolved systematic.
5. **Pantheon+ vs DES-5YR low-z offset (~0.04 mag, Efstathiou 2024 arXiv:2408.07175; Vincenzi+25 arXiv:2501.06664).**
   Irrelevant to the SH0ES H0 intercept at first order (P+ HF only) but central to the inverse ladder's SN shape and
   hence to the M_B-tension significance. DEBASS DR0.5 (uniform DECam low-z) is the intended fix.
6. **Release provenance.** The public GLS (Nov 2021 y) and Pantheon+SH0ES.dat (Dec 2021 analysis) are not the same
   SN magnitudes (§3.1); lstsq_results.txt (73.32) ≠ paper (73.04). Any "golden" re-derivation must pick one pinned
   version and report the other as a variant.
7. **Significance framing.** 5σ (R22, Δ5 log H0 = 0.176 ± 0.035 vs Planck 67.4 ± 0.5), 5.8σ (Breuval+24), ~6σ
   (Riess+25), 7.1σ vs Planck+SPT+ACT 67.24 ± 0.35 and 5.0σ vs DESI-DR2 BAO+BBN 68.51 ± 0.58 (H0DN). The "M_B
   tension" (Efstathiou: −19.214 ± 0.037 vs −19.387 ± 0.021 with original Pantheon, ~4σ) is the formally cleaner
   observable for the Plumb `compare`, because it does not require q0 or an H0 prior.

### Source index (all arXiv IDs checked via the arXiv API on 2026-11-30)

2112.04510 (R22); 2112.03863, 2202.04077, 2112.03864, 2110.03486, 2112.04456, 2112.01471, 2110.03487 (Pantheon+
series); 2004.10206 (BS21); 1610.04677 (BBC); 1504.04627 (Carrick 2M++); 1901.08681, 2204.10866 (Kenworthy);
2103.08723, 2408.07175 (Efstathiou); 2101.08641, 1906.11814 (Camarena & Marra); 2208.11169 (Perivolaropoulos &
Skara); 2401.04773, 2408.11770, 2509.01667 (Riess JWST); 2404.08038 (Breuval SMC); 2504.08921, 2502.05259, 2408.00065
(Li TRGB/JAGB); 2408.06153 (Freedman CCHP); 2308.01875 (Uddin CSP); 2211.07657 (Dhawan BayeSN); 2306.00070 (Murakami);
2302.01906, 2506.22150 (Wojtak & Hjorth); 2411.05642 (Gall+); 2510.23823 (H0DN); 2409.04346, 2405.20409, 2405.20965,
2406.02072 (ZTF DR2); 2610.36051, 2611.07794 (ZTF H0 dispute); 2508.10878, 2508.10877 (DEBASS); 2512.02391 (twins);
1806.03849 (Rigault LsSFR); 2501.06664 (Vincenzi); 2606.26831 (Chen & Wang review); 2601.00650 (Pantos &
Perivolaropoulos).
