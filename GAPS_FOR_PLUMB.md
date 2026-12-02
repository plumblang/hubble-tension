# Plumb gaps exposed by the Hubble ladder

Updated on **Plumb `4224fb2`**, executable SHA-256 `7039eeb83f9014dce100c815c4723f3d9bfdbbf586d8f5e2ea16856ea1462cf2`, embedded standard library `std_lock_sha256 = 94c71a5b811dfd44e68089afa0663dee6e88392cd71bacbb0357278c841e5a53`. All **41** modules, **35** numeric artifacts, **38** golden receipts, **370** findings, and **298** inline expectations pass cleanly with zero diagnostics.

Plumb has no version names before its first major release: it is just Plumb, never v1/v3, a wave or a phase. Builds are named by commit.

## Resolved at `4224fb2`

- **Pure CSV/FITS numeric readers & `validated_ldlt`:** CSV `layout matrix` covariances route through validated floating-point LDLT with certified `[chi2.lo, chi2.hi]` bounds. This enabled direct Plumb certification of the full **183×183** range-projected H0DN V00 SPD covariance (`chi2 = [117.559682, 117.559682]` in `< 0.5 s` in `ladder/h0dn_network.plumb`), the **22-bin** survey-separated DES-Dovekie covariance (`ladder/dovekie_claim4.plumb`), and the **20-bin** SH0ES-disjoint Pantheon+ covariance (`ladder/pantheon_disjoint.plumb`).
- **Release/catalogue row & object identity tracking:** `catalogue`, `release`, and `release`-bound `Axes` manifests mechanically detect overlapping SN releases (`pantheon_std_hoyt_overlap` in `ladder/pantheon_disjoint.plumb`).
- **Frozen scope policies, complexity ledger (`audit_summary`), MARCO all-MUS cores & `Q_DMAP`:** Exercised live on `hubble.dovekie_claim4` / `cand_dovekie_cpl_xcal.plumb` (`status: uncovered`, `next_action: escalate_tier`, `price = 7`).

## Resolved at `09abc8b`

- **Local conditioning grants in joint blocks + candidate grant quarantine** (formerly Gap #1 and K0 #3): candidates can no longer forge referee grants across roles or scopes. Replaying the earlier candidates on `09abc8b` cleanly blocked loose grants in `cand_early_rd_shift`, `cand_delta_neff`, `cand_lcdm_bao_point`, and the baseline cores.
- **Canonical embedded `std_lock_sha256`** (formerly Gap #4): embedded receipts now record the exact `std/lock.json` digest (`e399041c...`) without requiring `--std`.
- **Validated scalar noise `sigma = sqrt(...)`** (formerly Gap #8 scalar part): reproduced the 1×1 R22 covariance result (`χ² = 0.34943498443`) directly as a scalar inference in `ladder/early_inverse_t1.plumb`.
- **Logarithmic scaling normalization** (formerly Gap #9): `exact_scaling` now proves absolute-scale invariance directly on `M_B + 5 * log10(D_L / 10 pc)` in `ladder/sne_ia.plumb`.
- **Adaptive consistency-graph quadrature** (K0 #10): unlocked the coupled T1 early-universe inverse ladder (`early_inverse_t1.plumb`) and 22-knot Union3 + DESI DR2 + CC + Age CPL audits (`cand_w0wa_xcal.plumb`).

## Open compiler and kernel work, in priority order

1. **Native GLS certification (`fit ... by validated_gls`) & PSD / rank-deficient covariance projection.**
   - `artifact r22: FITS` and `validated_ldlt` landed at `4224fb2`; `fit r22: data ~ linear by validated_gls` is still required to verify raw SH0ES (3,492 × 47) and H0DN reductions inside Plumb rather than consuming externally projected factors.
   - **H0DN null-mode residual (now projected via explicit `{0, 1}` basis $B$ in `scripts/project_h0dn.py`):** Auditing H0DN (*A&A* **708**, A166, 2026) established that all 72 null directions of the released `255 × 255` covariance (rank 183) are spanned by 72 exact `{-1, 0, +1}` host-anchor rectangles across the 37 R22 HST Cepheid hosts × 3 anchors, of which **65 carry nonzero data contrasts** $v^\top Y \neq 0$ (up to $+0.151\ \mathrm{mag}$ on N3147/MW and $+0.150\ \mathrm{mag}$ on N3147/LMC). `validated_gls` must refuse unprojected singular covariances or accept a verified explicit range-basis projection `(Bᵀ Y, Bᵀ A, Bᵀ C B)`.

2. **Transitive upstream `active_biases` reporting (`src/evaluate/compare/mod.rs:138-161`).**
   - When an observable inherits upstream `noise` or `shared` bounded stages through `value <upstream>` (as `t1_cooke_baryons` inherits `cooke_rate_envelope`'s `±0.00016` noise and `bbn_nuclear_rates` `±0.000345` bounded box), `stack_value` propagates both mathematically into `consistency_graph` (verified by litmus test on `4224fb2`), and `assumptions`/`limited_by` record them, but `fn active_biases` only walks direct stages on the leaf observable and omits the upstream stages from receipt metadata.

3. **Certified bracketed root-finding (`certified_root`) for non-FLRW geometry.**
   - Wiltshire's **Timescape** tracker (`ladder/timescape.plumb`) has a unique monotone root $x(z) \in (0, 1]$ of the rational polynomial $P(x; F, z) = (1+z)^3(2+F)^3 x^6 S(x)^4 - [2(1-F)+3Fx^3]^3 = 0$. Bracketed root claims are certified pointwise in `ladder/timescape.plumb`, while a built-in `certified_root` primitive is needed to predict directly at observed redshift $z$ across parameter boxes.

4. **Parameter-dependent integration limits and non-integer power endpoints.**
   - Passing a parameter-derived bound such as `z_star` into `integral(...)` fails with `integration limits must be exact`, forcing manual change-of-variables onto `[0, 1]` in `early_inverse_t1.plumb`, `timescape.plumb`, `local_void.plumb`, and `cosmic_age.plumb`.
   - In `cosmic_age.plumb`, a CPL age integrand containing `x^8.7` failed interval certification at the `x = 0` endpoint while `x^9` certified cleanly. Interval `pow` for non-integer positive exponents on intervals containing zero needs clean outward enclosure.

5. **Quadrature memoization and parallel module validation (roadmap T1 latency target).**
   - `early_inverse_t1.plumb` (40 findings) and `cand_w0wa_xcal.plumb` (22-knot Union3 + 13-row DESI DR2 + 15-row CC + Age) still take ~180–250 s sequentially under adaptive quadrature. Caching interval/quadrature evaluations across repeated boxes/findings and parallelizing `plumb validate` across modules will cut wall-clock latency by an order of magnitude.

6. **Tier promotion (`supersedes_for`), versioned external backends (K5), and exhaustive relaxation / holdout scoring (K1/K2).**
   - `supersedes_for`, `backend`, `variant` / `relaxable` minimal-hitting-set enumeration (`Accommodation` vs `Explains@T`), and `noise tabulated(...)` for asymmetric posterior grids (TDCOSMO, GW, FRB, KiDS-Legacy) remain open.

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
| Claim 4 (DES-Dovekie legacy transfer $\Delta M_{\text{legacy}}$ under CPL) | **Verified at T1/T2 compressed (`ladder/dovekie_claim4.plumb`, `scripts/project_dovekie.py`).** Using SHA-256-pinned `DES-Dovekie_HD.csv` + `STAT+SYS.npz` compressed into a 22-bin survey-separated GLS split (6 legacy `IDSURVEY != 10` + 16 DES `IDSURVEY = 10`, matching full 1,820-row and Schur-complemented 1,738-row likelihoods to $\Delta\Omega_m = 10^{-5}$ and $\Delta(\Delta M) = 10^{-5}\ \mathrm{mag}$): freeing $\Delta M_{\text{legacy}} = +0.03743 \pm 0.01205\ \mathrm{mag}$ in flat $\Lambda$CDM drops $\chi^2$ by $-8.4901$ ($37.0545 \to 28.5644$), beating 2-parameter CPL with common intercept ($29.6039$, $\Delta\chi^2 = -7.4507$), and collapsing the residual CPL preference to $\Delta\chi^2 = -0.4085$ ($w_0 = -0.9761, w_a = +0.0586$). Full damping-tail CMB spectra remain open for a K5 Boltzmann backend. |
| H0DN 255×255 range-projected GLS & V00–V99 | **Verified (`ladder/h0dn_network.plumb`, `scripts/project_h0dn.py`).** Explicit `{0, 1}` range basis $B$ (255×183) and `{-1, 0, +1}` null basis $N$ (255×72) reproduce $H_0 = 73.4988 \pm 0.8088$, $\chi^2 = 117.5597$ to $< 10^{-11}$, catalog all 65/72 nonzero null contrasts (up to $+0.151\ \mathrm{mag}$), verify all 43 V00–V99/O1/O2 variants against *A&A* **708** Table 4, and certify $\chi^2 \in [117.559682, 117.559682]$ directly on the 183×183 SPD covariance in Plumb via `validated_ldlt`. |
| Pantheon+ SH0ES-disjoint SN shape & HoytFixLowZ | **Verified (`ladder/pantheon_disjoint.plumb`, `scripts/project_pantheon.py`).** Removing all 281 SH0ES-flagged CIDs leaves 1,298 `zHD > 0.01` rows (1,228 CIDs), compressed into a 20-bin GLS factor with `catalogue`/`release` identity: flat $\Lambda$CDM+BAO gives $\chi^2 = 42.7607$ vs CPL $37.2924$ ($\Delta\chi^2 = -5.47$); HoytFixLowZ shifts $\Omega_m$ up by $+0.0083$ and increases CPL preference to $\Delta\chi^2 = -7.57$ ($46.4594 \to 38.8863$). Disjoint 4-probe combination with R22 $M_B$ + Planck $r_d$ certifies Hubble-tension conflict. |
| Timescape radiation era & non-FLRW BAO transfer | `ladder/timescape.plumb` certifies bracketed roots and BAO ratios at $z = 0.510, 2.330$, proves wall-age collapse below $13.3\ \mathrm{Gyr}$ across $F \in [0.65, 0.80]$ at $H_0 = 73.04$, and refuses FLRW-conditioned DESI DR2. Quantitative cross-checks (`scripts/verify_inhomogeneous.py`) give $\Delta\chi^2 = +49.24$ vs flat $\Lambda$CDM on conditional DESI DR2, $+3.91$ on Pantheon+20, and $+6.17$ on Dovekie22 (free $\Delta M_{\text{legacy}}$). Full T1/T3 evaluation still requires a non-FLRW BAO transfer and radiation-era Buchert backend. |
| Nonlinear $\Lambda$LTB ray & HBK20 trajectory | `ladder/local_void.plumb` certifies the exact nonlinear GR $\Lambda$LTB equal-bang-time shell integral by `certified_quadrature` ($\delta_c = -0.43286$ for $H_{\text{core}} = 73.04$, 9.4% shallower than linear $-0.4737$). Matched nonlinear Camarena+22 $P_3$ rays (`scripts/verify_inhomogeneous.py`, $\min R' = 0.2985 > 0$) yield $\Delta\chi^2 = +114.85$ (Pantheon+20) / $+52.50$ (Dovekie22) at $r_B = 300\ \mathrm{Mpc}$ and $+147.36$ / $+149.89$ at $450\ \mathrm{Mpc}$. Galaxy-level CF4 velocity likelihood and HBK20 clocks/CMB remain open. |
| Full early-CMB damping tail for varying-$m_e$ / modified recombination | `early_inverse_t1.plumb` shows flat varying $m_e$ at $1.03$ ($H_0 = 73.82$) explodes DESI DR2 BAO to $\chi^2 = 57.11$, while curved $\Omega_k = -0.005$ ($H_0 = 71.11$) reduces BAO to $14.64$. Both candidates refuse the standard early-CMB compression and leave full damping-tail spectra open for a K5 Boltzmann backend. |
| Full cross-method covariance on matched Cepheid/TRGB/JAGB hosts | Across 10 NGC 4258-only hosts (`same_host_differential.plumb`), geometric anchor uncertainty cancels algebraically ($\chi^2 = 5.059710$ rational-identical at $0.032$ and $0.320$ mag) and unscreened fifth forces $x \in [0.04, 0.20]$ are excluded ($\chi^2 \ge 18.50$), leaving $x \le 0.0384$ at $B = 3.85$. Full shared-exposure cross-method photometry covariance remains unverified upstream. |
