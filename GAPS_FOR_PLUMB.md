# Plumb gaps exposed by the Hubble ladder

Audited against **Plumb `166ccc3`** (embedded `std_lock_sha256 = 2043f374191b78c19d0e3e664b09b502c25c0c9fa0c2d381612b12cd193de6ac`) and **`plumb-hubble` `4346e75`** (46 modules, 35 artifacts, 39 receipts, unified backbone scope `hubble.backbone_t1`, and batch triage harness `scripts/triage_papers.py` — all passing `plumb fmt --check`, `plumb lock --check .`, `plumb validate .`, `verify_receipts.py`, and `triage_papers.py`).

Plumb has no version names before its first major release: it is just Plumb—never `v1`/`v2`/`v3`, waves, or phases. Builds are named by commit or `0.0.x` release tag (wire file-format tags like `plumb.table/v1` refer strictly to JSON schema tags).

---

## Resolved since `4224fb2` (landed on Plumb `166ccc3` & `plumb-hubble` `4346e75`)

- **Workspace `/v0` → `/v1` migration, unified backbone scope (`hubble.backbone_t1`), and batch triage harness (`plumb-hubble` `4346e75`):** All 32 JSON artifacts, 6 scripts, 46 `.plumb` modules, `plumb.lock`, and 39 receipts are migrated and passing. `ladder/backbone.plumb` defines the 9-block, 10-observable data-disjoint scope (`zero joint.excluded`) plus companion scopes and `scripts/triage_papers.py`.
- **Predictive-surplus `Accommodation` gate & `supersedes_for` tier-fallback routing (`166ccc3`):** `AuditStatus::Accommodation` + `audit_summary.accommodation` (`parameters`, `conflict_core`, `relabeled_assumptions`) catches baseline-core-only knobs automatically (verified live on `papers/screened_fifth_force.plumb` → `accommodation / reduce_freedom`). `supersedes_for <obs> when not <assumptions>` routes conditioning-blocked scope blocks to deeper-tier referee observations (`P0323 InvalidSupersession`, `unsatisfied_conditioning`, trust-boundary quarantined).
- **Shared quadrature memoization, fractional `pow` at zero, and `certified_root` (`166ccc3`):** Bounded deterministic quadrature caching spans graph findings, box subdivisions, and dense covariance paths (>10× step reduction in cache regression) alongside interval-valued limits in ordinary comparisons; `pow` cleanly encloses nonnegative intervals touching `0` for positive fractional/interval exponents (`[0, 1]^(87/10)`, cosmic age); `certified_root(x in range(lo, hi), residual)` encloses monotone roots across parameter boxes with unit preservation.

- **Native projected GLS & cross-module factors (`fit ... projected by B`, `emit`, `pin`):**
  - Linear GLS certification, explicit basis projection (`projected by B` verifying $\ker B^\top \subseteq \ker C$ and $B^\top C B \succ 0$), null-dimension/discarded-contrast receipt diagnostics, and typed affine factor emission/pinning (`body.emitted`) are implemented (`src/evaluate/compare/fit.rs`).
  - **Raw SH0ES R22 (3,492×47 FITS) verified natively on `80aa15a`:** Direct `fit ... ~ linear(L) ... by validated_gls` on the pinned upstream FITS files certified $\chi^2_{\min} \in [3552.75858, 3552.76010]$ (3,445 dof, $H_0 \approx 73.04$) and emitted affine $M_B$ + flow coordinates. Wiring this with source-ordered manifests into `plumb-hubble` is now a `plumb-hubble` `M1` task, not a Plumb kernel blocker.
  - **Raw H0DN V00 (255×255 CSV) finding:** Passing the decimal-exported 255×255 covariance and rectangle basis $B$ into native `projected by B` cleanly returned `Blocked(NonPositiveDefiniteCovariance)` (`projection does not span the covariance range`) because exact decimal arithmetic on the published CSV leaves $\|CN\|_\infty \approx 5.04 \times 10^{-18} \neq 0$ across all 72 null directions. Closing native H0DN requires either an exact source-backed covariance construction preserving the structural null space or an explicitly specified rounding-aware projection model (see Open #8 below).
- **Transitive upstream `active_biases` reporting:** `Kernel::active_biases` (`src/evaluate/compare/forward.rs`) now walks the full transitive `value` dependency stack in evaluation order, deduplicating stages and preserving shared-stage metadata even when numeric responses cancel.
- **Parameter-dependent integration limits in `consistency_graph`:** Interval-valued integration limits work inside `consistency_graph` via normalized `x = a + (b - a)t` quadrature (covered by pass/conflict regressions). *(Ordinary/claim/large-validated evaluators still enforce exact endpoints; see Open #4.)*
- **Parallel `plumb validate` & disk SPD certificate memo:** `plumb validate` runs modules in parallel workers (`src/runner/mod.rs`), and authenticated SPD certificates + scope-pack manifests cache on disk (`src/runner/memo.rs`).
- **Nonlinear bounded scalar comparisons:** Re-verified on `80aa15a` that NGC 4258 maser at $\mu = 29.397\ \mathrm{mag}$ ($\chi^2 \le 9$) returns `compared` ($\chi^2 \approx 3.89 \times 10^{-5}$) under both `bounded_gaussian` and `consistency_graph`, while stacking the maser distance with its derived modulus still correctly refuses shared data.
- **All 10 historical K0 holes & core K1 audit contract:** Candidate quarantine (`P0341`/`P0342`/`P0343`), role-scoped grant authority, `--witness` with wide parameter boxes, `--parent` hash chains, complexity ledger (`price`, constant-folded `numeric_literals`, `dropped_assumptions`, unused-parameter `vacuous`), per-block $\chi^2$ cuts + `global_joint`, `chi2_min` bounds, `q_dmap`, bounded MARCO all-MUS enumeration (20-core cap), workspace module+artifact lock enforcement, selective-import closure, and Planck $(H_0, r_d)$ shared-posterior refusal are all landed.

---

## Open compiler and kernel work (priority order for arXiv triage)

1. **Exact `BigRational` LDLT scaling, `validated_consistency` bounded systematics, and active-dimension splitting (`src/evaluate/compare/consistency.rs`).**
   - Exposed during `hubble.backbone_t1` bring-up (`4346e75`):
     - A 56-row exact JSON `Matrix` joint B&B (`MAX_BB_NODES = 4096`) stalls in exact `BigRational` LDLT, whereas routing large covariances through validated floating-point LDLT finishes in ~45 s.
     - `validated_consistency` currently evaluates bounded systematics by worst-case interval envelope rather than existential search, causing wide deterministic boxes (such as `t1_cooke_baryons`'s `bbn_nuclear_rates + within_rate_sensitivity`, whose worst corner is $\chi^2 \approx 43 > 9$) to return `unresolved (bound_too_loose)` even at valid witnesses.
     - `Problem::split` cycles round-robin over all active dimensions, so a 4D conflict core inside a 9D `global_joint` hits `MAX_BB_NODES = 4096` before pruning. Splitting preferentially on dimensions read by tight/conflicting blocks avoids stalling.

2. **Scope `open`-entry semantics & machine-readable static refusal records (`src/check/audit_summary.rs`, `src/bin/plumb.rs`).**
   - Every `open` line in a scope produces `Unassessed(NoCatalogueEntry)`, forcing `audit_summary` to `uncovered`. Separating non-blocking `open_checks` metadata from executable coverage lets scopes document future holdouts without blocking `NotContradicted` (currently avoided by omitting `open` lines from `hubble.backbone_t1`).
   - Static refusals (`P0341`/`P0342`/`P0343`, type/unit/lock errors) exit with code 2 without emitting a structured JSON refusal record for batch triage scripts.
   - Also extend `--witness` completeness checking to cover parameters read only by a `supersedes_for`-routed observation.

3. **`variant` / `relaxable` systematic knobs & hitting sets (`src/syntax/`, `src/check/audit.rs`).**
   - `variant` / `relaxable` with cited ceilings, minimal stretch $\lambda$, and relaxation-basis hitting sets supports systematic-conspiracy audits (`L-*` classes).

4. **Optional / non-blocking depth (for finalists and side probes):**
   - **Versioned external physics backends (T3):** Pinned CLASS/CAMB + full CMB likelihood manifests with published code-discrepancy bounds, tagged `backend-evaluated`.
   - **Asymmetric posterior grids (`noise tabulated(...)`):** For TDCOSMO lensing, GW sirens, FRB, and KiDS-Legacy side probes.
   - **Rounding-aware or exact-construction support for H0DN 255×255 covariance:** To complement the already-certified 183×183 range-projected covariance (`validated_ldlt`) with a native raw-to-projected GLS check.

---

## Curated `std/` promotion candidates (selective)

Only foundational, survey-independent definitions belong in `plumb/std/`:
- Relativistic radiation-density factor and curvature-dependent transverse distance mapping $D_M(z; \Omega_k)$.
- Singularity-free $a = x^2$ cosmic-age quadrature helper and Etherington distance-duality role/identity $\eta(z) = D_L / ((1+z)^2 D_A)$.

All survey-specific reductions, calibration networks, and alternative cosmological models (SH0ES R22, H0DN, Union3, Moresco CC, DES-Dovekie, Timescape, KBC local void, screened fifth-force stellar calibrations) stay in `plumb-hubble`.

---

## Scientific inputs and open empirical obligations

*(Historical verification records below were certified on Plumb `4224fb2` and are pending replay on `80aa15a` after the `/v0` → `/v1` migration.)*

| Target | Verified status (`4224fb2`, pending `80aa15a` replay) & remaining scientific work |
| --- | --- |
| **SH0ES R22 native 3,492×47 FITS (`M1`)** | **Kernel unblocked on `80aa15a`** ($\chi^2_{\min} \in [3552.75858, 3552.76010]$ verified directly on pinned FITS). Needs source-ordered manifests, row IDs, and integration into `ladder/` before Paper II publication. |
| **Claim 4 (DES-Dovekie legacy transfer $\Delta M_{\text{legacy}}$ under CPL)** | **Verified on 22-bin survey-separated GLS split** (`ladder/dovekie_claim4.plumb`): freeing $\Delta M_{\text{legacy}} = +0.03743 \pm 0.01205\ \mathrm{mag}$ in flat $\Lambda$CDM drops $\chi^2$ by $-8.4901$ ($37.0545 \to 28.5644$), beating 2-parameter CPL ($29.6039$) and cutting residual CPL gain to $\Delta\chi^2 = -0.4085$. Full CMB damping tail remains T3 backend work. |
| **H0DN 255×255 range-projected GLS & V00–V99** | **183×183 SPD certified via `validated_ldlt`** ($\chi^2 \in [117.559682, 117.559682]$; $H_0 = 73.4988 \pm 0.8088$; 72 null host-anchor rectangles with 65 nonzero contrasts up to $+0.151\ \mathrm{mag}$; 43 variants replayed). Native 255×255 projection blocked on decimal CSV rounding ($\|CN\|_\infty \approx 5.04 \times 10^{-18}$). |
| **Pantheon+ SH0ES-disjoint SN shape & HoytFixLowZ** | **Verified on 20-bin GLS factor** (1,298 `zHD > 0.01` rows, 281 SH0ES CIDs removed): flat $\Lambda$CDM+BAO $\chi^2 = 42.7607$ vs CPL $37.2924$ ($\Delta\chi^2 = -5.47$); HoytFixLowZ increases CPL preference to $\Delta\chi^2 = -7.57$. |
| **Timescape radiation era & non-FLRW BAO transfer** | Pointwise bracketed roots and wall-age collapse ($< 13.3\ \mathrm{Gyr}$ across $F \in [0.65, 0.80]$ at $H_0 = 73.04$) certified; FLRW-conditioned DESI DR2 cleanly refused. Full box evaluation needs `certified_root`; full T1/T3 needs non-FLRW BAO transfer & radiation-era Buchert backend. |
| **Nonlinear $\Lambda$LTB ray & HBK20 trajectory** | Nonlinear GR $\Lambda$LTB equal-bang-time shell integral certified ($\delta_c = -0.43286$ for $H_{\text{core}} = 73.04$); matched Camarena+22 $P_3$ rays strongly disfavored by SN shape. Galaxy-level CF4 velocity likelihood and HBK20 clocks/CMB remain open. |
| **Full early-CMB damping tail (varying-$m_e$, modified recomb, EDE)** | Flat varying $m_e$ ($1.03$) explodes DESI DR2 BAO to $\chi^2 = 57.11$; curved $\Omega_k = -0.005$ reduces BAO to $14.64$. Standard early-CMB Gaussian cleanly refuses, leaving full damping-tail spectra for optional T3 Boltzmann backends. |
| **Cross-method Cepheid/TRGB/JAGB photometry covariance** | 10 NGC 4258-only hosts prove exact algebraic anchor cancellation ($\chi^2 = 5.059710$ rational-identical at $0.032$ and $0.320\ \mathrm{mag}$) and exclude unscreened fifth forces $x \in [0.04, 0.20]$ ($\chi^2 \ge 18.50$). Full shared-exposure cross-method photometry covariance remains unverified upstream. |
