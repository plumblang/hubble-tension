# Plumb gaps exposed by the Hubble ladder

Updated on **Plumb 0.0.0 Wave 1 (`09abc8b`)**, executable SHA-256 `b787322b6159eb8476e56fd9e2e0bf79b5ccd25761bcfdcf4fb02f6e57297ff7`, embedded standard library `std_lock_sha256 = e399041ca872c922a617222136fe81fd29c2924df6802e4ec1ed6461c70d8c7e`. All **38** modules, **23** numeric artifacts, **35** golden receipts, **314** findings, and **247** inline expectations pass cleanly.

## Resolved in Wave 1 (`09abc8b`)

- **Local conditioning grants in joint blocks + candidate grant quarantine** (formerly Gap #1 and K0 #3): candidates can no longer forge referee grants across roles or scopes. Replaying Phase 1 candidates on `09abc8b` cleanly blocked loose grants in `cand_early_rd_shift`, `cand_delta_neff`, `cand_lcdm_bao_point`, and the baseline cores.
- **Canonical embedded `std_lock_sha256`** (formerly Gap #4): embedded receipts now record the exact `std/lock.json` digest (`e399041c...`) without requiring `--std`.
- **Validated scalar noise `sigma = sqrt(...)`** (formerly Gap #8 scalar part): reproduced the 1×1 R22 covariance result (`χ² = 0.34943498443`) directly as a scalar inference in `ladder/early_inverse_t1.plumb`.
- **Logarithmic scaling normalization** (formerly Gap #9): `exact_scaling` now proves absolute-scale invariance directly on `M_B + 5 * log10(D_L / 10 pc)` in `ladder/sne_ia.plumb`.
- **Adaptive consistency-graph quadrature** (K0 #10): unlocked the coupled T1 early-universe inverse ladder (`early_inverse_t1.plumb`) and 22-knot Union3 + DESI DR2 + CC + Age CPL audits (`cand_w0wa_xcal.plumb`).

## Open compiler and kernel work, in priority order

1. **Native GLS certification & PSD / rank-deficient covariance projection (M1 / Wave 2).**
   - `artifact r22: FITS` and `fit r22: data ~ linear by validated_gls` are still required to verify raw SH0ES (3,492 × 47) and H0DN reductions inside Plumb rather than consuming externally projected JSON factors.
   - **New Phase 2 discovery (H0DN null-mode residual):** Replaying H0DN (*A&A* **708**, A166, 2026) revealed that its released `255 × 255` covariance has **rank 183** (72 null directions), and the vector `v = (+1, -1, -1, +1)` across `(N3147/N4258, N3147/LMC, M101/N4258, M101/LMC)` satisfies `C v = 0` and `Aᵀ v = 0` while carrying an **exact nonzero data contrast `vᵀ Y = 0.150 mag`** (`ladder/h0dn_network.plumb`). `validated_gls` must never silently apply a Moore–Penrose pseudoinverse over nonzero null-space contrasts: it should refuse unprojected singular covariances with a diagnostic reporting null-space residuals, or accept a verified explicit range-basis projection `(Bᵀ Y, Bᵀ A, Bᵀ C B)`.

2. **Certified bracketed root-finding (`certified_root`) for non-FLRW geometry.**
   - Wiltshire's **Timescape** tracker (`ladder/timescape.plumb`) has a unique monotone root $x(z) \in (0, 1]$ of the rational polynomial $P(x; F, z) = (1+z)^3(2+F)^3 x^6 S(x)^4 - [2(1-F)+3Fx^3]^3 = 0$. Without a bracketed interval root primitive (checking opposite endpoint signs and monotone derivative enclosure), Timescape can only predict at emission coordinate $x$ rather than observed redshift $z$.

3. **Parameter-dependent integration limits and non-integer power endpoints.**
   - Passing a parameter-derived bound such as `z_star` into `integral(...)` fails with `integration limits must be exact`, forcing manual change-of-variables onto `[0, 1]` in `early_inverse_t1.plumb`, `timescape.plumb`, and `cosmic_age.plumb`.
   - In `cosmic_age.plumb`, a CPL age integrand containing `x^8.7` failed interval certification at the `x = 0` endpoint while `x^9` certified cleanly. Interval `pow` for non-integer positive exponents on intervals containing zero needs clean outward enclosure.

4. **Quadrature memoization and parallel module validation (roadmap T1 latency target).**
   - `early_inverse_t1.plumb` (40 findings) took ~181 s and `cand_w0wa_xcal.plumb` (22-knot Union3 + 13-row DESI DR2 + 15-row CC + Age) took ~250 s under load; sequential `plumb validate` across all 38 modules took ~9.5 minutes, far above the roadmap's T1 ≤ 10 s target. Caching interval/quadrature evaluations across repeated boxes/findings and parallelizing `plumb validate` across modules will cut wall-clock latency by an order of magnitude.

5. **Enforceable row/object provenance across releases and projections (Wave 2A).**
   - Shared upstream dataset lineage is currently wired through explicit observed nodes (`derived from`). Machine-checkable row/object manifests are needed so overlapping SN catalogues (Pantheon+, Union3, DES-Dovekie, SH0ES), DESI DR1/DR2 tracers, and CF4 velocity reconstructions detect exact vs partial overlaps automatically.

6. **Tier promotion (`supersedes_for`), versioned external backends (K5), and exhaustive relaxation / holdout scoring (K1/K2 / Wave 3).**
   - `supersedes_for`, `backend`, `variant` / `relaxable` minimal-hitting-set enumeration (`Accommodation` vs `Explains@T`), and `noise tabulated(...)` for asymmetric posterior grids (TDCOSMO, GW, FRB, KiDS-Legacy) remain open for Wave 3.

7. **Nonlinear bounded scalar comparisons.**
   - Scalar `ngc4258_maser ~ geometric_anchor_points` at `mu = 29.397 mag` still yields `Unassessed(NoApplicableChecker)` with `bounded_gaussian` and `Unresolved(OptimizerInconclusive)` with `consistency_graph` even though interval claims certify the exact same distance function.

## Curated `std/` promotion candidates (selective)

Only foundational, survey-independent definitions belong in `plumb/std/`:
- Relativistic radiation-density factor and curvature-dependent transverse distance mapping $D_M(z; \Omega_k)$.
- Singularity-free $a = x^2$ cosmic-age quadrature helper and Etherington distance-duality role/identity $\eta(z) = D_L / ((1+z)^2 D_A)$.

All survey-specific reductions, calibration networks, and alternative cosmological models (SH0ES R22, H0DN, Union3, Moresco CC, DES-Dovekie, Timescape, KBC local void, screened fifth-force stellar calibrations) stay in `plumb-hubble`.

## Scientific inputs and open empirical obligations

| Outstanding input or target | What the current verified data establish |
| --- | --- |
| Claim 4 (DES-Dovekie legacy transfer $\Delta M_{\text{legacy}}$ under CPL) | Union3 carries one common intercept and no DES-versus-legacy column, so freeing $\Delta M_{\text{legacy}}$ leaves all four covered blocks in `cand_w0wa_xcal.plumb` invariant. Measuring its true CPL impact requires the matched 1,820-row Dovekie vector, selection mask, and Schur-complement precision submatrix. |
| Timescape radiation era & non-FLRW BAO transfer | `timescape.plumb` proves wall-age collapse below 13.3 Gyr across $F \in [0.65, 0.80]$ at $H_0 = 73.04$ and refuses FLRW-conditioned DESI DR2 (`Blocked(IncompatibleConditioning)`). Full T1/T3 evaluation requires a non-FLRW BAO transfer and matched radiation-era Buchert backend. |
| Nonlinear $\Lambda$LTB ray & HBK20 trajectory | `local_void.plumb` excludes a sharp linear-GR $z = 0.07$ step against Kenworthy+19 ($\chi^2 = 90.78$ vs $1/36$) and leaves HBK20 clocks/CMB uncovered (`5/5` uncovered). Full-void tests require a matched nonlinear LTB ray solver and galaxy-level CF4 likelihood. |
| Full early-CMB damping tail for varying-$m_e$ / modified recombination | `early_inverse_t1.plumb` shows flat varying $m_e$ at $1.03$ ($H_0 = 73.82$) explodes DESI DR2 BAO to $\chi^2 = 57.11$, while curved $\Omega_k = -0.005$ ($H_0 = 71.11$) reduces BAO to $14.64$. Both candidates refuse the standard early-CMB compression and leave full damping-tail spectra open for a K5 Boltzmann backend. |
| Full cross-method covariance on matched Cepheid/TRGB/JAGB hosts | Across 10 NGC 4258-only hosts (`same_host_differential.plumb`), geometric anchor uncertainty cancels algebraically ($\chi^2 = 5.059710$ rational-identical at $0.032$ and $0.320$ mag) and unscreened fifth forces $x \in [0.04, 0.20]$ are excluded ($\chi^2 \ge 18.50$), leaving $x \le 0.0384$ at $B = 3.85$. Full shared-exposure cross-method photometry covariance remains unverified upstream. |
