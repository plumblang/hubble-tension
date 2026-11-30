# 04 — Independent H0 probes, the tension landscape, and the assumption map

Research note for the Plumb "golden" distance-ladder / Hubble-tension showcase. Compiled 2026-11-30 from primary
sources (arXiv abstracts/HTML, A&A/ApJ). Values are in km s^-1 Mpc^-1. "UNVERIFIED" marks numbers or details I could
not confirm against the primary text during this pass; treat them as leads, not inputs. Equation/table numbers are
given where I read them. Naive Gaussian Nσ values marked "(calc)" are my own arithmetic, (a-b)/sqrt(σa²+σb²), using
the quoted symmetric 1σ (asymmetric errors averaged), and ignoring correlations: they are illustrations of choice
dependence, not results.

Plumb framing used throughout: every early-Universe H0 is an `inference ... conditioned on` a background model
(ΛCDM + standard recombination + N_eff = 3.044 + BBN). The local value is also an inference: the direct "measurement" is
the SN Ia absolute magnitude M_B (or a distance-modulus zero point), which becomes H0 only through the Hubble-flow
intercept a_B and a cosmographic expansion (R22 fixes q0 = -0.55, j0 = 1; UNVERIFIED digits). So the tension is
structurally **M_B (ladder) vs r_d / θ* (early)**, bridged by an assumed expansion history.

---

## 1. Headline numbers (state of play, late 2026)

| # | Result | H0 ± 1σ | Ref (arXiv; table/eq) | Date | Method | What is assumed (Plumb ledger seeds) |
|---|---|---|---|---|---|---|
| L1 | SH0ES R22 | 73.04 ± 1.04 | 2112.04510 (abstract; M_B^0 = -19.253 ± 0.027) | 2022 | HST Cepheids in 37 hosts / 42 SNe Ia, 3 anchors (MW parallax, LMC DEB, N4258 maser), Pantheon+ flow 0.023<z<0.15 | PL universality (incl. metallicity term), HST photometry/crowding model, SN Ia calibrator≡flow population, cosmography q0,j0, PV corrections |
| L2 | SH0ES + SMC anchor (Breuval+24) | 73.17 ± 0.86 | 2404.08038 | 2024 | L1 + SMC DEB anchor | as L1 |
| L3 | SH0ES HST+JWST ("Perfect Host") | 73.49 ± 0.93 | 2509.01667 (abstract) | 2025 | JWST Cepheids in 19 hosts/24 SNe + HST 37 hosts/42 SNe | as L1; JWST NGC 3447 shows no Cepheid bias, σ < 0.03 mag |
| L4 | SH0ES Cepheids + 35 TRGB calibrations | 73.18 ± 0.88 | 2509.01667 (abstract) | 2025 | 55 SNe Ia calibrated by Cepheids+TRGB | as L1 + TRGB tip zero point |
| L5 | SH0ES JWST-subsample check | 72.6 ± 2.0 (Ceph 73.4±2.1, JAGB 72.2±2.2, TRGB 72.1±2.2) | 2408.11770 (abstract) | 2024 | JWST 3-method on CCHP-like subsample | argues CCHP-vs-SH0ES ΔH0≈2.5 is SN subsample selection |
| L6 | CCHP (Freedman+25) | 70.39 ± 1.22(stat) ± 1.33(sys) ± 0.70(SN) | 2408.06153 v3 (ApJ 2025) | 2025 | HST+JWST TRGB, 24 SNe Ia, N4258 zero point | TRGB tip universality, edge-detector choices, CSP SN standardization |
| L6' | CCHP JWST-only TRGB / JAGB | 68.81 ± 1.79 ± 1.32 / 67.80 ± 2.17 ± 1.64 | 2408.06153 v3 | 2025 | JWST only | as L6; small calibrator sample |
| L7 | **H0DN "Local Distance Network"** baseline | **73.50 ± 0.81** | 2510.23823 (Eq. 1; Table 4 row V00; A&A 708, A166, 2026) | Oct 2025 / Apr 2026 | GLS network of anchors (MW, LMC, SMC-variant, N4258), Cepheids, TRGB, SN Ia, SBF, HF masers, empirical SN II; χ²/dof = 117.56/119 | Gaussian-in-magnitude errors; shared terms as off-diagonal covariance; no ground/space mixing |
| L7' | H0DN "everything" (V99) | 73.99 ± 0.70 (χ²/dof 1.31) | 2510.23823 Table 4 | 2026 | + JAGB, Miras, FP, TF, EPM SN II | TF inflates χ²/dof to 1.47 (V06) — internal tension |
| L8 | Chen & Wang review, 7-route covariance summary | 73.30 ± 0.92 ("5.6σ above Planck") | 2606.26831 (abstract) | Jun 2026 | literature combination | review-level, correlations approximated |
| L9 | Högås & Mörtsell (physically motivated distance priors) | 70.6 ± 1.0 (from 73.0 ± 1.0) | 2601.22215 (abstract; MNRAS 2026) | Jan 2026 | SH0ES data, non-flat distance priors + conservative Gaia EDR3 offset | claims tension → ~2σ; contested by SH0ES-style sim-based corrections (2511.03394) |
| E1 | Planck 2018 ΛCDM | 67.36 ± 0.54 | 1807.06209 (Table 2, TT,TE,EE+lowE+lensing) | 2018 | CMB | ΛCDM, standard recombination, N_eff=3.044, ω_b free |
| E2 | SPT-3G D1 alone | 66.66 ± 0.60 | 2506.20707 (abstract) | 2025 | ground CMB | as E1; quoted 6.2σ from SH0ES |
| E3 | CMB-SPA (SPT+Planck+ACT) | 67.19 ± 0.38 (abstract); 67.24 ± 0.35 as used by H0DN (label/lensing variant UNVERIFIED) | 2506.20707; 2510.23823 | 2025 | combined CMB | as E1 |
| E4 | P-ACT-LB (ACT DR6+Planck+lensing+DESI DR1) | 68.22 ± 0.36 | 2503.14452 (abstract) | 2025 | CMB+BAO | as E1 + BAO template |
| E4' | P-ACT-LB + DESI DR2 | 68.43 ± 0.27 | 2503.14452 (abstract) | 2025 | | P-ACT vs DESI DR2 agree at 1.6σ in ΛCDM |
| E5 | DESI DR2 BAO + BBN | 68.51 ± 0.58 | 2503.14738 (Eq. 19) | 2025 | BAO + ω_b from D/H | ΛCDM late-time H(z), standard r_d physics, BBN rates; **no CMB anisotropies** |
| E5' | DESI DR2 BAO + BBN + θ* | 68.45 ± 0.47 | 2503.14738 (Eq. 20) | 2025 | | DESI quotes DESI+BBN vs SH0ES (L2) = 4.5σ |
| I1 | TDCOSMO 2025 (8 lenses + Pantheon+ Ω_m) | 71.6 +3.9/-3.3 (lens-only 73.7 +4.7/-4.4) | 2506.03023 v4 (A&A 704, A63) | 2025 | time-delay cosmography, MSD-agnostic | flat ΛCDM shape, kinematic anisotropy model, κ_ext from sims |
| I2 | **TDCOSMO 2026** (11 lenses + DES-Dovekie Ω_m) | **71.1 +2.4/-2.3** | 2610.14881 (abstract) | Oct 2026 | blind hierarchical, JWST-NIRSpec/MUSE/KCWI axisymmetric dynamics | as I1; "no-LDL" late-Universe combination vs Planck = 2.7σ; "no-SN" = 3.7σ |
| I3 | LVK GWTC-5.0 sirens (dark + GW170817) | 71.0 +9.0/-7.1 | LVK science summary (May 2026; arXiv ID UNVERIFIED) | 2026 | 236 GW events | GR propagation, population model, GLADE+-type catalog completeness |
| I4 | MCP megamasers | 73.9 ± 3.0 | 2001.09213 (abstract) | 2020 | 6 maser disks, ±250 km/s PV | Keplerian thin-disk model; PV-model range 71.8–76.9 |
| I5 | SBF (JWST-TRGB-calibrated) | 73.8 ± 0.7 ± 2.3 | 2502.15935 (ApJ 2025) | 2025 | 14 ellipticals JWST TRGB → HST SBF | TRGB zero point on N4258; no Cepheids, no SNe Ia |
| I6 | SN II tailored EPM (ladder-free) | 74.9 ± 1.9 (stat only) | 2411.04968 (A&A 2025) | 2024 | 10 SNe II, TARDIS emulator | radiative-transfer ontology; systematic budget not in headline |
| I7 | Localized FRBs | 71.28 +1.90/-2.08 | 2507.18946 (abstract) | 2025 | 95 of 117 localized FRBs | Macquart relation, **BBN Ω_b h²**, f_IGM, DM_host model |
| I8 | "Ladder vs rest" meta-analysis | ladder 72.73 ± 0.39 vs 58 others 69.37 ± 0.34 | 2601.00650 (abstract) | Jan 2026 | 88 measurements | 6.5σ naive, ≥3.9σ with correlations; internal 2.9σ ΛCDM-based vs model-free |

Quick orientation (calc): H0DN vs CMB-SPA(67.24) = 7.1σ (matches paper); H0DN vs DESI+BBN = 5.0σ (matches); R22 vs
Planck18 = 4.8σ; CCHP-25 (σ_tot 1.94) vs Planck18 = 1.5σ; TDCOSMO-2026 vs CMB-SPA = 1.6σ, vs H0DN = 0.9σ.

---

## 2. Independent probes

For each: chain, value, which ladder rungs/systematics it **shares**, main bounded systematic, Plumb assumption kinds,
and public data. Legend for shared nodes: A = geometric anchors, P = primary indicator (Cepheid/TRGB), S = SN Ia
standardization, F = Hubble-flow kinematics/PV, B = BBN ω_b, C = cosmological model for the H(z) shape.

### 2.1 Strong-lensing time delays (H0LiCOW → TDCOSMO 2020/2025/2026)
- **Chain:** measured Δt between images → Fermat potential difference from lens model (HST/JWST imaging) →
  time-delay distance D_Δt = (1+z_d) D_d D_s / D_ds ∝ 1/H0, plus D_d from stellar kinematics → H0 given H(z) shape
  (Ω_m prior from uncalibrated SNe or BAO).
- **Values:** H0LiCOW 2019: 73.3 +1.7/-1.8 (1907.04869; power-law/composite profiles, i.e. MSD broken by assumption).
  TDCOSMO IV (Birrer+2020, 2007.02941): 74.5 +5.6/-6.1 with MSD-agnostic λ_int (precision 2.4% → ~8%).
  TDCOSMO 2025: 71.6 +3.9/-3.3 (2506.03023 v4; v1/v2 quoted 72.1 +4.0/-3.7). TDCOSMO 2026: 71.1 +2.4/-2.3 (2610.14881).
- **Key assumption — mass-sheet degeneracy (MSD):** κ → λκ + (1-λ) leaves imaging invariant and rescales Δt by λ
  (H0 ∝ λ). This is an exact `StructuralProperty` (Plumb can prove the invariance by `exact_scaling`, exactly like
  `free_ruler_scaling` in `examples/cosmology/desi_bao.plumb`). It is broken only by kinematics (σ_v ∝ sqrt(λ)),
  which reintroduces the mass–anisotropy degeneracy (β_ani) → resolved spatially-resolved kinematics (JWST/KCWI).
- **Bounded/dominant systematics:** λ_int prior; anisotropy model; external convergence κ_ext (calibrated by galaxy
  number counts against ΛCDM ray-traced simulations → `conditioned on` ΛCDM ontology); line-of-sight structure.
- **Shared with ladder:** none of A/P/S. Shares C (flat-ΛCDM shape) and, via the Ω_m prior, the *uncalibrated*
  SN Hubble-diagram shape (Pantheon+ in 2025, DES-Dovekie in 2026) — a shared dataset but not a shared calibration;
  the "no-SN" variant swaps to DESI BAO. Plumb should flag this as data-sharing, not circularity.
- **Assumption kinds:** RegimeApproximation (mass-profile family, axisymmetric Jeans/Schwarzschild dynamics),
  StatisticalModel (hierarchical population of λ_int, β_ani), CalibrationAndInstrument (kinematic spectrograph
  systematics, ~2–3% on σ_v, UNVERIFIED), PhysicalOntology (κ_ext from ΛCDM sims).
- **Lensed SNe:** SN Refsdal (Kelly+2023, 2305.06367): 64.8 +4.4/-4.3 (8 cluster models; 66.6 +4.1/-3.3 for best two).
  SN H0pe (Pascale+2025, 2403.18902): 75.4 +8.1/-5.5 (published value quoted as 75.7 in one secondary source;
  UNVERIFIED which). Cluster-lens model dependence dominates.
- **Data:** lenstronomy / hierArc are public (github.com/lenstronomy, github.com/sibirrer/hierArc). A TDCOSMO 2025
  posterior/data release location: UNVERIFIED (check arXiv "Code, Data and Media"). Format: Python pickles/HDF5 chains.

### 2.2 Gravitational-wave standard sirens
- **Chain:** GR waveform → d_L directly (no ladder) + redshift from EM counterpart (bright) or galaxy catalogue
  (dark) or source-frame mass features (spectral) → H0.
- **Values:** GW170817 bright (Abbott+2017 Nature 551, 85): 70 +12/-8; with VLBI jet inclination (Hotokezaka+2019,
  1806.10596) 70.3 +5.3/-5.0. GWTC-4.0 (2509.04348): dark+bright 76.6 +13.0/-9.5 (68%); dark alone 79.6 +20.8/-16.3
  (interval level UNVERIFIED). **GWTC-5.0 (LVK summary, May 2026): 71.0 +9.0/-7.1** using 236 events; spectral sirens
  carry most dark-siren information; galaxy catalogue adds 7.4%. Independent O4a analysis (2603.20195, DESI Legacy
  Survey photo-z): dark 78.2 +12.0/-11.0; with GW170817 69.9 +4.1/-4.0. AGN-host "bright BBH" claims (2607.03672:
  ~70.3 at 4.2%) rest on statistical AGN association — treat as speculative. No new bright siren in O4 as of GWTC-4.
- **Shared with ladder:** essentially none. Weak links: (i) GW170817 peculiar velocity of NGC 4993 (~±150–250 km/s
  at cz≈3000 km/s → ~5–8%) from flow models (2M++, CF) whose distances use ladder-calibrated relative distances (F);
  (ii) dark sirens use galaxy catalogue redshifts and luminosity weighting.
- **Main systematics:** detector amplitude calibration (few %, CalibrationAndInstrument, bounded); inclination–
  distance degeneracy (StatisticalModel); population model for spectral sirens (mass-spectrum features — a strong
  `StatisticalModel` assumption: power-law-only populations give 53.3 at 23%, 2603.06792); catalogue incompleteness;
  GR propagation d_L^GW = d_L^EM (PhysicalOntology; GWTC-4/5 report no deviation).
- **Data:** GWOSC (gwosc.org): strain + posterior samples, HDF5, CC BY 4.0. gwcosmo / icarogw codes on GitHub. GLADE+
  catalogue (glade.elte.hu). Plumb-friendly: per-event H0 likelihood curves would need a non-Gaussian kernel or a
  tabulated-likelihood artifact; do not compress to Gaussian.

### 2.3 Megamaser Cosmology Project (MCP)
- **Chain:** VLBI positions + velocities + accelerations of H2O masers in sub-pc Keplerian disks → angular-diameter
  distance (purely geometric) → H0 with cz and a PV model.
- **Value:** 73.9 ± 3.0 (Pesce+2020, 2001.09213; UGC 3789, NGC 6264, NGC 6323, NGC 5765b, CGCG 074-064, NGC 4258),
  fixed σ_pec = 250 km/s; flow-model alternatives (2M++, CF3, M2000) span 71.8–76.9.
- **Shared with ladder:** NGC 4258 (anchor A in SH0ES/CCHP/H0DN) is in the sample, but at 7.6 Mpc it carries little H0
  weight; the disk-modelling methodology (Reid+2019 N4258 distance, μ = 29.397 ± 0.032) is shared in kind. F is shared
  if CF3-type flow corrections are used (those velocity fields are built from TF/SN distances → mild circularity).
- **Main systematic:** PV (dominant, ~4–8% per galaxy at 50–130 Mpc); disk warps/eccentricity (RegimeApproximation).
- **Data:** Pesce+2020 Table 1 (D, v, σ) — tiny; transcribe into a pinned CSV artifact. ApJL, AAS copyright.

### 2.4 Surface-brightness fluctuations (SBF)
- **Chain:** anchor (N4258) → TRGB (JWST) in 14 SBF-calibrator ellipticals → HST/IR SBF zero point and colour
  term → SBF distances to ~60–100 Mpc ellipticals → H0.
- **Values:** Blakeslee+2021 (2101.02221): 73.3 ± 0.7 ± 2.4 (Cepheid+TRGB zero point). Jensen+2025 TRGB-SBF III
  (2502.15935): 73.8 ± 0.7 ± 2.3 (JWST TRGB only, no Cepheids, no SNe Ia).
- **Shared with ladder:** A (N4258), P (TRGB zero point — shared with CCHP and the SH0ES TRGB branch), F. Independent
  of Cepheids and SN Ia → the cleanest test of the "SN Ia standardization" node S.
- **Main bounded systematic:** zero point (±2.3, dominated by calibrator sample size and stellar-population colour
  dependence — treat as `bounded` per CLAUDE.md rule 6, not as Gaussian).
- **Data:** Blakeslee+2021 machine-readable tables (ApJ, AAS). JWST data on MAST.

### 2.5 Tully–Fisher (TF / BTFR)
- **Values:** Kourkchi+2020 (2004.14499) 75.1 ± 0.2 ± 3; Schombert+2020 (2006.08615, BTFR) 75.1 ± 2.3 ± 1.5;
  Kourkchi+2022 BTFR 75.5 ± 2.5; CF4 (Tully+2023, 2209.11238) 74.6 ± 0.8 ± ~3; Boubel+2024 (2408.03660)
  73.3 ± 2.1 ± 3.5 (secondary quote via 2412.08449; UNVERIFIED).
- **Shared:** A + P (zero point calibrated on Cepheid/TRGB hosts); independent of S. **Inside H0DN, adding TF raises
  χ²/dof from 0.99 to 1.47 (V06)** — the only estimator that is internally discrepant with the network. Strong
  candidate for a Plumb "bounded zero-point + selection/Malmquist bias" example.
- **Main systematics:** zero-point calibration, inclination, Malmquist/selection — and the volume-prior issue of
  Desmond+2025 (2511.03394), which explicitly models CF4 selection.
- **Data:** Extragalactic Distance Database (edd.ifa.hawaii.edu), CF4 tables (ASCII/CSV). License UNVERIFIED.

### 2.6 Type II supernovae
- **Empirical (SCM/PMM) ladder-calibrated:** de Jaeger+2022 (2203.08974): 75.4 +3.8/-3.7 — shares A+P.
- **Ladder-free tailored EPM:** Vogl+2024 (2411.04968): 74.9 ± 1.9 (stat only; 10 SNe II at 0.01<z<0.04).
  Depends on radiative transfer (TARDIS) dilution factors and atmosphere physics — a `PhysicalOntology`/
  `RegimeApproximation` chain completely disjoint from A/P/S. Systematic floor not in the headline: Plumb must refuse
  to treat 1.9 as total error (refusal fixture candidate: "stat-only uncertainty presented as total").
- H0DN variants: +empirical SN II (V04) 73.52; +EPM SN II (V05) 73.72.

### 2.7 Fast radio bursts
- **Chain:** DM_obs − DM_MW − DM_halo − DM_host/(1+z) = DM_IGM(z) ∝ f_IGM Ω_b H0 ∫(1+z)/E(z) dz.
- **Values:** James+2022 (2208.00819) 73 +12/-8 (stat) +5/-8 (sys); Xu+2025 (2507.18946) 71.28 +1.90/-2.08 (95 FRBs).
- **Shared:** **B (Ω_b h² from BBN or CMB)** — the same node as the early-Universe BAO+BBN inference — and C. FRB H0
  is therefore *not* independent of the early side: since DM_IGM ∝ ω_b/h, an error in ω_b moves FRB H0 and BAO+BBN H0
  in correlated ways. f_IGM from hydrodynamic feedback simulations (PhysicalOntology), DM_host log-normal
  (StatisticalModel). Plumb should surface this shared-B edge automatically.

### 2.8 Cosmic chronometers (CC)
- **Chain:** differential ages of passive galaxies dt/dz → H(z) = -1/(1+z) dz/dt at 0.07<z<1.97 (32 points) → H0 by
  extrapolation (GP or parametric).
- **Values:** CC-only precision ~8–9% (Moresco review 2307.09501; Living Review 2201.07241); central values typically
  ~66–68 (UNVERIFIED specific). Inverse-ladder combos: DESY5+DESI DR2+CC 67.91 ± 2.33 (2505.22369).
- **Model dependence:** H(z) points are "cosmology-independent" but rely on stellar-population synthesis (SPS; the
  dominant ~4.5% systematic, 2003.07362), passive-evolution/progenitor-bias assumptions; H0 extrapolation depends on
  GP kernel or ΛCDM shape. Shares no ladder node.
- **Data:** 32-point compilation + systematic covariance: gitlab.com/mmoresco/CCcovariance (Python; license
  UNVERIFIED). Note: off-diagonals only for points sharing systematics.

### 2.9 Galaxy clusters (SZ + X-ray)
- d_A ∝ (ΔT_SZ)² / S_X × T_e-dependence. Bonamente+2006 (astro-ph/0512349): 76.9 +3.9/-3.4 (stat) +10.0/-8.0 (sys),
  38 clusters. Systematics: triaxiality/orientation, clumping, X-ray temperature calibration (Chandra vs XMM ~10%),
  relativistic SZ. No modern competitive result found (UNVERIFIED for eROSITA-era). Low weight; useful only as an
  extra geometric node in a graph.

### 2.10 Other ladder-independent / sound-horizon-free routes
- SN Ia as peculiar-velocity tracers, no calibrators (Piras+2025, 2504.10453): ~15% H0 from Pantheon+ (A_s fixed to
  Planck → conditioned on CMB).
- DESI DR2 sound-horizon-free BAO: 71.5 ± 2.2 (secondary quote; UNVERIFIED arXiv ID, 2509.17454 or 2604.24050).
- CMB sound-horizon-free (2601.00650 category): 69.07 ± 0.44.
- Meta-analysis (2601.00650): 30 ladder measurements 72.73 ± 0.39 (χ²_ν 0.72 — i.e. *over*-dispersed errors or
  correlations), 58 non-ladder 69.37 ± 0.34; "Local ΛCDM" 67.61 ± 0.96 vs "Pure Local" 71.03 ± 0.69 → internal 2.9σ.
  Code: github.com/ipantos/Dissecting-the-Hubble-Tension.

### 2.11 Independence matrix (which DAG nodes each probe touches)

| Probe | A anchors | P Ceph/TRGB | S SN Ia std | F flow/PV | B BBN ω_b | C ΛCDM H(z) shape | Unique assumption |
|---|---|---|---|---|---|---|---|
| SH0ES / H0DN | ✔ | ✔ | ✔ | ✔ | – | weak (q0,j0) | PL universality, crowding |
| CCHP | ✔ (N4258) | ✔ (TRGB) | ✔ | ✔ | – | weak | tip detector |
| SBF | ✔ | ✔ (TRGB) | – | ✔ | – | weak | SBF colour term |
| TF | ✔ | ✔ | – | ✔ | – | weak | selection/inclination |
| SN II EPM | – | – | – | ✔ | – | weak | RT dilution factors |
| Masers | (N4258 only) | – | – | ✔ | – | weak | Keplerian disk |
| Lensing TD | – | – | (shape only) | – | – | ✔ | MSD / κ_ext |
| GW sirens | – | – | – | ✔ (bright) | – | ✔ (dark/spectral) | GR, population |
| FRBs | – | – | – | – | **✔** | ✔ | f_IGM, DM_host |
| CC | – | – | – | – | – | ✔ (extrapolation) | SPS models |
| CMB | – | – | – | – | (ω_b fit) | ✔ | recombination, N_eff |
| BAO+BBN | – | – | – | – | ✔ | ✔ | r_d physics |

---

## 3. Tension metrics and how the quoted σ depends on choices

### 3.1 Naive Gaussian Nσ is dominated by *which pair* you pick (calc)

| Local \ Early | Planck18 67.36±0.54 | CMB-SPA 67.24±0.35 | P-ACT-LB+DR2 68.43±0.27 | DESI+BBN 68.51±0.58 |
|---|---|---|---|---|
| R22 73.04±1.04 | 4.8 | 5.3 | 4.3 | 3.8 |
| Breuval+24 73.17±0.86 | 5.7 | 6.4 | 5.3 | 4.5 (DESI quotes 4.5) |
| H0DN 73.50±0.81 | 6.3 | 7.1 (paper 7.1) | 5.9 | 5.0 (paper 5.0) |
| H0DN no-Cepheid V08 72.51±1.30 | – | 3.9 | – | 2.8 |
| H0DN no-SN Ia V13 73.43±1.80 | – | 3.4 | – | 2.6 |
| H0DN no-N4258 V12 73.08±0.92 | – | 5.9 | – | 4.2 |
| CCHP-25 70.39±1.94 (quadrature) | 1.5 | 1.6 | 1.0 | 0.9 |
| Högås&Mörtsell 70.6±1.0 | 2.9 | 3.2 | – | 1.8 |
| TDCOSMO-26 71.1±2.35 | 1.6 | 1.6 | 1.1 | 1.1 |

So the same physical question yields 0.9σ–7.1σ. Required systematic shift in magnitudes: 5 log10(73.50/67.24) =
0.193 mag; 5 log10(73.04/67.36) = 0.176 mag; 5 log10(73.18/68.51) = 0.143 mag (calc). Any single resolution must
supply ~0.14–0.19 mag of coherent distance-modulus shift, or an equivalent ~3.5–4.5% change of r_d.

### 3.2 Choices that move the stated significance
1. **H0 prior vs M_B prior.** Combining a "local H0" Gaussian with SN+BAO+CMB double-counts low-z SNe and ignores
   that the ladder measures M_B; use M_B (Camarena & Marra 2021, 2101.08641; Efstathiou 2021, 2103.08723). Inverse
   ladder (DES-Dovekie + DESI DR2 + standard r_d): M_DES = -19.377 ± 0.012 vs SH0ES -19.253 ± 0.027 → 4.2σ, but in
   different filter systems (2610.23657). For late-time models the M_B formulation is mandatory.
2. **Correlations between "independent" local values.** Naive ladder-vs-rest 6.5σ → ≥3.9σ with correlations
   (2601.00650). SH0ES vs CCHP naive 1.4σ (calc) is meaningless without the shared N4258, SN photometry and
   overlapping hosts (Riess+2408.11770 says the gap is sample selection). The H0DN GLS keeps these as off-diagonals.
3. **Gaussian vs bounded systematics.** Quadrature-adding CCHP's ±1.33 sys and ±0.70 SN terms with stat is exactly
   what Plumb rule 6 forbids if those are deterministic bounds. Worst-case-vertex treatment widens the interval
   linearly, not in quadrature; the conflict verdict should be stated as "conflict at every vertex of the declared
   bounded box" vs "conflict only at the centre".
4. **Gaussianity of posteriors.** TDCOSMO, GW and EDE posteriors are asymmetric/non-Gaussian; Gaussian-tension metrics
   can overstate inconsistency when a broad non-Gaussian posterior is combined with a tight one (2603.09270).
5. **Q_DMAP** (Raveri & Hu 2019, 1806.04649): Q_DMAP = χ²_MAP(A∪B) − χ²_MAP(A) − χ²_MAP(B); reduces to Nσ² for 1-D
   Gaussians, but in extended models (EDE) it is immune to prior-volume projection effects that make the marginal
   H0 look "resolved". The H0 Olympics (Schöneberg+2022, 2107.10291) ranks 16 models with Gaussian tension, Q_DMAP and
   ΔAIC; the ranking differs by metric (m_e+Ω_k and EDE-class models score best; exact per-model σ UNVERIFIED here).
6. **Bayesian vs profile likelihood.** For EDE with ACT DR6+DESI DR2: Bayesian f_EDE < 0.016 (2508.09025) vs profile
   f_EDE = 0.09 ± 0.03 and H0 = 71.0 ± 1.1 (2505.08051), residual SH0ES tension ~2σ. Same data, opposite qualitative
   conclusion — prior-volume effects.
7. **Evidence ratios / suspiciousness.** Bayes ratio R depends on prior width on H0 (Lemos+2021, 2012.09554);
   suspiciousness (Handley & Lemos 2019, 1902.04029) removes the prior dependence. Parameter-difference / shift
   probability (Raveri, Zacharegkas & Hu 2020, 1912.04880) handles non-Gaussian shapes.
8. **Ladder statistical model.** Uniform priors on distance modulus bias distances low / H0 high (Desmond+2025,
   2511.03394); applying physically motivated priors gives 73.0 → 70.6 (2601.22215). SH0ES-style simulation-based
   bias corrections may already absorb this (2511.03394 says so for SH0ES); contested.
9. **Analyst choices.** CosmoVerse TRGB data challenge (2611.05468): 26 submissions, median 77.10, SD 7.38 (3.4× the
   typical quoted error); NGC 4258 TRGB measurement induces a coherent shift. Not a systematic estimate for published
   work, but a direct measurement of choice sensitivity.
10. **Look-elsewhere / choice of combination.** Many combinations are reported; Plumb's frozen `scope` (fixed before
    evaluation) is the right mechanism to pre-register which pair is compared.

---

## 4. Assumption map of proposed resolutions

Columns: node broken (Plumb assumption kind) → mechanism → quantitative effect on H0 → key counter-constraints.
"Req." ≈ 0.14–0.19 mag or ~4% in r_d (Section 3.1).

### 4.1 Local-ladder side (break the M_B node)

| # | Resolution | Node broken (kind) | Effect on H0 | Counter-constraints | Refs |
|---|---|---|---|---|---|
| L-a | Cepheid crowding / HST photometric bias | P photometry (CalibrationAndInstrument) | needs ~0.2 mag host-only bias | JWST rejects distance-dependent crowding at 8.2σ (2401.04773); NGC 3447 no offset σ<0.03 mag (2509.01667); H0DN V08 no-Cepheid 72.51 | Riess+24/25 |
| L-b | Cepheid PL metallicity dependence | P (RegimeApproximation: PL universality) | γ≈-0.2 mag/dex; ΔH0 ≲1 (UNVERIFIED) | anchors span Z (MW, LMC, SMC, N4258 agree); TRGB branch independent | 2404.08038; 2608.26761 (theory) |
| L-c | Anchor distance error (LMC DEB 18.477±0.024, SMC 18.977±0.032, N4258 29.397±0.032, Gaia parallax ZP) | A (CalibrationAndInstrument) | single anchor: H0DN V12 no-N4258 73.08; V07 +SMC 73.31 | ≥3 geometric anchors mutually consistent; would need coherent ~0.17 mag shift of all | 2510.23823 Table 1/4 |
| L-d | TRGB zero point / edge detection / host selection | P (CalibrationAndInstrument + StatisticalModel) | CCHP 70.39 vs SH0ES-TRGB ~72–73 | JWST subsample analysis 2408.11770; data challenge 2611.05468 | 2408.06153 |
| L-e | SN Ia calibrator ≠ Hubble-flow population (stretch bimodality, host type, R_V) | S (RegimeApproximation: universality of Tripp standardization) | tension → 2.2–3.5σ (Wojtak & Hjorth 2025, 2506.22150) | SN Ia-free paths: H0DN V13 73.43±1.80, SBF 73.8, SN II EPM 74.9; host-mass-step tests | 2302.01906 |
| L-f | SN dust (R_V, host-dependent) | S (PhysicalOntology of dust) | Pantheon+ BS21 dust model: small ΔH0 (UNVERIFIED value) | same as L-e | 2004.10206 |
| L-g | SN survey cross-calibration (low-z vs DES) | S (CalibrationAndInstrument) | ΔM_legacy = 0.065±0.039 mag matters for inverse ladder: DES-only 76.3 vs DES+legacy 68.0 (2610.23657) | Dovekie recalibration 2511.07517; DEBASS | 2610.23657 |
| L-h | Local void / Hubble bubble (KBC) | F (RegimeApproximation: FLRW homogeneity at <300 Mpc; PhysicalOntology if void exceeds ΛCDM variance) | requires δ ~ -0.2 to -0.3 over ~300 Mpc | ΛCDM cosmic variance σ(H0)/H0 ≲1% (UNVERIFIED); Kenworthy+2019 (1901.08681) no SN step; velocity fields prefer void ≲70 Mpc (Stiskalek+2025); TDCOSMO/GW at higher z | 2009.11292, 2602.03928 (pro) |
| L-i | Peculiar velocities / flow corrections | F (StatisticalModel) | ΔH0 ~0.1–0.5 (UNVERIFIED); masers 71.8–76.9 range | z_min = 0.023 cut; multiple flow models | 2001.09213 |
| L-j | Ladder statistical model (distance priors, selection) | (StatisticalModel) | 73.0 → 70.6 (2601.22215) | SH0ES sim-based bias corrections (2511.03394) | contested |
| L-k | Screened fifth force in Cepheid hosts | P (PhysicalOntology: GR) | constrained; H0 = 73.1±1.0 | TRGB joint fit (2512.14814) | Högås+Riess 25 |
| L-l | Rapid M_B transition at z≲0.01 (G_eff step) | S (PhysicalOntology) | ΔM ≈ 0.15–0.2 mag needed (UNVERIFIED) | SBF/masers/TF in same volume see same H0; TRGB+SN | 2102.06012 |
| L-m | Cosmography q0/j0 in a_B | F/C (RegimeApproximation) | ~0.1–0.3 for z<0.15 (UNVERIFIED) | DES-SN/DESI H(z) shape | R22 |

### 4.2 Early-Universe side (break the r_d / θ* node)

| # | Resolution | Node broken (kind) | Effect on H0 | Counter-constraints | Refs |
|---|---|---|---|---|---|
| E-a | Early dark energy (f_EDE~0.1, z_c~3500) | pre-recombination energy budget (PhysicalOntology) | ACT DR6 69.9 +0.8/-1.5; profile 71.0±1.1 with DESI DR2 | Bayesian f_EDE<0.016; S8/LSS (n_s, ω_c up); ACT polarisation | 2503.14454; 2505.08051; 2508.09025 |
| E-b | ΔN_eff (dark radiation) | N_eff = 3.044 (PhysicalOntology) | ~needs ΔN_eff ≳ 0.5 (UNVERIFIED) | ACT N_eff = 2.86±0.13 (2.89±0.11 with BBN); damping tail; Y_p, D/H | 2503.14454 |
| E-c | Varying electron mass (+Ω_k) | constancy of constants (PhysicalOntology/MathematicalPremise) | best H0-Olympics model; requires δm_e/m_e ~ few % | ACT+DESI2 m_e/m_e0 = 1.0081±0.0046 (2508.09025); ACT DR6 1.0063±0.0056; SPT D1 "mild preference in non-flat"; BAO Ω_m | 2107.10291 |
| E-d | Modified recombination / PMF clumping | recombination physics (RegimeApproximation) | ACT: 69.6±1.0 (mod. rec.), 69.1±0.5 (PMF) | CMB damping tail; 2610.05147 limits on δn_e | 2503.14454 |
| E-e | BBN ω_b / nuclear rates d(p,γ)³He | B (CalibrationAndInstrument for rates; measurement for D/H) | small: r_d weakly ω_b-dependent | CMB ω_b agrees with BBN | 2503.14738 |
| E-f | BAO template near fiducial | BAO compression (RegimeApproximation) | negligible (<0.3σ) (UNVERIFIED) | DESI robustness tests | desi_bao.plumb |
| E-g | CMB calibration/foregrounds | CalibrationAndInstrument | none | Planck, ACT, SPT independent and consistent (SPT alone 66.66) | 2506.20707 |

### 4.3 Late-time expansion (break the C node between z~0.1 and z~1100)

| # | Resolution | Node broken | Effect on H0 | Counter-constraints | Refs |
|---|---|---|---|---|---|
| T-a | Phantom / w0wa / sign-switching DE | w = -1 (PhysicalOntology) | CMB-alone can be pushed high, but DESI w0wa (w0>-1) *lowers* H0 (UNVERIFIED values) | **Inverse distance ladder**: BAO r_d + uncalibrated SN pin H0 ≈ 68 for smooth H(z) (Bernal+2016 1607.05617; Aylor+2019 1811.00537); DES-only leaves room (2610.23657) | 2503.14738 (w0wa 2.8–4.2σ; Dovekie 3.2σ, 2511.07517) |
| T-b | Interacting dark energy | DM/DE non-interaction (PhysicalOntology) | CMB-only H0 can rise via ω_c degeneracy | BAO+SN shape; favoured by 2606.20434 review | 2606.20434 |
| T-c | Curvature Ω_k | flatness (RegimeApproximation) | CMB-only Ω_k<0 lowers H0 | BAO | 2506.20707 |
| T-d | Modified GW propagation | GR (PhysicalOntology) | affects sirens only | GWTC-4/5 consistent with GR | 2509.04348 |

### 4.4 Structural lesson for the hitting-set analysis
- Any **single** early-side hitting set must reduce r_d by ~4% while keeping θ*, ω_b (BBN), N_eff and S8 fixed;
  every concrete model has a named counter-constraint above.
- Any **single** late-side (C) hitting set must evade the inverse ladder: it breaks only if the uncalibrated SN shape
  (node S, survey cross-calibration L-g) is also distrusted → late-time solutions are size-2 hitting sets
  {C, S-crosscal}.
- Any **single** local-ladder hitting set must hit a node shared by *all* H0DN paths: removing Cepheids (V08), SNe Ia
  (V13), TRGB (V09), or N4258 (V12) individually leaves 2.6–5.9σ (calc, Section 3.1). Shared by all paths: the
  geometric anchor *set* (collectively), flow kinematics F, and the ladder statistical model (L-j). Everything else is
  a size ≥2 hitting set.
- Independent probes (lensing, masers, sirens, SN II EPM, CC) have disjoint unique assumptions; reconciling all of them
  with CMB-SPA via systematics alone requires one broken assumption per probe — but individually most are <2σ, so they
  enter the conflict only jointly (TDCOSMO 2026: no-LDL combination 2.7σ).

---

## 5. Suggested "golden claims" Plumb could mechanically verify

Each claim is a `compare`/graph obligation over pinned compressed inputs with explicit ledgers. Novelty is assessed
honestly: the numbers are mostly known; what is new is mechanical certification, explicit ledgers, exhaustive
minimal-core enumeration, and bounded-vs-Gaussian rigour.

1. **"The tension is M_B vs r_d, not H0 vs H0."** Prove with `exact_scaling` that the BAO bridge is invariant under
   (H0, r_d) → (sH0, r_d/s) and the SN Hubble diagram under (H0, M_B) → (sH0, M_B + 5 log10 s). Then show
   {ladder M_B, uncalibrated SN, BAO, BBN-r_d} is inconsistent while each triple is consistent; every minimal core
   contains both a calibration of M_B and a calibration of r_d. *Known physically (Bernal+2016, Aylor+2019); novel as a
   machine-checked structural statement with the H0 scale degeneracy made explicit.*
2. **Minimal conflict cores of the H0DN network vs CMB-SPA.** Using H0DN Table 4 variants as stacked inferences:
   enumerate minimal inconsistent subsets at a frozen threshold (e.g. χ² budget for 5σ). Expected: no single
   secondary/primary indicator is in every core; every core contains {≥1 geometric anchor, flow-kinematics F,
   CMB r_d node}. Certify: "minimal hitting set within the ladder has size ≥2 unless it hits A-collectively, F, or the
   ladder statistical model". *Genuinely novel framing; requires per-path covariances (H0DN repo
   github.com/StefCas789/H0DN provides FITS covariance output).*
3. **Systematics-conspiracy number.** Over the ladder-independent set {TDCOSMO-2026, MCP, SN II EPM, GWTC-5, CC,
   SBF-TRGB} vs CMB-SPA ΛCDM: compute the minimum number of distinct (non-shared) assumptions that must be dropped to
   restore consistency at threshold, with and without the early-Universe ontology node. *Novel: a mechanically
   computed "how many independent things must be wrong" statistic; honest caveat that the set is individually weak
   (each ≲2.7σ) and the answer is threshold-dependent.*
4. **Bounded-systematic worst case.** Declare CCHP sys (±1.33), SN (±0.70), SBF zero point (±2.3), anchor ZPs as
   `bounded`, statistical parts as `noise`. Certify via vertex bounds: "H0DN/SH0ES vs CMB-SPA is in conflict at every
   vertex of the declared bounded box" and "SH0ES vs CCHP is not a conflict at any vertex". *Novel in rigour; directly
   exercises P0312 (no bounds in covariance).*
5. **Shared-node / independence audit (refusal fixtures).** The graph pass should automatically: (i) flag FRB H0 and
   DESI+BBN as sharing node B (ω_b), so they may not be counted as independent; (ii) flag TDCOSMO and the ladder as
   sharing the uncalibrated SN dataset (data overlap, not calibration); (iii) flag CF3-flow-corrected maser/GW170817
   H0 as conditioned on ladder-calibrated distances (weak epistemic loop); (iv) refuse SN II EPM 1.9 as a total error.
   *Novel as an automated audit; practitioners know these individually but they are routinely ignored in
   "N independent probes agree" plots.*
6. **Late-time resolutions are size-2.** Within a cosmographic family H(z) = polynomial in (1−a) (orders 2–6, as in
   2610.23657), certify that BAO(r_d standard) + uncalibrated SN (DES+legacy) excludes H0 ≥ 72 at threshold, and that
   the exclusion disappears only if the SN cross-calibration node is also dropped. *Partly known; novel as an explicit
   hitting-set certificate with the survey-calibration dependence exposed.*
7. **Prior-volume vs profile verdict divergence (EDE).** Encode both 2505.08051 (profile) and 2508.09025 (Bayesian)
   summaries as inferences conditioned on EDE; Plumb should report "non-identifiable / metric-dependent" rather than
   pass or conflict. *Shows Plumb refuses to adjudicate where the inputs are summary statistics of different kinds.*

---

## 6. What cannot be established

- **Which resolution is true.** Plumb can certify that a ledger is inconsistent and enumerate minimal hitting sets;
  it cannot rank hitting sets by physical plausibility (that is a prior, not a theorem).
- **Unknown unknowns.** A core is minimal only relative to the declared assumptions; undeclared systematics (e.g.
  analyst choices; CosmoVerse challenge spread 3.4× quoted errors) are outside the guarantee.
- **Posterior-level fidelity.** Using compressed Gaussian summaries discards non-Gaussianity (TDCOSMO, GW, EDE) and
  correlations not published (most cross-team covariances, e.g. SH0ES–CCHP overlapping hosts). Results are
  conditioned on the compression (`stat.gaussian_compressed`-style assumption).
- **Early-Universe H0 is not a measurement.** CMB/BAO H0 values are `inference ... conditioned on` ΛCDM + standard
  recombination; Plumb cannot recompute CMB likelihoods (backend boundary) and must treat them as model-conditioned.
- **Bayesian evidence / Q_DMAP for extended models** require full chains or likelihoods; with summaries only, Plumb
  can compute naive Nσ, parameter-difference for Gaussians, and bounded worst cases — not evidences.
- **Photometry, crowding, lens kinematics, GW calibration** cannot be re-derived from summaries; their stated budgets
  are inputs. Contested statistical-model choices (distance priors, 2601.22215 vs SH0ES) can only be represented as
  alternative ledgers, not resolved.
- **Version drift.** Several values changed between arXiv versions (TDCOSMO 2025 72.1→71.6; CCHP 69.85→70.39; SN H0pe
  71.8→75.x); every input must pin the exact version and table, and published std modules must not be mutated in place.

### Public data products to pin (summary)
- SH0ES R22 + Pantheon+: github.com/PantheonPlusSH0ES/DataRelease (FITS/ASCII, covariance matrices; license UNVERIFIED).
- DES-SN5YR / Dovekie: github.com/des-science/DES-SN5YR (CSV + covariance; license UNVERIFIED).
- H0DN network: github.com/StefCas789/H0DN (IDL/Python, config-driven, FITS covariance output).
- DESI DR2 BAO: data.desi.lbl.gov; Cobaya bao_data (github.com/CobayaSampler/bao_data), mean + covariance text files.
- Planck 2018 chains: Planck Legacy Archive (pla.esac.esa.int); ACT DR6 / SPT-3G D1 chains via LAMBDA (lambda.gsfc.nasa.gov).
- GW: gwosc.org (HDF5, CC BY 4.0).
- CC: gitlab.com/mmoresco/CCcovariance.
- Meta-analysis: github.com/ipantos/Dissecting-the-Hubble-Tension.
- CF4/TF/SBF: edd.ifa.hawaii.edu.
