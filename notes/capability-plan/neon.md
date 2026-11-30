# Plumb Capability Plan — End-to-End System Architecture & Language Ergonomics (Neon)

**Audited baseline:** `plumb` `main` @ `f34b552` (2026-11-30); `plumb-hubble` `research/01–05`, `notes/prior-design-sweep-2026-11-30.md`, `notes/neon-style-advice.md`.

---

## 1. Decisions

| Decision | Position | Confidence | One-line rationale |
| --- | --- | --- | --- |
| **D1. Scope of inference** | **(b) Untrusted proposer + trusted kernel** as primary architecture, keeping tiny native **(c)** for exact affine & $\le 4$D boxes; reject **(a)**-only and **(d)**. | **High** | Summaries-only misses baked-in assumptions ($q_0=-0.55$) and can't test new theories; full MCMC/Boltzmann in-kernel violates Rule 8; Lean's proposer/kernel split gives speed without inflating the trusted computing base. |
| **D2. Structural vs numerical** | **50/50 weight, strictly staged:** structural & graph gates run first as O(ms) kill-switches before any numerical check. | **High** | Scaling invariances ($H_0 r_d$, $M_B - 5\log H_0$, MSD), conditioning, cycle, and data-overlap gates prove half the Hubble thesis and prune >90% of invalid swarm candidates in milliseconds. |
| **D3. Parameter passing & `fix`/`free`/`pin`/`profile`** | Emit typed `inference` summaries carrying **$(\hat{\theta}, \Sigma_{\text{stat}}, J_{\text{nuis}}, J_{\text{bound}}, \text{leaves}, \text{ledger})$** (or 1D/2D `tabulated` likelihoods for non-Gaussian probes); `pin` desugars to a joint factor; `fix`/`free` obey verdict polarity. | **High** | Retaining unmarginalised nuisance/bounded Jacobians preserves cross-module pooling and cancellation (e.g., NGC 4258 across Cepheids & TRGB) without shipping opaque MCMC chains. |
| **D4. Joint vs sequential fits** | **Joint** whenever rungs share data rows, off-diagonal covariance, or nonlinear coupling; **sequential** only when sufficiency holds, gated mechanically on row-level `DataLeaf`, folded systematics, and `valid when`. | **High** | Sequential stacking of SH0ES $H_0$ into $w_0 w_a$ or reusing Pantheon+ in TDCOSMO is silently invalid unless the kernel blocks data reuse, folded systematics, and fiducial mismatch. |
| **D5. Progressive-fidelity tiers & promotion** | **T0** (structural + published summaries) → **T1** (compressed $\theta_*, \omega_b, r_d$, DESI 13-row, binned SN, tabulated side probes) → **T2** (R22 FITS, Pantheon+, H0DN, versioned Boltzmann tables); **T3** (pixels/photometry/BBC sims) **out of scope**. Strict zero-conflict + held-out validation ratchet. | **High** | Fast T0/T1 filters let a swarm screen thousands of candidates cheaply while T2 + sealed validation scopes prevent overfitting compressed summaries. |
| **D6. Performance** | **<50 ms** (T0), **<0.5 s** witness / **<5 s** conflict (T1), **<2 s** warm kernel / **5–60 s** w/ proposer (T2) via validated f64 Cholesky, directed-rounding f64 intervals, witness-first fast path + parallel box checks, and CAS caching. | **High** | Live benchmarks on `f34b552` show BigInt-interval B&B exceeds 27 s on a *feasible* 15-row DESI+SH0ES check and exact-$\mathbb{Q}$ LDLT is $O(n^{4.3})$; witness checking + f64 validated LA gives a $10^3\text{–}10^5\times$ speedup. |
| **D7. Swarm interface & verdicts** | `plumb audit <cand.plumb> --scope <locked> --tier T_k --json` returning 4-bucket verdicts + tamper-evident attempt chains. "Not contradicted" = single global witness (`P0340`) passing global $\chi^2$ + subset $Q_{\text{DMAP}}$; "better" = certified $\Delta\mathrm{AIC}$ with honest $k_{\text{eff}}$, campaign Bonferroni $+2\ln M$, and sealed validation split. | **High** | Without a single global witness, trial-factor correction across $M$ attempts, assumption quarantine, and a held-out scope, an LLM swarm will p-hack its way to bogus "resolutions". |
| **D8. Do-not-build** | **No** in-kernel MCMC/HMC/Bayesian evidence, **no** in-kernel Boltzmann/recombination PDE solver, **no** general nonlinear optimizer, **no** T3 pixel/BBC pipeline, **no** semantic JSON schemas, **no** hitting-set truth ranker, **no** shell execution inside `.plumb`, **no** Turing-complete scripting or "% verified" scores. | **High** | Keeps the trusted kernel small, pure, auditable, and strictly faithful to `AGENTS.md` Rules 1, 2, 5, 6, 8. |

---

## 2. Current state (`main` @ `f34b552`) & corrections to `research/05`

`research/05` was audited at `81150ea`. Six feature commits landed since (`5051c57`, `45d6b20`, `e4b6d00`, `cc59863`, `23f3ec7`, `f34b552`), retiring much of Track A and parts of Tracks C–D. *(Note: the local working tree also has uncommitted Milestone 4 files under `std/astronomy/*`, `std/cosmology/*`, `std/data/*`; below distinguishes committed `f34b552` from in-flight files.)*

### What works today on committed `main` (`f34b552`)
- **Real `.plumb` `std/` + lockfiles + CLI wiring:** `std/core.plumb:7-16` defines `c, h, hbar, k_B, AU, pc, m_e, G` as `convention`s; `std/cosmology.plumb:4-8` defines `E_flat` and `I_flat` in `.plumb` (no Rust cosmology builtins remain; `src/syntax/resolve.rs:38` has only `inf, ones, pi`). `src/loader/mod.rs:133-517` verifies `std/lock.json` and discovers ancestor `plumb.lock`, loading both std and workspace artifacts into `MemoryStore` and writing real `std_lock_sha256` and `inputs_sha256` into `plumb.receipt/v1`. Wired into `plumb check [--out] [--std]` and `plumb lock [--check]` (`src/bin/plumb.rs:38-56`, `src/runner/mod.rs:83-168`).
- **New syntax & units:** `convention`, top-level `bounded` (`src/syntax/ast.rs:94-104`), selective/aliased imports (`ast.rs:12-29`), interval bindings `at p in [lo, hi]` (`ast.rs:259-262`), and units `d, yr, J, K, arcsec, mas, uas` (`src/domain/units.rs:78-156`, `DimRatVec` in `src/syntax/ir.rs:105-159`).
- **Unified dependency graph, lineage gates & affine stacking:** Iterative Tarjan SCC cycle detection (`P0330`) across imports, defs, conventions, theory defs, bridge arms, observables, obligations, and `scope ... after` (`src/evaluate/graph.rs:268-526`, wired in `src/check.rs:165`). `derived from` resolves and enforces topological `BlockedByUpstream` (`graph.rs:534-595`, `check.rs:233-287`). `DataLeaf` (`TableColumn`, `TableWhole`, `LiteralOrigin`) gates `detect_aliased_data_leaves` (`UnknownDatasetDependence`) and `detect_circular_calibration` (`CircularCalibration`) in `compare.rs:1810-1820` and `consistency.rs:1366-1371`. Affine stacking (`value a - b`, `compare.rs:2662-2760`) cancels shared Gaussian nuisances and shared `bounded` terms by canonical `(module, symbol)` key while preserving their assumptions on the ledger (`ledger.rs:12-230`).
- **Certified `consistency_graph` kernel:** `src/evaluate/consistency.rs:28-1482` supports heterogeneous multi-observable compares (`elab.rs:1634`), pools shared Gaussian and `bounded` systematics by canonical `(module, symbol)` key (`:263-283, 369-420`), runs exact affine coordinate-descent QP with convexity minorants (`:853-937`) or nonlinear interval B&B (`:1133-1189`, `MAX_BB_NODES = 4096`) through integrals (`:705-780`), detects `SystematicsLimited` (`:1455-1476`), and isolates **one** greedy minimal conflict core (`:1236-1305`).

### Empirically verified runs & newly uncovered bugs on `f34b552`
Built release/debug binaries into isolated `/tmp` target dir against `git archive f34b552` + throwaway temp workspaces:
1. **`plumb validate examples` (release):** passed — 12 modules, 9 artifacts, 47 findings in **4.14 s** (`desi_bao.plumb`: **1.81 s**; `joint_mean.plumb`: **0.002 s**).
2. **Dimensionless $r_d$ `certified_quadrature` (release):** factoring `c / H100` outside `integral(...)` passed in **0.291 s** (vs 305 s in SI units, confirming `num.rs:825` / `claims.rs:738` still use absolute $10^{-11}/10^{-12}$ widths).
3. **Multi-file workspace lock + check + trace:** `plumb lock`, `plumb lock --check`, affine cancellation `cal_b - cal_a`, `consistency_graph` conflict core, real `std_lock_sha256` in `receipt.json` all worked.
4. **Live Bug 1 — Selective-import closure (`src/syntax/resolve.rs:101-139`):** `import rungs.local (cal_a, cal_b)` fails with `P0120` on `mock_zp` (a `bounded` term inside `rungs.local` used by `cal_a`/`cal_b`) because selective import queues `lib_mod.imports` but omits same-module dependencies of imported items.
5. **Live Bug 2 — Monolithic theory `grants` leakage (`src/evaluate/ledger.rs:126-153`):** `planck_2018_h0, shoes_2022_h0 ~ flat_lcdm_hubble_network` pulled `regime.template_near_fiducial` (a BAO premise!) onto a Planck-vs-SH0ES finding because `grants` lives only on the whole `theory`, not per `bridge`.
6. **Live Bottleneck 3 — Nonlinear B&B latency (`consistency.rs:705-755, 1133-1189`):** a *feasible* 15-row DESI+SH0ES+Planck `consistency_graph` over `[65,76]×[145,149]×[0.26,0.34]` exceeded **27 s** in release build (killed) because blind B&B evaluates 8-panel BigInt `Jet6` quadrature per DESI row per node with no witness proposal.

### Corrections to `research/05` (what is now done vs still open)

| `research/05` item | Status on `f34b552` | Remaining gap (if any) |
| --- | --- | --- |
| **A1** Multi-file loader & CLI | **Done** (`runner/mod.rs:83-98`, `resolve.rs:80-161`) | Add `--workspace`; verify workspace *module* pins on `check` (currently only artifacts verified, `loader/mod.rs:494-508`); fix selective-import closure bug. |
| **A2/A3** Workspace lockfile & real receipt hashes | **Done** (`loader/mod.rs:225-345, 481-515`) | `compare_receipts` (`evaluate/mod.rs:126-182`) does not yet refuse differing `std_lock_sha256`. |
| **A4** Angle/time units + `convention` | **Mostly done** (`domain/units.rs:78-156`) | Add `rad` (for $\theta_*$), `Gyr`, `Msun`. |
| **R7** Cross-module `bounded` pooling | **Done** (`consistency.rs:263-283`, `compare.rs:2482-2509`) | Needs Jacobian retention across `fit` emissions (D3). |
| **C0** Heterogeneous joint compares | **Done in `consistency_graph`** (`elab.rs:1634`) | `gaussian_ldlt` / `bounded_gaussian` still enforce homogeneous roles. |
| **C3** Box feasibility/infeasibility | **Partial** (`consistency.rs:1133-1189`) | Too slow on quadrature; no witness proposal; no emitted confidence box. |
| **D1** Cycles & lineage gates | **Mostly done** (`graph.rs:435-975`) | `DataLeaf` is table/column-level only; needs **row/object-ID** granularity for SN calibrator/HF & TDCOSMO overlap. |
| **B1–B4, C1–C2, D2–D3** | **Still open** | Binary FITS/CSV readers, per-row step budget (`compare.rs:31`), validated f64 Cholesky/intervals, relative quadrature tol, `fit` + emitted inferences (`check.rs:94` `emitted_artifacts` empty), symmetric tension/$Q_{\text{DMAP}}$, `variant` + all-MUS hitting sets, `CheckerRegistry` vs `elab.rs` method-list sync, terminal unit spacing (`report/mod.rs:39`). |

---

## 3. End-to-End System Architecture and Language Ergonomics

### 3.1 System Architecture: Pure Trusted Core vs Untrusted Outer Shell

Everything semantic stays in `.plumb` (`AGENTS.md` Rule 2) and everything certifying stays in the pure Rust core (Rule 1). Heavy computation (solvers, Boltzmann codes, caching, swarm orchestration) lives strictly outside the trust boundary:

```text
  HUMANS / SWARM AGENT
    ├─ submits: candidate.plumb + optional untrusted proposal.json (θ̂, q̂, Σ̂, dual u, box cover)
    ▼
┌────────────────────────────── OUTER I/O & ORCHESTRATION SHELL ──────────────────────────────┐
│  CLI / JSON (`plumb check | lock | audit | trace | compare`)                                │
│  ├─ Loader (`src/loader/`): verifies exact-byte `std/lock.json` + workspace `plumb.lock`    │
│  ├─ CAS Cache (`.plumb/cache/`): keyed by `(ir_sha256, inputs_sha256)` & `(cov_sha, nuis)`  │
│  ├─ External Proposers (versioned, opt-in): SciPy/iminuit/JAX/Cobaya -> proposal sidecar    │
│  ├─ External Physics Backends (versioned, pinned): HyRec-2/CAMB -> locked FITS/CSV tables   │
│  └─ Evidence (`src/evidence/`): atomic `receipt.json` (attempt chain) + emitted summaries   │
└────────────────────────────────────────────┬────────────────────────────────────────────────┘
                                             │ &[SourceFile], &dyn ArtifactStore, Option<&Proposal>
                                             ▼
┌─────────────────────────────── PURE TRUSTED RUST KERNEL ────────────────────────────────────┐
│  1. Syntax (`src/syntax/`): parse -> multi-module resolve (w/ transitive local closure)     │
│     -> unit/role/epistemic elab -> P0341 no-shadowing -> canonical IR (`ir_sha256`)         │
│  2. Premise & Lineage Graph (`src/evaluate/graph.rs`): P0330 cycles, row-ID `DataLeaf`      │
│     aliasing, `CircularCalibration`, sequential-stacking validity, bridge-scoped ledgers    │
│  3. Tiered Verification Kernels (`src/evaluate/`):                                          │
│     • Stage 0 (O(ms)): `exact_scaling`, `exact_symbolic`, conditioning, `valid when`, DoF   │
│     • Stage 1 (witness): `validated_gls` (Rump f64 Cholesky + normal eqs + Σ̂ residual),     │
│       witness-at-θ̂ check, single global witness across scope (`P0340`)                      │
│     • Stage 2 (universal): affine dual `Lᵀu=0` check; parallel f64-interval B&B box cover;  │
│       symmetric `q_dmap`; all-MUS enumeration & hitting sets over `variant` relaxations     │
│  4. Deterministic Output: `AuditBody` (`BTreeMap`s) + `EmittedInference` payloads           │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Three architectural invariants that make the whole system click:**
1. **Zero-replay external dependency:** A receipt emitted after an external solver run stores the certified witness/certificate digest; re-verifying a `receipt.json` or re-checking with the pinned proposal sidecar invokes **zero external processes**.
2. **Pure-core caching without impurity:** The pure kernel never touches disk; the runner passes an optional `PrecomputedHints` struct (e.g., cached f64 Cholesky factor $\tilde{L}$ for a locked matrix SHA-256). The kernel *still verifies* Rump's cheap a-posteriori certificate on $\tilde{L}$ (or re-uses cached verified `Finding`s only when `(plumb_version, std_lock_sha256, inputs_sha256, obligation_ir_sha256)` match bit-for-bit).
3. **Swarm CLI/JSON contract (`plumb audit`):**
   ```sh
   plumb audit candidate.plumb --scope ladder.scopes.hubble_t1 --tier T1 \
     --std vendor/plumb/std --lock-check --proposer iminuit_v1 \
     --predecessor receipts/attempt-0041/receipt.json --out receipts/attempt-0042 --json
   ```
   Returns `plumb.receipt/v1` plus a structured `audit_summary` JSON object with:
   - `buckets`: `{ conflicts: [{obligation, cores, hitting_sets, q_dmap}], compared: [...], systematics_limited: [...], blocked: [{obligation, reason, missing}] }`
   - `global_witness`: single shared $\theta^*$ across the scope (or `P0340` `GlobalWitnessConflict` if two obligations pass individually at incompatible $\theta_1 \ne \theta_2$)
   - `score`: `{ delta_chi2_enclosure: [lo, hi], delta_k_eff, delta_aic_cert, campaign_attempts_M, bonferroni_threshold, quarantine_count }`
   - `next_action`: typed machine directive (`promote_to_T2` | `prune_conflict` | `supply_witness` | `fix_blocked:<reason>` | `ready_for_validation_scope`).

### 3.2 Concrete `.plumb` Language Surface (Six Minimal Additions)

Built directly atop today's `.plumb` grammar (`src/syntax/ast.rs`), avoiding keyword bloat:

1. **Binary artifacts & fidelity tiers:**
   - `artifact r22_C : Matrix from "data/raw/allc.fits" format fits axes r22_axes` (`format json|fits|csv|npy`; parsed purely from `&[u8]` inside core).
   - `tier T0 | T1 | T2` clause on observables and `scope`s; `plumb audit --tier T1` enforces that only $\ge$T1 obligations satisfy a T1 scope.
2. **Bridge-scoped `grants` (fixes Live Bug 2):**
   - `bridge lcdm_desi : flat_lcdm -> desi_dr2_bao` accepts `grants regime.template_near_fiducial` so survey-specific template premises only enter obligations that actually use that bridge.
3. **Explicit `fix` / `free` / `pin` / `profile` / `marginalise` (generalising `at`, which stays as sugar):**
   - `fix q0 := -0.55 because regime.r22_kinematic_q0j0` — witness coordinate for `Compared` ($\exists$), **load-bearing premise** for `Conflict` ($\forall$) and `fit` emission.
   - `free H0 in [55 km/s/Mpc, 85 km/s/Mpc]` — domain box; minimized in `fit`, existentially witnessed in `Compared`, universally refuted in `Conflict` (box bounds enter ledger on `Conflict`).
   - `pin M_B from shoes_r22_gls.M_B` — **desugars to adding the emitted inference as a joint likelihood factor via an identity bridge on `M_B`**, retaining its $\Sigma_{\text{stat}}$, shared nuisance/bounded Jacobians ($J_{\text{nuis}}, J_{\text{bound}}$), row-level `DataLeaf`s, `conditioned on` gates, and `AssumptionLedger`.
   - `profile mu_hosts, M_H_W, b_W, Z_W` — projects auxiliary fitted parameters out (Schur complement in `validated_gls`, certified profile envelope in small nonlinear fits) before emitting.
   - **`marginalise` (explicit Gaussian only):** analytic marginalisation ($C \mapsto C + A S A^\top$) applies **only** to declared `nuisance ... ~ gaussian(...)` symbols referenced via `shared` (or retained in $J_{\text{nuis}}$), never to arbitrary `free` theory parameters with unstated flat priors — preventing EDE-style prior-volume projection artifacts.
4. **First-class `fit` & cross-module result stacking:**
   - `fit <name> : obs... ~ theory` with `free`/`fix`/`pin`/`profile`, `emit (M_B, log_H0)` (or vector `mu_hosts`), `accept chi2_red <= 1.2`, `:= by validated_gls [with proposal_art]`.
   - Emits typed `EmittedInference` records into `AuditBody.emitted_artifacts` and exposes them in module scope as `<name>.<param>` (a `Scalar` or `Vector` `inference`). Downstream modules consume `<name>.<param>` via `pin` or re-export `inference shoes_M_B := shoes_r22_gls.M_B` without copying a single number.
   - **Joint vs sequential validity:** Joint (`compare a, b ~ M` or `fit a, b ~ M`) solves one combined likelihood. Sequential (`pin p from upstream.p`) is accepted **iff** (i) row-level `DataLeaf` sets are disjoint (`UnknownDatasetDependence` otherwise), (ii) no shared systematic is anonymously folded into upstream's `cov` (`NuisanceDoubleCounted`), and (iii) downstream grants upstream's `conditioned on` premises and stays inside `valid when`.
   - **Tier promotion ratchet (`T0 -> T1 -> T2`):** A swarm candidate advances from $T_k$ to $T_{k+1}$ **iff** on the frozen calibration scope $S_k^{\text{cal}}$ it has (i) zero `Blocked`, zero `NonIdentifiable`, zero `Conflict`, (ii) one shared global witness (`P0340`), (iii) zero unquarantined ad-hoc assumptions, and (iv) either $\Delta\mathrm{AIC}_{\text{cert}} < -\tau_{\text{promote}}$ (or clears a declared minimal hitting set without tripping counter-constraints). Before reporting any "surviving candidate" to a human, the harness runs the sealed held-out validation scope $S_k^{\text{val}}$ and applies the campaign Bonferroni threshold $+2\ln M$.
5. **`variant` relaxations, symmetric `q_dmap`, & `hitting_sets`:**
   - `variant v_name of base_obligation` supports surgical edits: `relax <assumption_id>`, `swap <bridge_or_theory> := <alt>`, `drop <obs>`, `free <param> in [lo, hi]`.
   - `compare` gains symmetric `q_dmap` (unioning both sides' conditioning into the ledger instead of one-directional gating, reporting $\chi^2_{\text{joint}}$, $Q_{\text{DMAP}}$, dof, and certified $\sigma$-equivalent).
   - `audit_cores <name> : <base_compare> over [v1, v2, ...]` `:= by hitting_sets` enumerates **all** minimal conflict cores and **all** minimal assumption hitting sets over the declared relaxation basis using exact `BTreeSet` MARCO/HS-DAG search.
6. **`interface` / `realizes` (Phase 2 swarm multiplier):**
   - `interface BackgroundExpansion` declares typed `def` signatures (`E(z)`, `D_M(z)`). Standard survey modules (`desi_dr2_bao`, `pantheon_plus`, `cmb_theta_star`) write **one** bridge each from the interface; any swarm candidate `theory cand_ede realizes BackgroundExpansion, SoundHorizon` plugs in automatically with zero boilerplate bridges.

### 3.3 Worked Sketch: The Hubble Ladder End-to-End

Below is how the modules read end to end: shared pooling symbols → factorised local rungs (anchors → Cepheids → SN calibrators → Hubble flow, cross-checked against monolithic R22 FITS) → early Universe (BBN/CMB/BAO → $r_d$) → tension, variants, and minimal hitting sets:

```plumb
-- 1. ladder/shared.plumb (cross-rung pooling symbols & canonical interfaces ONLY)
import std.core

assumption calibration.n4258_maser     : CalibrationAndInstrument "Reid+19 warped Keplerian disk, Eq. 2"
assumption calibration.gaia_edr3_zp    : CalibrationAndInstrument "Lindegren+21 EDR3 zero-point model"
assumption calibration.hst_wfc3_zp     : CalibrationAndInstrument "HST WFC3 NIR Wesenheit zero-point tie"
assumption calibration.bbn_rates       : CalibrationAndInstrument "Cooke+18 / PRyMordial d(p,g)3He rate spread"
assumption regime.leavitt_universal    : RegimeApproximation      "Universal NIR Cepheid PLZ slope & metallicity"
assumption regime.r22_kinematic_q0j0   : RegimeApproximation      "q0 = -0.55, j0 = 1 baked into R22 HF rows"
assumption calibration.sn_xcal_legacy  : CalibrationAndInstrument "Low-z legacy vs DES/Pantheon+ SN zero-point tie"
assumption ontology.lcdm_early         : PhysicalOntology         "Flat LCDM + N_eff=3.044 + standard recombination"

nuisance mu_anchor_n4258   : mag ~ gaussian(sigma := 0.032 mag) assuming calibration.n4258_maser
nuisance hst_zp_f160w      : mag ~ gaussian(sigma := 0.015 mag) assuming calibration.hst_wfc3_zp
bounded  gaia_edr3_zp      : abs(delta) <= 0.015 mas            assuming calibration.gaia_edr3_zp
bounded  ceph_metal_sys    : abs(delta) <= 0.020 mag            assuming regime.leavitt_universal
bounded  bbn_nuclear_rates : abs(delta) <= 0.00035              assuming calibration.bbn_rates

interface BackgroundExpansion
  def E (z : Dimensionless) : Dimensionless
  def D_M (z : Dimensionless) : Mpc
interface SoundHorizon
  def r_d : Mpc
```

```plumb
-- 2. ladder/local_ladder.plumb (anchors -> Cepheids -> SN calibrators -> Hubble flow -> H0; plus monolithic R22 T2)
import ladder.shared
import std.astronomy.parallax (ngc4258_maser, lmc_deb, mw_ceph_gaia)
import std.astronomy.cepheids (wesenheit_plz)

-- Rungs 0->1 (anchors + Cepheids -> host distance moduli mu_hosts with retained anchor/ZP/metallicity Jacobians)
fit cepheid_hosts_fit : ngc4258_maser, lmc_deb, mw_ceph_gaia, anchor_cepheids, sn_host_cepheids ~ cepheid_plz_model
  free    mu_hosts in [27 mag, 34 mag], M_H_W in [-7 mag, -5 mag], b_W in [-4 mag, -2 mag], Z_W in [-0.6 mag, 0.2 mag]
  profile M_H_W, b_W, Z_W
  emit    (mu_hosts)               -- emits 37-host Vector + Sigma_stat + J(mu_anchor_n4258, hst_zp_f160w, ceph_metal_sys)
  accept  chi2 <= 3200
  := by validated_gls with cepheid_prop

-- Rung 2 only (SN calibrators -> calibrator-only M_B, zero HF rows: safe to pin onto external Hubble diagrams!)
fit sn_cal_mb_fit : sn_calibrators_mB ~ sn_cal_model
  pin     mu_hosts from cepheid_hosts_fit.mu_hosts
  free    M_B in [-20 mag, -18 mag]
  emit    (M_B)
  accept  chi2 <= 75
  := by validated_gls with sn_cal_prop

-- Rungs 2->3 (joint SN calibrators + Hubble flow -> H0 so shared cal/HF SN cov is never dropped)
fit sn_ladder_fit : sn_calibrators_mB, sn_hubble_flow_mB ~ sn_cosmography_model
  pin     mu_hosts from cepheid_hosts_fit.mu_hosts
  fix     q0 := -0.55 because regime.r22_kinematic_q0j0
  fix     j0 := 1     because regime.r22_kinematic_q0j0
  free    M_B in [-20 mag, -18 mag], H0 in [55 km/s/Mpc, 85 km/s/Mpc]
  emit    (M_B, H0)
  accept  chi2 <= 380
  := by validated_gls with sn_ladder_prop

-- Monolithic T2 reference (SH0ES R22 3492x47 FITS y=Lq); `includes` prevents P0315 anchor double-counting
artifact r22_axes : Axes     from "data/raw/shoes_r22.axes.json"                rows 3492
artifact r22_y    : Table    from "data/raw/ally_shoes_ceph_topantheonwt6.fits" format fits axes r22_axes rows 3492
artifact r22_L    : Matrix   from "data/raw/alll_shoes_ceph_topantheonwt6.fits" format fits axes r22_axes
artifact r22_C    : Matrix   from "data/raw/allc_shoes_ceph_topantheonwt6.fits" format fits axes r22_axes includes mu_anchor_n4258
artifact r22_prop : Proposal from "proposals/shoes_r22_gls.v1.json"

inference shoes_y : Vector[r22_axes, mag]
  tier           T2
  value          r22_y["y"]
  noise          gaussian(cov := r22_C) assuming stat.r22_sys_folded_in_cov
  conditioned on r22_kinematic requires regime.r22_kinematic_q0j0, regime.leavitt_universal

fit shoes_r22_gls : shoes_y ~ shoes_design
  free    M_B in [-20 mag, -18 mag], five_log_H0 in [8 mag, 10 mag], q_aux in [-50 mag, 50 mag]
  profile q_aux
  emit    (M_B, five_log_H0)       -- pure kernel checks Rump Cholesky, LᵀC⁻¹(y-Lq̂)≈0, Σ̂(LᵀC⁻¹L)≈I
  accept  chi2 <= 3800
  := by validated_gls with r22_prop

claim sn_mb_h0_degeneracy :        -- structural theorem: uncalibrated SNe alone never fix H0
  forall s in (0, inf), invariant sn_hubble_bridge under (H0, M_B) -> (s * H0, M_B + 5 * log10(s) * 1 mag)
  := by exact_scaling
```

```plumb
-- 3. ladder/early_inverse.plumb (Tier T1: BBN + early-LCDM θ* + certified r_d + DESI DR2)
import ladder.shared
import std.cosmology.recombination
import std.cosmology.cmb_bao (desi_dr2_bao)

inference bbn_omega_b : Scalar[cosmo.omega_b, Dimensionless]
  tier    T1
  value   0.02218
  shared  bbn_nuclear_rates along 1
  noise   gaussian(sigma := 0.00019) assuming stat.gaussian_compressed

inference cmb_early_theta : Vector[early_cmb_axes, Dimensionless]   -- Lemos & Lewis (theta*, omega_b, omega_c)
  tier           T1
  value          early_cmb_vals["value"]
  noise          gaussian(cov := early_cmb_cov) assuming stat.gaussian_compressed
  conditioned on early_lcdm requires ontology.lcdm_early

theory flat_lcdm realizes BackgroundExpansion, SoundHorizon
  param H0      : km/s/Mpc
  param omega_b : Dimensionless
  param omega_c : Dimensionless
  grants ontology.lcdm_early, regime.flat_lcdm_background
  def Omega_m := (omega_b + omega_c) / (H0 / H100)^2
  def E (z : Dimensionless) : Dimensionless := E_flat(z, Omega_m)
  def D_M (z : Dimensionless) : Mpc := c * I_flat(z, Omega_m) / H0
  def r_d : Mpc := r_d_comoving(a_d_hyrec(omega_b, omega_c), omega_b, omega_b + omega_c, omega_r_std, omega_gamma_std, H0 / H100)

-- Bridge-scoped grant: BAO template premise never leaks to non-BAO obligations!
bridge bg_to_desi : BackgroundExpansion & SoundHorizon -> desi_dr2_bao
  grants regime.template_near_fiducial
  | DM_over_rd, z => D_M(z) / r_d
  | DH_over_rd, z => c / (H0 * E(z) * r_d)
  | DV_over_rd, z => (z * DM_over_rd(z)^2 * DH_over_rd(z))^(1/3)

claim bao_hrd_degeneracy :
  forall s in (0, inf), invariant bg_to_desi under (H0, r_d) -> (s * H0, r_d / s)
  := by exact_scaling

fit early_lcdm_fit : bbn_omega_b, cmb_early_theta, desi_dr2_bao ~ flat_lcdm
  free    H0 in [55 km/s/Mpc, 85 km/s/Mpc], omega_b in [0.018, 0.026], omega_c in [0.09, 0.15]
  profile omega_b, omega_c
  emit    (r_d, H0)                -- emits r_d_early + H0_early with retained bbn_nuclear_rates Jacobian
  accept  chi2 <= 25
  := by consistency_graph
```

```plumb
-- 4. ladder/tension_audit.plumb (M_B vs r_d joint network, variants, hitting sets, frozen swarm scope)
import ladder.local_ladder (sn_cal_mb_fit, sn_mb_h0_degeneracy)
import ladder.early_inverse (flat_lcdm, early_lcdm_fit, desi_dr2_bao, bao_hrd_degeneracy)
import ladder.sn_pantheon_uncal (pantheon_uncal_hf)

-- M_B and r_d meet at uncalibrated HF SNe + BAO; pinning shoes_r22_gls.M_B here would Block on HF row overlap!
compare mb_vs_rd_baseline : pantheon_uncal_hf, desi_dr2_bao ~ flat_lcdm
  pin    M_B from sn_cal_mb_fit.M_B              -- calibrator-only M_B: row-ID disjoint from pantheon_uncal_hf
  pin    r_d from early_lcdm_fit.r_d             -- carries bbn_nuclear_rates bounded box & ontology.lcdm_early
  free   H0 in [55 km/s/Mpc, 85 km/s/Mpc], Omega_m in [0.20, 0.40]
  accept chi2 <= 45 and q_dmap <= 16             -- 4σ frozen pre-registered tension threshold
  expect conflict certified_enclosure
  := by consistency_graph

-- Declared relaxation basis for minimal hitting-set enumeration
variant relax_ede_rd of mb_vs_rd_baseline
  relax ontology.lcdm_early
  free  r_d in [130 Mpc, 155 Mpc]                -- decouples r_d from standard recombination

variant relax_w0wa_only of mb_vs_rd_baseline
  relax regime.flat_lcdm_background
  swap  flat_lcdm := flat_w0wa_cdm               -- still CONFLICTS: inverse ladder pins H0 unless SN x-cal drops!

variant relax_w0wa_plus_sn_xcal of relax_w0wa_only
  relax calibration.sn_xcal_legacy
  free  delta_M_legacy in [-0.2 mag, 0.2 mag]    -- size-2 hitting set dissolves conflict

audit_cores hubble_hitting_sets : mb_vs_rd_baseline
  over [relax_ede_rd, relax_w0wa_only, relax_w0wa_plus_sn_xcal, relax_leavitt_hosts, relax_n4258_anchor]
  := by hitting_sets

-- Frozen swarm scope (T1 calibration vs sealed validation)
scope hubble_swarm_t1_cal
  tier       T1
  obligation sn_mb_h0_degeneracy
  obligation bao_hrd_degeneracy
  obligation mb_vs_rd_baseline
  open       early_dark_energy_damping_tail "Full Planck+ACT TT/TE/EE damping-tail check requires T2 Boltzmann backend."
```

### 3.4 Essential vs Nice-to-Have Language & System Features

| Feature | Priority | Why |
| --- | --- | --- |
| Binary FITS/CSV readers + per-row step budget + relative quadrature tol | **Essential** | Hard blocker for ingesting SH0ES R22 (3492² FITS), Pantheon+, and SI $r_d$ integrals. |
| `validated_ldlt` (Rump f64 Cholesky) + f64 outward-rounded intervals | **Essential** | Cuts $n=3492$ from years to <1 s and 15-row B&B from >30 s to <1 s. |
| `fit` + external proposer witness/GLS/dual certificate verification | **Essential** | Enables M1 (SH0ES R22) and makes T1/T2 feasible-witness certification O(ms). |
| Emitted `inference` (`emit` + `pin` + retained $J_{\text{nuis}}, J_{\text{bound}}$) + row-ID `DataLeaf` | **Essential** | Stops copy-pasted numbers, enables cross-module pooling/cancellation, and gates invalid sequential stacking. |
| Selective-import closure fix + bridge-scoped `grants` + `fix`/`free` polarity | **Essential** | Fixes the two live bugs we hit today on `f34b552` and enforces honest Conflict premises. |
| Symmetric `q_dmap` + `variant` + all-MUS `hitting_sets` | **Essential** | Core Hubble-tension scientific output (Claim 1–4) and multi-DoF tension honesty. |
| `plumb audit` guardrails (`P0340`, `P0341`, quarantine, cal/val split, attempt chain, CAS cache) | **Essential** | Minimum viable harness before turning an autonomous swarm loose. |
| `interface` / `realizes` | **Nice-to-have (Phase 2)** | Huge ergonomic multiplier for 1,000-candidate swarms, but M1–M3 work fine with explicit bridges. |
| Non-Gaussian `tabulated` 1D/2D likelihood grids | **Nice-to-have (Phase 2)** | Needed for honest TDCOSMO-2026 / GWTC-5 / EDE side probes, not for M1–M2 Gaussian core. |
| Versioned Boltzmann/recombination backend protocol (HyRec-2/CAMB) | **Nice-to-have (Phase 2)** | Required for T2 EDE/damping-tail adjudication; T1 uses locked $z_d$ tables + closed-form $r_d$. |
| Parallel B&B box-cover verification (`rayon` w/ deterministic `BTreeMap` merge) | **Nice-to-have (Phase 2)** | Important for multi-param T1/T2 universal conflict throughput; single-thread f64 suffices at M2. |
| `plumb trace --diff` / `--suspects` interactive UX + extra units (`rad`, `Msun`, `Gyr`) | **Nice-to-have** | Quick ergonomic wins; `rad` can land in a 1-hour PR before M2. |

---

## 4. Roadmap (One-Claim PRs Tied to the Hubble Flagship)

| Milestone | Scientific Result Certified | PRs (pure core + pass/conflict/refusal triad each) |
| --- | --- | --- |
| **M0.5 — Hygiene & f64 foundation** | Clean workspace imports, non-leaking ledgers, fast $r_d$ & DESI checks (<200 ms). | 1. Fix selective-import local closure (`resolve.rs`), bridge-scoped `grants` (`ast/elab/ledger`), `rad` unit, `CheckerRegistry` sync, terminal unit space.<br>2. Per-row eval step budget + relative quadrature tolerance (`num.rs`, `claims.rs`).<br>3. Directed-rounding f64 intervals + transcendentals (`num.rs`) and witness fast-path (`consistency.rs`). |
| **M1 — First real scientific result (SH0ES R22 from raw bytes)** | **Re-derives SH0ES R22** ($3492 \times 47$ FITS $y = Lq$, $H_0 = 73.04 \pm 1.01$, $M_B^0 = -19.253 \pm 0.027$) from byte-pinned FITS with zero copied $H_0$, emitting `shoes_r22_gls.{M_B, five_log_H0}` with full ledger. | 4. Pure FITS/CSV readers + workspace module-pin check in `loader`.<br>5. `validated_ldlt` (Rump f64 Cholesky + a-posteriori SPD/solve enclosure).<br>6. `fit` obligation + `validated_gls` proposer certificate checker (normal eqs + $\Sigma_q$ residual) + `EmittedInference` (`emit` + `pin` with retained $J_{\text{nuis}}, J_{\text{bound}}$).<br>7. Row-ID `DataLeaf` overlap gate + `plumb-hubble` M1 golden receipt (`ladder/shoes_r22.plumb`). |
| **M2 — Early-Universe chain & $M_B$-vs-$r_d$ bridge** | **Re-derives early-Universe $r_d$ & $H_0$** from BBN D/H (with bounded nuclear-rate box) + early-$\Lambda$CDM $\theta_*$ + DESI DR2 13-row BAO; certifies $M_B$-vs-$r_d$ scaling theorems & joint conflict; **M1b** cross-checks factorised per-rung ladder against M1. | 8. `fix`/`free`/`profile` syntax + verdict-polarity ledger rules.<br>9. Symmetric tension + $Q_{\text{DMAP}}$ + multi-DoF $\sigma$-equivalent + `compare_receipts` lockfile & certified $\Delta\mathrm{AIC}$ gate.<br>10. `plumb-hubble` M2 (`ladder/early_inverse.plumb`, `ladder/m1b_factorised.plumb` cross-check). |
| **M3 — Conflict cores, hitting sets & Swarm MVP** | **Certifies Golden Claims 1–4**: all minimal conflict cores and minimal hitting sets over declared relaxations (showing late-time $H(z)$ alone fails without SN x-cal, and conflict survives bounded-box vertices). **★ SWARM BECOMES USEFUL HERE (T0/T1) ★** | 11. `variant` relaxations + `audit_cores ... := by hitting_sets` (exact all-MUS / HS-DAG enumeration).<br>12. `plumb audit` CLI/JSON (frozen scope, `tier`, `P0340` global witness, `P0341` no-shadowing, assumption quarantine, attempt chain, campaign Bonferroni $+2\ln M$, cal/val split).<br>13. Runner CAS cache (`.plumb/cache/` for factors & obligation findings) + `plumb-hubble` M3 (`tension_audit.plumb`, `scopes/hubble_t0_t1.plumb`). |
| **M4 — Full T2 Swarm & Multi-Probe Landscape** | **H0DN multi-indicator cores, Pantheon+ 1701×1701 + Fragilistic, TDCOSMO-2026 / GWTC-5, and T2 EDE/Boltzmann adjudication.** Swarm runs full T0→T1→T2 promotion loop. | 14. `interface` / `realizes` (zero-boilerplate candidate attachment).<br>15. Vector nuisances `along <Matrix>` (Fragilistic 105-band) + non-Gaussian `tabulated` likelihood grids.<br>16. Parallel B&B box-cover verifier + versioned external Boltzmann/recombination backend protocol (HyRec-2/CAMB pinned tables + code-discrepancy bounds).<br>17. `plumb-hubble` M4 (H0DN FITS network, Pantheon+ STAT/SYS split, sealed T2 validation scope). |

**Earliest real scientific result:** **M1 (PRs 4–7)** — re-deriving SH0ES R22 from raw 48.8 MB FITS matrices with a machine-checked GLS certificate and zero copied $H_0$ values.
**Point where the swarm becomes useful:** **End of M3 (PRs 11–13)** — T0 (<50 ms) and T1 (<0.5–5 s) audits with frozen scopes, global witnesses, hitting sets, and anti-gaming guardrails let a swarm rapidly explore and prune hundreds of new-physics and systematic hypotheses per hour before M4 unlocks full T2 Boltzmann/Pantheon+ confirmation.

---

## 5. Risks and open questions

1. **SH0ES R22 `float32` covariance conditioning (`B3`/`M1`):** `allc_shoes_...fits` is stored in big-endian `float32`. Exact dyadic conversion may sit near the SPD boundary; Rump's f64 SPD bound could either fail legitimately (revealing upstream precision loss) or require quad/128-bit residual refinement in the certificate check without ever silently regularizing $C$.
2. **Certificate tolerance calibration (`C1`):** Requiring $\|L^\top C^{-1}(y - L\hat{q})\|_\infty \le \epsilon \sigma_q$ introduces a knob $\epsilon$. Fix $\epsilon$ strictly in the kernel (e.g., $\epsilon = 10^{-6}$ in $\sigma_q$ units, with the residual propagated *conservatively* into the emitted $\hat{q}$ interval enclosure so no tolerance is silently waived!).
3. **B&B curse of dimensionality at $>5$ nonlinear parameters:** Even with f64 intervals and parallel box covers, universal `Conflict` proofs ($\forall \theta$) via naive B&B scale exponentially in nonlinear dimension. For extended models (e.g., 6-param $\Lambda$CDM + 3-param EDE), we need **convex/affine variable splitting** (profile linear params like $M_B$, nuisance offsets, and $A_s$-like amplitudes analytically via Schur complement inside each nonlinear box!) — an open engineering design item for M4.
4. **Proposer-sidecar determinism & trust hygiene:** External proposers (iminuit/Cobaya) are non-deterministic across platforms. Guaranteeing that receipts depend *only* on kernel-verified enclosures (and not floating-point solver drift) requires canonical rational/decimal witness rounding before hashing into `AuditBody`.
5. **Partial-systematics folding in published covariances:** R22 `C` and Pantheon+ `STAT+SYS` fold some model choices into Gaussian covariance while leaving others external. Separating `C_stat` from `C_sys` cleanly (and preventing double-counting when a swarm proposes modifying a folded systematic, like Cepheid $R_V$ or SN dust) needs careful per-dataset decomposition in `plumb-hubble` (M4) — otherwise a candidate testing dust cannot "un-bake" dust from `r22_C`.
6. **Completeness of relaxation bases & `open` phenomena:** Minimal hitting sets are only complete *over the declared relaxation basis*. If the swarm invents a genuinely new mechanism outside the basis (e.g., a novel dark-sector coupling), it enters via `theory ... realizes` (testing directly against data) rather than `variant ... relax`; keeping candidate-invented assumptions quarantined while allowing legitimate new physical theories (`PhysicalOntology` grants checked against all T1/T2 counter-constraints) needs clear policy boundaries in `plumb audit`.
