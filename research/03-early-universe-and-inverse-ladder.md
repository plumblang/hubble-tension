# 03 — Early-universe side and the inverse distance ladder

Scope: BBN → ω_b; recombination → z*, z_d; sound horizon r_s(z*), r_d; θ* from the CMB; BAO
(DESI DR1/DR2, SDSS/eBOSS); BAO+BBN and BAO+θ* H0; inverse ladder (BAO-anchored SN); the reverse
SN-anchored r_d; classification of proposed resolutions. The goal is a certifiable Plumb chain.

Verification status (as of 2026-11-30). Every number marked **[V]** was read from the cited arXiv PDF
during this research (text extracted from the PDF and checked against the table or equation).
**[V-abs]** means it was read from the arXiv abstract only. **UNVERIFIED** means it comes from memory
or a search snippet and must be checked before it is pinned. I found no DESI DR3 BAO release, no
Simons Observatory cosmology result and no SPT-3G release after D1 with new primary-CMB H0
(the searches did return some 2026 secondary analyses). DESI DR2 (arXiv:2503.14738v3) and CMB-SPA
(arXiv:2506.20707) are therefore treated as the current state of the art.

---

## 0. The physics chain, written out explicitly

### 0.1 Background (pre-recombination, physical densities, h-free)

With ω_i ≡ Ω_i h² and H(z) = 100 km s⁻¹ Mpc⁻¹ · √(ω_r(1+z)⁴ + ω_m(1+z)³ + ω_DE(z)):

- ω_γ = (π²/15)(k_B T₀)⁴/(ħ³c³) / (3 H₁₀₀² c²/8πG) = **2.47298×10⁻⁵ (T₀/2.7255 K)⁴**. I computed this from CODATA 2018 k_B, ħ, c, G. Note that **G enters ω_γ**, so r_d in Mpc depends on the G and T₀ conventions.
- ω_r = ω_γ [1 + (7/8)(4/11)^{4/3} N_eff] = ω_γ (1 + 0.2271073 N_eff). The SM value is N_eff = 3.044 (Bennett+2021, arXiv:2012.02726, UNVERIFIED ID).
- T₀ = 2.72548 ± 0.00057 K (FIRAS; Fixsen 2009, arXiv:0911.1955, UNVERIFIED). This is a **measurement** and is used as a CalibrationAndInstrument premise. ACT DR6 alone gives T_CMB = 2.698 ± 0.016 K [V-abs, arXiv:2503.14454].
- Baryon loading: R(a) = 3ρ_b/(4ρ_γ) = κ a, with κ = 3ω_b/(4ω_γ). Sound speed: c_s = c/√(3(1+R)).

### 0.2 Sound horizon: an exact closed form exists

r_s(z) = ∫_z^∞ c_s/H dz′ = (c/H₁₀₀) ∫_0^{a} da′ / √(3(1+κa′)(ω_r + ω_m a′)).

This holds if Λ/DE is negligible before decoupling (relative error ~ (ω_Λ/ω_m)a³ ~ 10⁻⁹) and
neutrinos are relativistic, or folded into ω_m, before z_d. The integral is then elementary:

```
r_s(a) = (c/H100) · 2/√(3 κ ω_m) · ln[ (√(ω_m(1+κa)) + √(κ(ω_r+ω_m a))) / (√ω_m + √(κ ω_r)) ]
```

I checked this numerically against Simpson quadrature (agreement to 1e-14). With Planck 2018
TT,TE,EE+lowE+lensing (ω_b = 0.02237, ω_c = 0.1200, N_eff = 3.044, and z_d = 1059.94 / z* = 1089.92
taken from the same table), it gives r_d = 147.11 Mpc and r* = 144.45 Mpc. CAMB gives
147.09 ± 0.26 and 144.43 ± 0.26 [V, arXiv:1807.06209 Table 2], so the residual is 0.014%, about
0.08σ. Implied z_eq = 3403 vs Planck 3402 ± 26 [V]. **Consequence:** given z_d, r_d is certifiable
with interval arithmetic alone, with no quadrature needed. The integral form can be kept as a
cross-check claim (`certified_quadrature` on the finite a-range [0, a_d]; the integrand is finite at
a = 0, so there is no infinite-range gap).

**The hard part is z_d (and z*), not the integral.** z_d is defined by the baryon drag optical
depth τ_d(z_d) = 1. That needs x_e(z) from recombination physics: HyRec-2 (Lee & Ali-Haïmoud,
arXiv:2007.14114; github nanoomlee/HYREC-2, MIT) or CosmoRec (Chluba & Thomas, arXiv:1010.3631,
UNVERIFIED ID). Sensitivity: d ln r_d / d ln(1+z_d) = −0.65 (computed), so σ(z_d) = 0.30 [V]
corresponds to 0.018% in r_d.

**Convention trap (computed).** The Eisenstein & Hu 1998 z_d fitting formula (astro-ph/9709112)
gives z_d = 1020.7 for the same parameters. Plugging it into the exact integral gives
r_d = 150.76 Mpc (+2.5%). The EH98 z_d is calibrated to a different r_s convention. Aubourg+2015
note that "conventions … differ at the 1–2% level" [V, arXiv:1411.1074 §II]. **r_d must carry the
convention in its ObservableRole** (`cosmo.r_drag.camb` ≠ `cosmo.r_drag.eh98` ≠ `cosmo.r_star`).

### 0.3 Calibrated fitting formulas (with stated accuracy)

- Aubourg+2015 eq. (16) [V, arXiv:1411.1074], CAMB convention:
  r_d ≈ 55.154 exp[−72.3(ω_ν+0.0006)²] / (ω_cb^0.25351 ω_b^0.12807) Mpc. It is accurate to
  **0.021%** for N_eff = 3.046, Σm_ν < 0.6 eV, and ω_b, ω_cb within 3σ of Planck. ω_ν = 0.0107 (Σm_ν/1 eV).
- Aubourg+2015 eq. (17) [V]: 56.067 exp[−49.7(ω_ν+0.002)²] / (ω_cb^0.2436 ω_b^0.128876 [1+(N_eff−3.046)/30.60]) Mpc.
  It is accurate to **0.119%** for 0 < Σm_ν < 0.6 eV and 3 < N_eff < 5. ΔN_eff = +1 lowers r_d by about 3.2%.
- DESI DR2 eq. (2) [V, arXiv:2503.14738], from Brieden, Gil-Marín & Verde 2023 (arXiv:2212.04522
  eq. 3.4, [V]): r_d = 147.05 Mpc (ω_b/0.02236)^−0.13 (ω_bc/0.1432)^−0.23 (N_eff/3.04)^−0.1.
  Its accuracy is not stated in either paper (UNVERIFIED). It is a local power law. Brieden writes
  Ω_m h² where DESI writes ω_bc; the two differ by ω_ν ≈ 0.00064, i.e. 0.1% in r_d (computed:
  147.07 vs 147.22 Mpc at the Planck point).
- Evaluated at the Planck 2018 point: Aubourg eq. 16 gives 147.06 Mpc, and the exact integral with
  CAMB z_d gives 147.11. In Plumb, a fitting formula must enter as `bounded` with the paper's stated
  accuracy, valid only inside its stated domain (`valid when`).

### 0.4 What the CMB measures nearly model-independently

θ* = r_s(z*)/D_M(z*). Early-universe parameters (ω_b, ω_c, θ*, A_s e^{−2τ}, n_s) are fixed by peak
heights, damping and the acoustic angle. Late-time physics enters only through D_M(z*), lensing,
late ISW and τ. Lemos & Lewis 2023 [V, arXiv:2302.12911 Table I] marginalise over these using
empirical lensing reconstruction, a smooth lensing spectrum and an ISW template. Their PR4
TTTEEE+lowE+lensing "early-ΛCDM" results are ω_b = 0.02223 ± 0.00015, ω_c = 0.1192 ± 0.0013 and
100θ* = 1.04103 ± 0.00026. In full ΛCDM they are 0.02218 ± 0.00013, 0.1198 ± 0.0012 and
1.04097 ± 0.00025.

**H0 appears only after a late-time model is assumed.** In ΛCDM, θ* is fixed and ω_m is fixed, so
D_M(z*; h, Ω_m = ω_m/h²) = r_s/θ* is solved for h. Planck constrains Ω_m h³ = 0.09633 ± 0.00030
[V, 1807.06209 Table 2]. The early-ΛCDM + ΛCDM-background result is H0 = 67.49 ± 0.58 [V, Lemos &
Lewis §III B], vs 67.22 ± 0.45 with ΛCDM growth too. In w0waCDM, CMB alone gives
H0 = 83 (+20, −6) [V, DESI DR2 Table V]. **The CMB H0 is not identifiable without a late-time
model**, which makes it a natural `NonIdentifiable` fixture.

### 0.5 BBN → ω_b

- D/H (quasar absorbers): log₁₀(D/H)_P = −4.5974 ± 0.0052, i.e. 10⁵(D/H)_P = 2.527 ± 0.030
  [V, Cooke, Pettini & Steidel 2018, arXiv:1710.11129 eqs. 9–10]. A newer combination gives
  (D/H)_P = (2.533 ± 0.024)×10⁻⁵ (Kislitsyn+2024, arXiv:2401.12797, MNRAS 528, 4068; search-snippet
  level, UNVERIFIED). The PDG 2024 recommended value is said to be (2.547 ± 0.029)×10⁻⁵ (UNVERIFIED).
- Cooke 2018 inversion depends on the d(p,γ)³He rate:
  - 100ω_b = 2.166 ± 0.015 (D/H) ± 0.011 (rate), using the theoretical ab-initio rate (Marcucci+2016).
  - 100ω_b = 2.235 ± 0.016 ± 0.033, using the empirical rate [V, eqs. 13–14].
  - That is a 3σ-level shift from the **nuclear-rate choice alone**.
- LUNA d(p,γ)³He: Mossa+2020, Nature 587, 210 (doi:10.1038/s41586-020-2878-4) gives a 1.6% BBN ω_b.
  The value 100ω_b = 2.233 ± 0.036 comes from a LUNA talk, not the paper text (UNVERIFIED).
- DESI baseline BBN prior: Schöneberg 2024 (arXiv:2401.15054) [V-abs; V in DESI DR2 eqs. 14–15]
  gives **ω_b = 0.02218 ± 0.00055** (ΛCDM) and 0.02196 ± 0.00063 with N_eff free (plus an
  ω_b–N_eff covariance). It uses PRyMordial (Burns, Tait & Valli; github vallima/PRyMordial)
  marginalising over a broad range of d(d,n)/d(d,p)/d(p,γ) rates. The width is inflated relative to
  Cooke's 0.00019 precisely to cover the rate-choice spread. This spread is a model-choice
  systematic: it is closer to `bounded` than to Gaussian (see §4).
- Light elements alone give ΔN_eff = −0.14 ± 0.21 [V-abs, 2401.15054].

### 0.6 BAO+BBN → H0: an explicit check

BAO alone (flat ΛCDM) fixes Ω_m and h·r_d. DESI DR2 gives Ω_m = 0.2975 ± 0.0086 and
h r_d = 101.54 ± 0.73 Mpc, with correlation −0.92 [V, eq. 17]. r_d depends on (ω_b, Ω_m h²,
N_eff) and not on h separately. Solving h · r_d(ω_b = 0.02218, Ω_m h² − ω_ν) = 101.54 with the
eq. (2) power law gives h = 0.6850, i.e. **68.50** (computed). DESI quotes 68.51 ± 0.58 [V, eq. 19].
The error propagation is d ln h ≈ [d ln(h r_d) + 0.23 d ln Ω_m + 0.13 d ln ω_b]/(1 − 2·0.23):

- σ from (h r_d, Ω_m) along the correlated combination: 0.28%.
- σ from BBN ω_b: 0.32%.
- Total: σ(H0) ≈ 0.54 km/s/Mpc (computed), vs 0.58 quoted.

**The BBN prior is the leading H0 error in BAO+BBN.** That makes the nuclear-rate systematic
directly an H0 systematic.

---

## 1. Role in the DAG (nodes and edges with assumptions)

Nodes are `measurement` [M], `inference` [I], `prediction`/derived [D], or `convention` [C].

```
[C] CODATA k_B, ħ, c, G ──┐
[M] FIRAS T0 ─────────────┼─► [D] ω_γ ─► [D] ω_r(N_eff)
[C/I] N_eff = 3.044 (SM) ─┘                    │
[M] LUNA d(p,γ)3He S-factor ─┐                 │
[M] d(d,n), d(d,p) rates ────┼─► [I] ω_b^BBN ──┤        (E1)
[M] quasar D/H (Cooke+18) ───┘                 │
[M] Y_p (HII regions) ──────► [I] N_eff^BBN    │
                                               ▼
[I] ω_c (CMB peak heights) ─────► [D] r_s(z), z_eq      (E2: exact closed form)
[I] x_e(z) (HyRec/CosmoRec) ────► [D] z*, z_d           (E3: recombination backend)
                                       │
                           ┌───────────┴───────────┐
                           ▼                       ▼
                       [D] r* = r_s(z*)        [D] r_d = r_s(z_d)
                           │                       │
[I] θ* (CMB, ~late-independent) ─► (E4) D_M(z*) = r*/θ*     (E5) BAO: D_M/r_d, D_H/r_d, D_V/r_d [I]
                           │                       │
            late model (ΛCDM / w0wa / Ω_k) ─► E(z) ┼──► [I] H0 (CMB)      (E6)
                                                   ├──► [I] H0 (BAO+BBN)  (E7)
                                                   ├──► [I] H0 (BAO+BBN+θ*)
[I] uncalibrated SN μ(z)+M_B degeneracy ──────────►├──► [I] H0 (inverse ladder)  (E8)
[I] SH0ES M_B (Cepheid-calibrated) ───────────────►└──► [I] r_d (SN-anchored)     (E9)
```

| Edge | Map | Assumptions (Plumb kind) |
|---|---|---|
| E1 | D/H, rates → ω_b | SM BBN with N_eff = 3.044 and η constant after BBN (PhysicalOntology); a nuclear-rate set (CalibrationAndInstrument, model-choice); D/H in metal-poor absorbers is primordial, negligible astration, ionisation correction (RegimeApproximation); Gaussian posterior (StatisticalModel) |
| E2 | (ω_b, ω_cb, N_eff, T₀, z) → r_s | Standard radiation content (PhysicalOntology); tight-coupling photon–baryon fluid; DE negligible pre-recombination; ν relativistic (RegimeApproximation); FLRW + GR (RegimeApproximation) |
| E3 | x_e(z) → z*, z_d | Standard atomic physics with α, m_e constant, no energy injection, no PMF clumping (PhysicalOntology); recombination code accuracy (bounded) |
| E4 | θ* → D_M(z*) | Peak-position interpretation needs early-ΛCDM phase shifts (N_eff alters the phase); lensing/ISW marginalised (StatisticalModel) |
| E5 | galaxy/Lyα clustering → distance ratios | Fiducial-template fit valid near fiducial (RegimeApproximation); reconstruction convention; galaxy–halo systematics; Gaussian compression (StatisticalModel). Already in `desi_bao.plumb` |
| E6 | θ*, ω's + E(z) → H0 | Late-time ontology (Λ, flatness, CDM growth if lensing is used): PhysicalOntology, **mandatory** |
| E7 | h r_d, Ω_m + r_d(ω_b, ω_m) → H0 | The same early-physics assumptions as the CMB r_d, but **CMB-anisotropy-free**; ΛCDM E(z) for 0 < z < 2.33 |
| E8 | BAO(r_d prior) + SN shape → H0 | r_d prior provenance (CMB, or BBN, or Lemos-Lewis); SN standardisation is z-independent; cosmography or ΛCDM shape at z < 0.15 |
| E9 | SN-calibrated M_B + BAO + SN → r_d | Cepheid/TRGB ladder correct; the same SN standardisation applies in calibrators and the Hubble flow |

**Structural identity (key to the tension).** BAO+SN together (no calibration) fix the
dimensionless shape E(z) and the product H0·r_d. Hence

H0^ladder / H0^early ≡ r_d^early / r_d^ladder.

DESI DR2 gives h r_d = 101.54 ± 0.73 Mpc. SH0ES gives H0 = 73.17 ± 0.86 [V, as quoted in
arXiv:2506.20707 §VI]. Together they imply r_d = 138.8 ± 1.9 Mpc (naive ratio in ΛCDM shape,
computed), vs CMB r_d = 147.09 ± 0.26: **a 4.3σ "r_d tension"**. Published equivalents:

- r_s = 136.7 ± 4.1 Mpc (Bernal, Verde & Riess 2016, arXiv:1607.05617 §5) [V].
- r_d = 137 ± 3 (stat) ± 2 (syst) Mpc (Arendse+2020, arXiv:1909.07986, using H0LiCOW + SN + BAO) [V-abs].

In Plumb, both of these should be a single `claim` that the two tensions are the **same
contradiction**: one conflict core containing {r_d^early, SH0ES M_B, BAO, SN shape}.

---

## 2. Key measurements and inferences

The "Origin / conditioned on" column states what the number is (M/I) and what it depends on.

| Quantity | Value ± σ | Reference (arXiv, loc.) | Origin / conditioned on |
|---|---|---|---|
| 10⁵ (D/H)_P | 2.527 ± 0.030 | 1710.11129 eq. 10 [V] | M (7 absorbers); primordial-D premise |
| 100 ω_b (BBN, theory rate) | 2.166 ± 0.015 ± 0.011 | 1710.11129 eq. 13 [V] | I \| SM BBN + Marcucci rate |
| 100 ω_b (BBN, empirical rate) | 2.235 ± 0.016 ± 0.033 | 1710.11129 eq. 14 [V] | I \| SM BBN + empirical d(p,γ) |
| ω_b (BBN, DESI prior) | 0.02218 ± 0.00055 | 2401.15054; DESI DR2 eq. 14 [V] | I \| SM BBN, PRyMordial rate marginalisation |
| ω_b (BBN, N_eff free) | 0.02196 ± 0.00063 | DESI DR2 eq. 15 [V] | I \| BBN + free N_eff |
| ω_b (BBN, LUNA) | 0.02233 ± 0.00036 | Mossa+2020 Nature 587, 210 | UNVERIFIED (talk value) |
| ω_b (Planck 2018 TTTEEE+lowE+lensing) | 0.02237 ± 0.00015 | 1807.06209 Tab. 2 [V] | I \| ΛCDM |
| ω_c (same) | 0.1200 ± 0.0012 | 1807.06209 Tab. 2 [V] | I \| ΛCDM |
| 100 θ* (Planck 2018) | 1.04110 ± 0.00031 | 1807.06209 Tab. 2 [V] | I \| early ΛCDM (weakly model-dependent) |
| τ (Planck 2018 lowE) | 0.0544 ± 0.0073 | 1807.06209 Tab. 2 [V] | I \| instantaneous-ish reionisation (tanh) |
| z*, z_d (Planck 2018) | 1089.92 ± 0.25, 1059.94 ± 0.30 | 1807.06209 Tab. 2 [V] | D \| standard recombination |
| r*, r_d (Planck 2018) | 144.43 ± 0.26, 147.09 ± 0.26 Mpc | 1807.06209 Tab. 2 [V] | D \| early ΛCDM, CAMB convention |
| H0 (Planck 2018 TTTEEE+lowE+lensing) | 67.36 ± 0.54 | 1807.06209 Tab. 2 [V] | I \| **flat ΛCDM late time** |
| A_L (Planck 2018 TTTEEE+lowE) | 1.180 ± 0.065 (Plik); 1.149 ± 0.072 (CamSpec) | 1807.06209 eqs. 36b, 37b [V] | I \| ΛCDM+A_L |
| N_eff (Planck 2018) | 2.99 ± 0.17 | 1807.06209 abstract [V] | I \| ΛCDM+N_eff (+BAO) |
| H0 (PR4 CamSpec TTTEEE) | 67.26 ± 0.49 | Rosenberg+22, 2205.10869 Tab. 5 [V] | I \| ΛCDM; ω_b = 0.02218 ± 0.00013, 100θ* = 1.04098 ± 0.00024, r_d = 147.40 ± 0.25 |
| H0 (PR4 HiLLiPoP TTTEEE) | 67.64 ± 0.52; +lensing 67.66 ± 0.49; +lensing+BAO 67.81 ± 0.38 | Tristram+24, 2309.10034 eq. 15, Tab. 5 [V] | I \| ΛCDM; τ = 0.058 ± 0.006 (eq. 14) |
| A_L (PR4 HiLLiPoP) | 1.039 ± 0.052 | 2309.10034 eq. 35 [V] | anomaly largely gone in PR4 |
| early-ΛCDM (PR4, Lemos-Lewis) | ω_b 0.02223 ± 0.00015; ω_c 0.1192 ± 0.0013; 100θ* 1.04103 ± 0.00026 | 2302.12911 Tab. I [V] | I \| early ΛCDM only; lensing/ISW/foregrounds marginalised |
| H0 (ACT DR6 alone) | 66.11 ± 0.79 | 2503.14452 Tab. (§7) [V] | I \| ΛCDM, Planck-τ prior |
| H0 (P-ACT) | 67.62 ± 0.50 | 2503.14452 eq. 39 [V] | I \| ΛCDM |
| H0 (P-ACT-LB) | 68.22 ± 0.36 | 2503.14452 eq. 40 [V] | I \| ΛCDM, **includes DESI DR1 BAO** |
| H0 (P-ACT-LB2) | 68.43 ± 0.27 | 2503.14452 eq. 41 [V] | I \| ΛCDM, **includes DESI DR2 BAO** |
| H0 (SPT-3G D1) | 66.66 ± 0.60 | 2506.20707 eq. 52 [V] | I \| ΛCDM |
| H0 (SPT+ACT) | 66.59 ± 0.46 | 2506.20707 eq. 53 [V] | I \| ΛCDM |
| H0 (CMB-SPA = P-ACT+SPT T&E + lensing) | 67.19 ± 0.38 | 2506.20707 eq. 54 [V] | I \| ΛCDM; 6.4σ vs SH0ES |
| (Ω_m, h r_d) CMB-SPA | 0.3175 ± 0.0055, 98.77 ± 0.69 Mpc | 2506.20707 Fig. 25 table [V] | I \| ΛCDM; 2.8σ vs DESI |
| N_eff (P-ACT-LB) | 2.86 ± 0.13; with BBN He+D 2.89 ± 0.11 | 2503.14454 eq. 30 / abstract [V] | I \| ΛCDM+N_eff |
| EDE (P-ACT-LB) | f_EDE < 0.12 (95%); H0 = 69.9 (+0.8, −1.5) | 2503.14454 eq. 16 [V] | I \| axion-like EDE n = 3 |
| PMF / mod-rec (P-ACT-LB) | H0 = 69.1 ± 0.5 / 69.6 ± 1.0 | 2503.14454 abstract [V] | I \| baryon clumping / free x_e(z) |
| varying m_e (P-ACT-LB; +SN) | m_e/m_e0 = 1.0096 ± 0.0060, H0 = 69.8 ± 1.1; 1.0063 ± 0.0056, H0 = 69.1 ± 1.0 | 2503.14454 eq. 19 [V] | I \| m_e(z_rec) ≠ m_e0 |
| m_e + Ω_k (CMB-SPA+DESI) | H0 = 70.8 ± 1.1 | 2506.20707 eq. 90 [V] | I; still >2σ from SH0ES (Q_MPCL ≈ 2.1σ) |
| Mod-rec (CMB-SPA T&E+DESI) | H0 = 69.55 ± 0.65 | 2506.20707 eq. 81 [V] | I; Δχ² = 14.2 for 7 dof, about 2σ |
| DESI DR2 BAO | Table IV (13 numbers, below) | 2503.14738 Tab. IV [V] | I \| fiducial Planck-2018 ΛCDM template (§4) |
| Ω_m, h r_d (DESI DR2) | 0.2975 ± 0.0086, 101.54 ± 0.73 Mpc, ρ = −0.92 | DESI DR2 eq. 17 [V] | I \| flat ΛCDM shape |
| H0 (DESI DR2 + BBN) | 68.51 ± 0.58 | DESI DR2 eq. 19 [V] | I \| ΛCDM + standard pre-rec r_d (eq. 2) |
| H0 (DESI DR1 + BBN) | 68.53 ± 0.80 | quoted in DESI DR2 §VI [V] | same |
| H0 (DESI DR2 + BBN + θ*) | 68.45 ± 0.47 | DESI DR2 eq. 20 [V] | θ* prior 100θ* = 1.04110 ± 0.00053 (Planck σ inflated by 75%, eq. 16) |
| H0 (DESI DR2 + CMB) | 68.17 ± 0.28; Ω_m 0.3027 ± 0.0036; ρ = −0.975 | DESI DR2 eq. 21 [V] | I \| ΛCDM |
| DESI vs CMB (ΛCDM) | 2.3σ (2.0σ without lensing); DR1 1.9σ | DESI DR2 eq. 18 [V] | χ² on (Ω_m, h r_d) |
| DESI+BBN vs SH0ES | 4.5σ (each of z < 1.1 and z > 1.1 is > 3σ) | DESI DR2 §VI, Fig. 9 [V] | CMB-independent |
| w0, wa (DESI+CMB) | −0.42 ± 0.21, −1.75 ± 0.58; 3.1σ; **H0 = 63.6 (+1.6, −2.1)** | DESI DR2 eq. 25, Tab. V [V] | I \| CPL |
| w0, wa (DESI+(θ*,ω_b,ω_bc)) | −0.43 ± 0.22, −1.72 ± 0.64; 2.4σ; H0 = 63.7 (+1.7, −2.2) | DESI DR2 eq. 24, Tab. V [V] | compressed CMB |
| w0, wa (+Pantheon+/Union3/DESY5) | 2.8σ / 3.8σ / 4.2σ; H0 = 67.51 ± 0.59 / 65.91 ± 0.84 / 66.74 ± 0.56 | DESI DR2 eqs. 26–28, Tab. V–VI [V] | I \| CPL |
| w0wa (CMB-SPA+DESI) | Δχ² = 11.6, 3.0σ | 2506.20707 Tab. VII [V] | I |
| BAO+BBN (pre-DESI) | 66.98 ± 1.18 (Addison+18, 1707.06547); 67.6 ± 1.0 and +r_s^CMB 68.30 ± 0.45 (Schöneberg+22, 2209.14330) | [V-abs] | I \| ΛCDM |
| Inverse ladder (BOSS) | H0 = 67.3 ± 1.1 | Aubourg+15, 1411.1074 [V-abs] | r_d from Planck |
| Inverse ladder (DES SN Y3) | 67.8 ± 1.3 | Macaulay+19, 1811.02376 [V-abs] | r_d from Planck |
| Inverse ladder (DES-SN5YR + DESI DR1) | 67.19 (+0.66, −0.64) (4th-order cosmography); flat ΛCDM 67.67 (+0.69, −0.68); M_B = −19.375 (+0.018, −0.017) | Camilleri+24, 2406.05049 Tab. 1 [V] | r_d ~ N(147.46, 0.28) Mpc from Lemos & Lewis |
| SH0ES M_B | −19.253 ± 0.027 | Riess+22, 2112.04510 (baseline fit, text after Tab. 6) [V value] | Cepheid ladder |
| r_d (SN/ladder-anchored) | 136.7 ± 4.1 (BVR16); 137 ± 3 ± 2 (Arendse+20); 138.8 ± 1.9 (computed, DESI DR2 h r_d / SH0ES) | [V], [V-abs] | ladder H0 + BAO |

DESI DR2 Table IV (marginal mean ± σ, including systematics) [V, 2503.14738v3]:

| Tracer | z_eff | D_V/r_d | D_M/r_d | D_H/r_d | r_{M,H} |
|---|---|---|---|---|---|
| BGS | 0.295 | 7.942 ± 0.075 | — | — | — |
| LRG1 | 0.510 | 12.720 ± 0.099 | 13.588 ± 0.167 | 21.863 ± 0.425 | −0.459 |
| LRG2 | 0.706 | 16.050 ± 0.110 | 17.351 ± 0.177 | 19.455 ± 0.330 | −0.404 |
| LRG3+ELG1 | 0.934 | 19.721 ± 0.091 | 21.576 ± 0.152 | 17.641 ± 0.193 | −0.416 |
| ELG2 | 1.321 | 24.252 ± 0.174 | 27.601 ± 0.318 | 14.176 ± 0.221 | −0.434 |
| QSO | 1.484 | 26.055 ± 0.398 | 30.512 ± 0.760 | 12.817 ± 0.516 | −0.500 |
| Lyα | 2.330 | 31.267 ± 0.256 | 38.988 ± 0.531 | 8.632 ± 0.101 | −0.431 |

**Provenance discrepancy (found here).** The released Gaussian likelihood
(`CobayaSampler/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_{mean,cov}.txt`, commit b7b8a36e9b,
2025-03-20) has the same means. But √diag(cov) is ~1% larger than Table IV for most entries and
**6% larger for LRG3+ELG1 D_M/r_d (0.1618 vs 0.152)**. Its r_{M,H} is also −0.347 instead of
−0.416. DR2 v1 Table IV agrees with v3, so this is not an erratum. The cause (Gaussian fit to the
posterior vs marginal moments, or a different systematics treatment) is UNVERIFIED. Rule: **pin one
artifact by sha256 and never mix Table IV with the released covariance.** Pins (scratchpad copies):

- mean: `9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585`
- cov: `252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509`

As in `desi_bao.plumb`, the Lyα rows are ordered D_H before D_M. The existing example's 13-row axis
matches this file layout.

---

## 3. Public data products

| Product | URL / location | Format, size | Licence | Compressed vs raw |
|---|---|---|---|---|
| Planck PR3 baseline likelihoods (clik: Commander, SimAll, Plik, Plik_lite, lensing) | https://pla.esac.esa.int (COM_Likelihood_Data-baseline_R3.00, code R3.10) | clik/FITS tarball, several hundred MB (UNVERIFIED) | ESA PLA terms: free with acknowledgement (UNVERIFIED wording) | Plik = multi-frequency with foreground nuisances; Plik_lite = foreground-marginalised binned CMB-only TT/TE/EE |
| plik_lite in Python | github heatherprince/planck-lite-py (Prince & Dunkley 2019, arXiv:1909.05869 UNVERIFIED ID) | ~3 MB repo: data vector + covariance | no licence file | **smallest faithful high-ℓ Planck artifact** (Gaussian, foregrounds already marginalised) |
| Planck PR3 chains (full grid) | PLA COM_CosmoParams_fullGrid_R3.01 | GB-scale zip (UNVERIFIED) | ESA | posterior samples: inference products |
| PR4 CamSpec (Rosenberg+22) | cobaya `planck_NPIPE_highl_CamSpec` (installed by `cobaya-install`; host UNVERIFIED) | text spectra + covariance | — | DESI DR2 baseline "CMB" |
| PR4 HiLLiPoP / LoLLiPoP | github planck-npipe/hillipop, planck-npipe/lollipop | cobaya likelihoods | GPL-3.0 | multi-frequency with foregrounds; LoLLiPoP gives τ |
| PR4 lensing (Carron+22) | github carronj/planck_PR4_lensing (UNVERIFIED) | bandpowers | — | — |
| ACT DR6 multi-frequency | github ACTCollaboration/act_dr6_mflike (+ LAMBDA, path UNVERIFIED) | cobaya | NOASSERTION | raw-ish spectra plus foreground model |
| **ACT DR6 lite** | github ACTCollaboration/DR6-ACT-lite | ~0.3 MB repo; foreground-marginalised CMB-only bandpowers + covariance | no licence file | **smallest faithful ACT artifact** |
| ACT DR6 lensing | github ACTCollaboration/act_dr6_lenslike | bandpowers | BSD-2-Clause | — |
| SPT-3G D1 | github SouthPoleTelescope/spt_candl_data + Lbalkenhol/candl | ~146 MB data repo; candl (JAX) | data: none stated; candl: MIT | multi-frequency + foreground model |
| **DESI DR2 BAO (Gaussian)** | github CobayaSampler/bao_data/desi_bao_dr2 | 472 B mean + 2.5 KB cov (13 rows); per-tracer files also present | no licence file | compressed BAO (ratios), Gaussian; see the provenance discrepancy in §2 |
| DESI DR1 BAO (Gaussian) | same repo, desi_2024_gaussian_bao_* | KB | — | DR1, kept for DR1 → DR2 supersession fixtures |
| desilike | github cosmodesi/desilike | framework | BSD-3-Clause | DESI's own likelihood code (also holds compressed CMB priors, UNVERIFIED) |
| DESI public catalogues | https://data.desi.lbl.gov/doc/releases/ | TB-scale | DR1 public, CC BY 4.0 (UNVERIFIED); DR2 catalogue public status UNVERIFIED | raw: out of scope |
| SDSS/eBOSS DR12/DR16 BAO | CobayaSampler/bao_data (sdss_DR16_*, sdss_DR12_*) | KB; **Lyα DR16 is a χ² grid (non-Gaussian)** | — | compressed |
| **Compressed early-universe CMB prior** | DESI DR2 App. A eqs. A1–A2 [V] | 3-vector + 3×3 | (paper) | the **smallest faithful CMB artifact** for BAO calibration |
| Lemos–Lewis early-ΛCDM | 2302.12911 Tab. I [V] | 5 means ± σ (no published covariance in the table) | — | compressed |
| Planck distance priors (R, l_A, ω_b) | Chen, Huang & Wang 2019, arXiv:1808.05724 (UNVERIFIED values) | 3-vector + cov | — | DESI DR2 found the results consistent (App. A [V]) |
| BBN codes | PRyMordial (github vallima/PRyMordial), PRIMAT, PArthENoPE | code | various | external backend |
| Recombination | HyRec-2 (MIT), CosmoRec | code | — | external backend |
| Boltzmann | CAMB (cmbant/CAMB), CLASS (lesgourg/class_public) | code | — | external backend; not reimplemented (rule 8) |

DESI DR2 App. A compressed CMB prior [V, eqs. A1–A2]. It was built from Lemos–Lewis CamSpec
early-universe chains and is marginalised over ISW, lensing and late effects:

```
μ(θ*, ω_b, ω_bc) = (0.01041, 0.02223, 0.14208)
C = 1e-9 × [[ 0.006621,  0.12444,  -1.1929 ],
            [ 0.12444,  21.344,   -94.001  ],
            [-1.1929,  -94.001,  1488.4    ]]
```

Implied σ = (2.57×10⁻⁶, 1.46×10⁻⁴, 1.22×10⁻³); ρ(θ*, ω_b) = +0.331, ρ(θ*, ω_bc) = −0.380,
ρ(ω_b, ω_bc) = −0.527 (computed). Note that θ* is printed to only 4 significant figures (0.01041).
That is 1.04100 in 100θ* units, compared with the eq. 16 value of 1.04110 and σ = 0.00026, so the
rounding of the printed mean is 0.4σ. **The printed mean is not exact enough to pin.** Take the
mean from the desilike/cobaya implementation or from Lemos–Lewis (UNVERIFIED where it lives) before
locking it.

Smallest artifact set for a faithful re-derivation of every early-side H0 in §2:
1. DESI DR2 Gaussian BAO (2 files, 3 KB).
2. BBN ω_b Gaussian (2 numbers, plus a 2×2 with N_eff).
3. θ* scalar, or the (θ*, ω_b, ω_bc) 3×3.
4. Recombination z_d(ω_b, ω_m) from a pinned HyRec-2 run, or the Aubourg formula with its bounded error.
5. Plik_lite or DR6-ACT-lite, only if the full ΛCDM CMB H0 is re-derived. That needs a Boltzmann
   backend, so it is out of scope for the pure kernel.

---

## 4. Systematics catalogue

| Systematic | Size / handling | Gaussian or bounded | Shared across | Assumption kind |
|---|---|---|---|---|
| Optical depth τ | Planck lowE 0.0544 ± 0.0073 (PR3), 0.058 ± 0.006 (PR4) [V] | Gaussian nuisance | **All CMB H0s**: ACT, SPT and CMB-SPA impose a Planck-derived τ prior, so the CMB "independent" H0s share τ | CalibrationAndInstrument + StatisticalModel; reionisation history shape is RegimeApproximation |
| Lensing amplitude A_L anomaly | PR3 1.180 ± 0.065 (2.7σ); PR4 1.039 ± 0.052 [V] | treat A_L as a model extension, not noise | Planck PR3 combinations | PhysicalOntology (ΛCDM lensing) |
| CMB foregrounds (CIB, tSZ, kSZ, radio/IR sources, Galactic dust) | nuisance parameters in multi-frequency likelihoods; marginalised into the covariance in lite likelihoods | Gaussian (lite) — but the lite form is **conditioned on the foreground model used to build it** | per experiment; kSZ is partly degenerate with cosmology | CalibrationAndInstrument |
| Calibration / polarisation efficiency / beams | e.g. ACT↔Planck cal factors, c_TE, c_EE | Gaussian nuisances | cross-experiment when combined (P-ACT) | CalibrationAndInstrument |
| Planck likelihood choice (Plik vs CamSpec vs HiLLiPoP) | H0 67.26–67.64 for the same sky | **bounded model-choice** (not an error to add in quadrature) | — | StatisticalModel; must be a declared alternative, never combined |
| Recombination theory | HyRec-2 vs CosmoRec ~0.1% in x_e (UNVERIFIED); σ(z_d) = 0.30 corresponds to 0.018% in r_d | bounded | all CMB + BAO+BBN | PhysicalOntology (standard atomic physics) + bounded code error |
| r_d fitting-formula error | 0.021% (Aubourg eq. 16), 0.119% (eq. 17) [V]; DESI eq. 2 unstated | **bounded** | BAO+BBN, inverse ladder | MathematicalPremise |
| r_d convention | CAMB vs EH98, 1–2% [V Aubourg; computed +2.5% for z_d] | not a systematic: a typing error | — | must be enforced by ObservableRole |
| BBN nuclear rates (d(p,γ), d(d,n), d(d,p)) | theory vs experiment shifts ω_b by Δ(100ω_b) = 0.07 (Cooke eqs. 13 vs 14) | **bounded model-choice**; PRyMordial treats it as Gaussian marginalisation (StatisticalModel premise) | BBN ω_b enters BAO+BBN H0 and the N_eff+BBN combinations | CalibrationAndInstrument |
| D/H astrophysics (astration, ionisation, line blending) | small at [O/H] < −2 | bounded | BBN | RegimeApproximation |
| BAO fiducial cosmology | α_AP systematic 0.18% (DR2, up from 0.1% in DR1, now tested with evolving DE) [V] | DESI adds it **in quadrature** to the statistical covariance | all DESI tracers (assumed uncorrelated across bins; App. B tests correlations) | RegimeApproximation `template_near_fiducial` |
| Galaxy–halo connection (HOD) | +1% (BGS) to +9% (LRG3+ELG1) on the α_iso error budget; 0.1–2% on α_AP [V] | quadrature in DESI | tracer-specific | RegimeApproximation |
| Lyα non-linear shift | Δα∥ = Δα⊥ = 0.3%, raising σ_iso to 0.7% [V] | quadrature | Lyα only | RegimeApproximation |
| BAO reconstruction convention | no separate number given | inside the above | — | StatisticalModel |
| SN standardisation (inverse ladder) | low-z offset of ~0.05 mag in DES-SN5YR claimed to drive the w0wa preference (Watkins+2026, arXiv:2606.18374 [V-abs]) | Gaussian + bounded | **shared low-z SNe between SH0ES Hubble flow, Pantheon+ and DES-SN5YR "historical" low-z** | CalibrationAndInstrument |

**Rule-6 conflict.** DESI's systematic errors are added in quadrature to the statistical covariance.
The bounded part cannot be separated back out of the published covariance. Plumb must therefore
record a `stat.bao_systematics_folded_gaussian : StatisticalModel` premise on the DESI inference,
rather than pretending the covariance is purely statistical. Treat this as a known, declared rule-6
exception at the data-product level.

---

## 5. Circularity and conditioning traps

1. **"CMB H0" means "CMB + flat ΛCDM late time".** It must carry `ontology.cosmological_constant`
   and `regime.flat`. Lemos–Lewis remove only growth dependence, not background dependence. In
   w0waCDM, CMB alone gives H0 = 83 (+20, −6) [V].
2. **"CMB" combinations often already contain BAO.**
   - P-ACT-LB (68.22) contains DESI DR1, and P-ACT-LB2 (68.43) contains DESI DR2.
   - DESI's "CMB" contains Planck+ACT lensing.
   - Combining P-ACT-LB with DESI again double-counts. Plumb's shared-symbol pooling must give each
     dataset a canonical identity, so that `desi_dr2_bao` appearing twice is rejected (P0315-like).
3. **BAO compression is conditioned on a fiducial ΛCDM template** (Planck 2018). Using DESI ratios
   to test ΛCDM vs the CMB is legitimate only inside `template_near_fiducial`. The existing example
   already encodes this as `valid when abs(predicted / fiducial - 1) <= 0.1`. The w0wa best fit
   (H0 = 63.6) must be checked against that domain.
4. **BBN ω_b vs CMB ω_b.** They agree (0.02218 ± 0.00055 vs 0.02237 ± 0.00015). Problems arise when
   they are swapped or mixed:
   - Using the CMB ω_b in "BAO+BBN" makes it no longer CMB-independent.
   - Using the CMB (ω_b, ω_bc) prior together with the full CMB likelihood double-counts.
   - The DESI θ* prior "matches the Planck result", so DESI+BBN+θ* is **not CMB-free**.
5. **N_eff appears on both sides.** ACT's "N_eff + BBN" (2.89 ± 0.11) uses BBN He/D abundances
   that themselves assume an N_eff-dependent BBN. The BBN ω_b prior with free N_eff has a 2×2
   covariance and must not be used as a 1D prior in N_eff models.
6. **Inverse-ladder r_d prior provenance.**
   - Camilleri+24 use r_d ~ N(147.46, 0.28) from Lemos–Lewis (Planck). The result is then
     CMB-calibrated, so comparing it with "CMB H0" is not an independent test.
   - Aubourg+15 and Macaulay+19 also use Planck r_d.
   - Only BBN-anchored r_d makes the inverse ladder CMB-free, and it still assumes standard
     pre-recombination physics.
7. **r_d vs H0 is one contradiction, not two.** Reporting "H0 tension 5σ" and "r_d tension 4σ" as
   separate findings double-counts the same conflict core. Plumb's indirect-contradiction engine
   should return one minimal core.
8. **SN sample overlap.** Pantheon+ and the SH0ES Hubble-flow sample share low-z SNe. The inverse
   ladder with Pantheon+ shape is therefore correlated with the SH0ES calibration chain at low z.
   This needs shared-nuisance pooling by SN identity.
9. **Likelihood alternatives on the same sky** (Plik / CamSpec / HiLLiPoP; PR3 vs PR4) are
   alternative inferences from one measurement. They must never be combined, and the spread between
   them is a model-choice bound.
10. **τ is shared** across "independent" CMB experiments through the Planck lowE prior.
11. **Fitting formulas calibrated on ΛCDM chains** (Aubourg, Brieden) are invalid for EDE, varying
    m_e, PMF or ΔN_eff outside their domain. Aubourg eq. 17 is the only one validated for
    3 < N_eff < 5. A bridge that uses them must carry `valid when` domain rules.
12. **The fiducial r_d inside the DESI template** (147.05 Mpc) is a convention, not a measurement.
    Ratios are invariant under it, but it must not leak in as a calibration.
13. **Printed rounding.** The DESI App. A θ* mean has only 4 significant figures. The 0.4σ error
   it introduces is enough to manufacture spurious tension in a certified recomputation.

---

## 6. Proposed Plumb encoding (pseudo-.plumb)

This mirrors the syntax in `examples/cosmology/desi_bao.plumb` and the `certified_quadrature` tests
in `src/evaluate/claims.rs`. Lines marked `-- GAP:` need new language or kernel features.

```plumb
-- std.cosmology.early  (proposed)
import std.cosmology
import std.atomic

assumption ontology.sm_radiation          : PhysicalOntology "Photons at T0 plus N_eff = 3.044 free-streaming SM neutrinos; no dark radiation."
assumption ontology.standard_recombination: PhysicalOntology "alpha, m_e constant; no energy injection; no baryon clumping (PMF)."
assumption ontology.sm_bbn                : PhysicalOntology "SM BBN, eta constant after BBN, no extra radiation."
assumption ontology.cold_dark_matter      : PhysicalOntology
assumption ontology.cosmological_constant : PhysicalOntology
assumption ontology.cpl_dark_energy       : PhysicalOntology "w(a) = w0 + wa (1 - a); phantom crossing allowed."
assumption ontology.early_dark_energy     : PhysicalOntology
assumption regime.flrw_gr                 : RegimeApproximation
assumption regime.de_negligible_pre_drag  : RegimeApproximation "rho_DE/rho_m < 1e-6 for z > z_d."
assumption regime.nu_relativistic_pre_drag: RegimeApproximation "sum m_nu <= 0.1 eV."
assumption regime.primordial_deuterium    : RegimeApproximation "Metal-poor absorbers: negligible astration."
assumption calibration.firas_t0           : CalibrationAndInstrument
assumption calibration.bbn_rate_set       : CalibrationAndInstrument "PRyMordial marginalisation over d(p,g), d(d,n), d(d,p)."
assumption stat.gaussian_bbn_posterior    : StatisticalModel
assumption stat.gaussian_early_cmb        : StatisticalModel "Lemos-Lewis/DESI App. A compression; lensing, ISW, foregrounds marginalised."
assumption stat.bao_systematics_folded    : StatisticalModel "DESI systematics added in quadrature to statistical covariance."

measurement t0_firas : Scalar[cmb.temperature_today, K]
  value 2.72548 K
  noise gaussian(sigma := 0.00057 K) assuming calibration.firas_t0          -- UNVERIFIED value

measurement dh_primordial : Scalar[bbn.deuterium_to_hydrogen, Dimensionless]
  value 2.527e-5
  noise gaussian(sigma := 0.030e-5)
  assuming regime.primordial_deuterium

-- BBN omega_b is an inference: D/H plus a nuclear network conditioned on SM BBN.
inference omega_b_bbn : Scalar[cosmo.omega_b, Dimensionless]
  value 0.02218
  noise gaussian(sigma := 0.00055) assuming stat.gaussian_bbn_posterior
  conditioned on bbn_network requires ontology.sm_bbn, calibration.bbn_rate_set
  derived from dh_primordial                                                -- GAP: inference 'derived from' a measurement via an external backend

artifact early_cmb_mean : Table  sha256 "<pin>"  axes early_cmb_axes  rows 3   -- (theta*, omega_b, omega_bc)
artifact early_cmb_cov  : Matrix sha256 "<pin>"  axes early_cmb_axes

inference early_cmb : Vector[early_cmb_axes, Dimensionless]
  value early_cmb_mean["value"]
  noise gaussian(cov := early_cmb_cov) assuming stat.gaussian_early_cmb
  conditioned on early_lcdm requires ontology.sm_radiation, ontology.standard_recombination, ontology.cold_dark_matter

-- z_d is an inference from a recombination backend, with a bounded code error.
inference z_drag : Scalar[cosmo.z_drag.camb, Dimensionless]
  value 1059.94
  bounded recombination_code : abs(delta) <= 0.1                            -- UNVERIFIED size (HyRec-2 vs CosmoRec)
  conditioned on hyrec2_v2_0 requires ontology.standard_recombination      -- GAP: versioned external backend producing z_d(omega_b, omega_m)

theory early_lcdm
  param omega_b  : Dimensionless
  param omega_cb : Dimensionless
  param N_eff    : Dimensionless
  param T0       : K
  param z_d      : Dimensionless
  grants ontology.sm_radiation, ontology.standard_recombination, ontology.cold_dark_matter,
         regime.de_negligible_pre_drag, regime.nu_relativistic_pre_drag, regime.flrw_gr
  def omega_g := 2.47298e-5 * (T0 / 2.7255 K)^4                             -- derive from std.core CODATA (k_B, hbar, c, G)
  def omega_r := omega_g * (1 + 0.2271073 * N_eff)
  def kappa   := 3 * omega_b / (4 * omega_g)
  def a_d     := 1 / (1 + z_d)
  def r_d     := (c / (100 km/s/Mpc)) * 2 / sqrt(3 * kappa * omega_cb)
                 * ln((sqrt(omega_cb * (1 + kappa * a_d)) + sqrt(kappa * (omega_r + omega_cb * a_d)))
                      / (sqrt(omega_cb) + sqrt(kappa * omega_r)))
  def r_d_quad := (c / (100 km/s/Mpc)) * integral(a in range(0, a_d), 1 / sqrt(3 * (1 + kappa * a) * (omega_r + omega_cb * a)))

-- Pass fixture: closed form equals the integral (certified).
claim rd_closed_form : abs(early_lcdm.r_d - early_lcdm.r_d_quad) <= 1e-9 Mpc
  at omega_b := 0.02237, omega_cb := 0.12237, N_eff := 3.044, T0 := 2.7255 K, z_d := 1059.94
  := by certified_quadrature

-- Pass fixture: reproduces CAMB to 0.03% (147.11 vs 147.09 Mpc).
claim rd_matches_camb : abs(early_lcdm.r_d / 147.09 Mpc - 1) <= 3e-4
  at omega_b := 0.02237, omega_cb := 0.12237, N_eff := 3.044, T0 := 2.7255 K, z_d := 1059.94
  := by interval_enclosure

-- Conflict fixture: EH98 z_d convention gives 150.76 Mpc, which must fail against the CAMB-convention value.
claim rd_eh98_convention_trap : abs(early_lcdm.r_d / 147.09 Mpc - 1) <= 3e-4
  at omega_b := 0.02237, omega_cb := 0.12237, N_eff := 3.044, T0 := 2.7255 K, z_d := 1020.7
  := by interval_enclosure                                                  -- expected: conflict

-- Structural: r_d depends on (omega_b, omega_cb, N_eff, T0, z_d) only, so it is h-free. This is what breaks the
-- (H0, r_d) -> (s H0, r_d / s) degeneracy of desi_bao.plumb once omega_b is pinned by BBN. omega_cb = Omega_m h^2
-- reintroduces h, so h r_d is not invariant in flat_lcdm_calibrated:
claim bao_bbn_breaks_scaling : not (forall s in (0, inf), invariant bao_bbn under H0 -> s * H0)
  := by exact_scaling                                                       -- GAP: negated invariance / identifiability goal shape

theory flat_lcdm_calibrated                                                 -- GAP: theory composition (early_lcdm x late model); flatten for now
  param H0      : km/s/Mpc
  param Omega_m : Dimensionless
  param omega_b : Dimensionless
  param N_eff   : Dimensionless
  param z_d     : Dimensionless
  grants ontology.cosmological_constant, ontology.cold_dark_matter, ontology.sm_radiation,
         ontology.standard_recombination, regime.flrw_gr, regime.template_near_fiducial
  def h        := H0 / (100 km/s/Mpc)
  def omega_cb := Omega_m * h^2 - 0.000644                                  -- one 0.06 eV eigenstate: omega_nu = sum m_nu / 93.14 eV
  def r_d      := early_lcdm.r_d(omega_b, omega_cb, N_eff, 2.7255 K, z_d)  -- GAP: calling another theory's def with arguments

bridge bao_bbn : flat_lcdm_calibrated -> desi_bao, omega_b_bbn             -- GAP: multi-target bridge
  | DM_over_rd, z => c * I_flat(z, Omega_m) / (H0 * r_d)
  | DH_over_rd, z => c / (H0 * E_flat(z, Omega_m) * r_d)
  | DV_over_rd, z => (z * DM_over_rd(z)^2 * DH_over_rd(z))^(1/3)
  | omega_b       => omega_b

-- w0wa late model: E(z) is elementary, so I(z) is certifiable on finite z ranges.
theory flat_w0wa_free_ruler
  param H0 : km/s/Mpc
  param Omega_m : Dimensionless
  param w0 : Dimensionless
  param wa : Dimensionless
  param r_d : Mpc
  grants ontology.cpl_dark_energy, regime.flrw_gr, calibration.supplied_ruler
  def E (z : Dimensionless) := sqrt(Omega_m * (1 + z)^3
       + (1 - Omega_m) * (1 + z)^(3 * (1 + w0 + wa)) * exp(-3 * wa * z / (1 + z)))
  def I (z_s : Dimensionless) := integral(z in range(0, z_s), 1 / E(z))

-- EDE (and other pre-recombination fixes) as a parametrised ruler shift; its correspondence limit is LCDM.
theory lcdm_rd_shift
  param H0 : km/s/Mpc
  param Omega_m : Dimensionless
  param delta_rd : Dimensionless                                            -- r_d = (1 + delta_rd) * r_d_std(omega_b, omega_cb, N_eff)
  grants ontology.early_dark_energy, ontology.cosmological_constant
  -- condition: delta_rd -> 0 recovers flat_lcdm_calibrated exactly (CorrespondenceCondition)

-- Fixtures for the tension itself
compare desi_bbn_vs_shoes : desi_bao, omega_b_bbn, shoes_h0 ~ flat_lcdm_calibrated
  at H0 := 70.5 km/s/Mpc, Omega_m := 0.2975, omega_b := 0.02218, N_eff := 3.044, z_d := 1059.94
  accept chi2 <= 25.0                                                       -- placeholder: fix from dof (13 BAO + omega_b + H0) before locking
  expect conflict declared_budget_exceeded                                  -- the CMB-free 4.5 sigma core
  := by gaussian_ldlt

compare desi_bbn_without_lambda : desi_bao, omega_b_bbn ~ bao_bbn_free_ruler_cpl
  expect blocked incompatible_conditioning by ontology.cold_dark_matter    -- template conditioning, as in desi_bao.plumb
  := by gaussian_ldlt

-- NonIdentifiable fixture: CMB theta* alone cannot fix H0 under CPL.
claim cmb_h0_cpl_nonidentifiable : forall s in (...), invariant theta_star_bridge under (H0, w0, wa) -> (...)
  := by lean                                                                -- GAP: numerical non-identifiability (degenerate direction) is not an exact scaling
```

**Measurement vs inference assignments.**
- `measurement`: FIRAS T₀, quasar D/H, LUNA S-factors, SN light-curve photometry, CMB maps
  (never ingested directly).
- `inference`: ω_b^BBN, θ*, (θ*, ω_b, ω_bc)_CMB, the Planck/ACT/SPT ΛCDM parameter posteriors,
  z_d and z*, DESI BAO ratios (template-conditioned), Ω_m and h r_d.
- `prediction`/derived: r_d, r*, every H0 from the early side.
- `convention`: N_eff = 3.044 as an SM value, the fiducial r_d = 147.05 Mpc, CAMB r_d definition,
  T₀ = 2.7255 K in the fitting formulas.

**Kernels needed (Rust, pure).**
- Interval enclosure of sqrt and ln. This exists (`interval_enclosure`) and suffices for the
  closed-form r_s.
- Certified quadrature on finite ranges. This exists (Gauss–Legendre 3 + Jet6 remainder in
  `num.rs`). Needs extension:
  - (a) user-defined E(z) with radiation, for D_M(z*) to z = 1090. Currently `I_flat` is
    matter+Λ only. Dropping radiation shifts D_M(z*) by 0.49% (computed). With radiation, and
    m_ν treated as pure matter, I get 100θ* = 1.04138 vs Planck 1.04110 ± 0.00031, a ~1σ residual
    from the neutrino treatment alone. At the θ* precision of 0.025%, neither shortcut is
    acceptable.
  - (b) CPL E(z), which contains exp; it should work already if `def` integrands are supported.
  - (c) Massive-neutrino ρ_ν(a), a Fermi–Dirac integral. This needs a nested certified integral or
    a fitting formula with a bounded error.
- Profile-likelihood interval certification. `compare` is a fixed-point χ² (see the note in
  `joint_mean.plumb`). Claims like "H0 ∈ [67.9, 69.1] at Δχ² ≤ 1, profiled over Ω_m" need
  interval branch-and-bound over nuisance parameters. **This is the main missing kernel** for
  turning H0 inferences into certified claims.
- Root-finding with interval Newton, for solving h r_d(h) = target.
- Out of kernel, as versioned backends: recombination (HyRec-2), BBN network (PRyMordial),
  Boltzmann codes (CAMB/CLASS), MCMC. Rule 8 forbids reimplementing these.

**Language gaps.**
1. Local or workspace module `import` with stacked results. The resolver currently whitelists
   `std.*` names only (`src/syntax/resolve.rs`).
2. Theory composition (early × late) and calling another theory's `def` with arguments.
3. Multi-target bridges that span a BAO vector and a scalar prior.
4. `inference … derived from` a measurement through an external backend, with a pinned backend
   version.
5. ObservableRole sub-typing for r_d conventions.
6. Numerical non-identifiability claims (a degenerate direction that is not an exact scaling).
7. Declaring mutually exclusive alternatives (Plik / CamSpec / HiLLiPoP) and giving their spread
   as a model-choice bound.
8. Dataset identity to catch double-counting when a "CMB" product already embeds BAO.

---

## 7. What this side cannot establish

- **It cannot determine H0 without a late-time model.** Every early-side H0 (CMB, BAO+BBN,
  BAO+θ*, inverse ladder) is conditioned on E(z) over 0 < z < z*. Under CPL the CMB alone is
  non-identifiable, and DESI+CMB under CPL moves H0 *down* to 63.6 (+1.6, −2.1). **Late-time DE of
  the DESI-preferred kind worsens the H0 tension.** Removing it (Turner & Huterer 2026,
  arXiv:2606.05358: ladder H0 up to −2.5 km/s/Mpc under w0wa; abstract-level, UNVERIFIED detail)
  is a ladder-side effect, not an early-side one.
- **It cannot distinguish "r_d is smaller" from "the ladder is miscalibrated".** The early side
  together with BAO and SN fixes only H0 r_d. The tension is a statement about the product. Which
  factor is wrong lies outside this subgraph.
- **It cannot certify z_d or z* from first principles inside Plumb.** They come from a recombination
  ODE solved by an external backend. Plumb can only bound the code error and check how sensitive
  the result is to it.
- **It cannot rule out pre-recombination new physics generically.** It can only test parametrised
  families. Current status:
  - EDE: f_EDE < 0.12, H0 ≤ 70.
  - ΔN_eff: N_eff = 2.86 ± 0.13, i.e. a *lower* value, which raises r_d.
  - Varying m_e: +Ω_k gives 70.8 ± 1.1.
  - PMF: 69.1 ± 0.5.
  - Modified recombination: 69.6 ± 1.0.

  None of them reaches 73 at the CMB–DESI level, and none is preferred over ΛCDM [V, 2503.14454;
  2506.20707]. A ~7% reduction in r_d with the CMB still fitting remains unexcluded only in
  less-constrained or tuned models.
- **It cannot settle the BBN nuclear-rate question.** The theory vs empirical d(p,γ) rate
  difference was 3σ-level in ω_b in Cooke 2018. LUNA reduced it, but the rate set is still a
  model choice that propagates almost one-to-one into the BAO+BBN H0 error.
- **It cannot re-derive full-likelihood CMB numbers.** The pure kernel cannot reproduce Planck,
  ACT or SPT H0s (68.43, 67.19, …) without a Boltzmann backend. Plumb can only *consume* them as
  conditioned inferences and check their combinations and conditioning.
- **It cannot validate BAO compression outside the fiducial neighbourhood.** That includes the
  w0wa best fit, whose Ω_m is about 0.35. The template-validity domain must be checked, not assumed.

Proposed resolutions, classified by which assumption they break and how r_d and H0 move:

| Class | Example | Assumption broken | r_d | H0 (CMB+BAO) | Status |
|---|---|---|---|---|---|
| Pre-recombination expansion | EDE (Poulin+19, arXiv:1811.04083; Hill+22: 70.9 (+1.0, −2.0) with ACT DR4 [V]) | `ontology.cosmological_constant`-only DE at z > 3000 | ↓ | ↑ to ~70 | f_EDE < 0.12 (P-ACT-LB) [V] |
| Extra radiation | ΔN_eff > 0, self-interacting DR | `ontology.sm_radiation` | ↓ (3.2% per unit, Aubourg) | ↑ | data prefer N_eff ≤ 3.044 [V] |
| Recombination timing | varying m_e (Sekiguchi & Takahashi 2021, arXiv:2007.03381 UNVERIFIED), varying α | `ontology.standard_recombination` | ↓ (z* up) | ↑ to ~69–71 | m_e/m_e0 = 1.006 ± 0.006 (P-ACT-LBS) [V] |
| Baryon clumping | PMF (Jedamzik & Pogosian 2020, arXiv:2004.09487 UNVERIFIED) | `ontology.standard_recombination` | ↓ | 69.1 ± 0.5 | not preferred [V] |
| Late DE / phantom | w0wa (DESI) | `ontology.cosmological_constant` at z < 2 | = | ↓ (63.6 CMB+DESI; 66.7 with DESY5) | 2.8–4.2σ preference over ΛCDM [V], but in the wrong H0 direction |
| Local void | Kenworthy+19 (arXiv:1901.08681 UNVERIFIED) | homogeneity at z < 0.1 (ladder-side) | = | local only | constrained by SN Hubble-flow uniformity |
| Curvature | Ω_k ≠ 0 | flatness | = | ↑ slightly (68.50 ± 0.33 DESI+CMB) [V] | Ω_k consistent with 0 |

Structural theorem worth formalising (Aylor+2019, arXiv:1811.00537; Knox & Millea 2020,
arXiv:1908.03663; both UNVERIFIED IDs): **with BAO+SN fixing h r_d and the shape at z < 2.3,
any late-time-only modification leaves r_d unchanged, so it cannot raise H0 without breaking BAO+SN.**
Within Plumb this is an `invariant` claim: under any modification of E(z) restricted to
z < z_max with fixed h r_d, r_d^early is unchanged, so H0 = (h r_d)/r_d^early × 100 is unchanged.
