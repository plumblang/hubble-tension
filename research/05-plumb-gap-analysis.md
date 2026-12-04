> Note: Written against an older Plumb commit (`81150ea`) and superseded by [ROADMAP.md](../ROADMAP.md) for planning.

# 05 — Plumb tool-side gap analysis for the H0 ladder showcase

Audited against Plumb `main` @ `81150ea` ("Load Plumb module graphs and verify exact-byte lockfiles", 2026-11-30),
release build. Also checked: uncommitted worktree `t3/syntax-convention-bounded-imports` (in progress, **not on
main**). All experiments live in the session scratchpad (`.../scratchpad/{ladder,gls,tension,perf,bigls,rd}`); nothing
in either repo was changed except this file.

Status key: **present** = works end-to-end through `plumb check` on main; **partial** = some code exists but isn't
wired in or doesn't cover the ladder case; **in flight** = in an uncommitted worktree; **missing** = no code.

---

## 0. TL;DR

- Plumb today is a **single-file, fixed-parameter checker**. It evaluates exact/enclosed χ² for a model **at
  parameter values you supply** (`at H0 := ...`), with exact-rational LDLᵀ, Gaussian nuisance marginalisation, and
  deterministic bounded-systematic boxes. It never *solves* for parameters and never *emits* a result that another
  module can use.
- The three hard blockers for a real ladder are: (1) no multi-file workspace through the CLI (the loader landed in
  `81150ea` but isn't wired in, and `resolve.rs` still hard-rejects any import not on a 11-name list); (2) no
  fitting or stacking: an H0 can't be produced by one obligation and consumed with its covariance by another; (3)
  scale: exact-rational dense LDLᵀ is ~n^4.3 (n=100 takes 36 s; extrapolating, the 3492-row SH0ES system would take
  years), the per-compare evaluation step budget runs out at SH0ES size, and Matrix artifacts are dense JSON strings
  only (a *diagonal* 3000×3000 is 45 MB).
- The recommended **M1** is to *certify* the public SH0ES R22 GLS solution (y, L, C from the Pantheon+SH0ES
  DataRelease). An external solver proposes q̂ and Σ_q. Plumb checks the normal equations, χ², and
  Σ_q = (LᵀC⁻¹L)⁻¹ inside validated enclosures, then emits `h0_ladder` as a pinned, ledger-carrying inference.
  Rule 8 (reuse external solvers, keep a small auditable kernel) fits this pattern exactly.

---

## 1. Inventory: what Plumb can express and verify today

### 1.1 Pipeline and CLI

| Piece | Where | Status |
| --- | --- | --- |
| `plumb check <file.plumb> [--out dir] [--json]` | `src/bin/plumb.rs:98`, `src/runner/mod.rs:98` | present, **one file only** (`check(std::slice::from_ref(&file), …)`) |
| Artifact discovery | `runner/mod.rs:66-95` `load_nearby_artifacts` | present but ad hoc: hashes *every* file in `<file>/../data`, `<file>/../../data`, and cwd-relative `examples/data`, then serves bytes by SHA-256 |
| Pure core `check()` parse→resolve→elaborate→evaluate | `src/check.rs:61` | present |
| `plumb validate [root]` | `runner/mod.rs:156` | present; per-file check plus strict JSON on every `*.json`; defaults to `std/` else `examples/` |
| `plumb trace receipt [obligation]` | `bin/plumb.rs` → `report::render_trace` | present, prints transitive ledger |
| `plumb compare left right` (receipt comparability gate) | `evaluate/mod.rs:117` | present (axis digest / conditioning / metric) |
| `plumb export-lean` | `bin/plumb.rs` | present (goal digests only) |
| Module graph loader + `plumb.lock/v1` verifier | `src/loader/mod.rs:130` `load_and_verify_lockfile`, `:262` `load_program`, `:201` `generate_lockfile` | **partial**: landed in `81150ea`, unit-tested, **not called by runner/CLI** |

### 1.2 Language surface (main)

Items (`src/syntax/ast.rs:52`): `import`, `assumption <id> : <Kind> "stmt"`, `artifact <n> : Axes|Table|Matrix|LeanCertificate`
with `sha256/axes/rows/includes` pins, inline `table`, `nuisance n : T ~ gaussian(sigma := …) assuming …`,
`measurement|inference|prediction n : Scalar[role, unit] | Vector[axes, unit]`, `theory` (`param`, `grants`, `def`),
top-level `def`, `bridge b : theory -> observable | arm, binder => expr`, `condition`, `claim … := by m`,
`compare obs, … ~ model [at …] [accept …] [assuming …] [expect …] := by m`, and `scope` (`obligation x after y`, `open`).

Observable stages, in forward-model order (`ast.rs:146`): `value`, `transform x => …`, `shared nuisance along w`,
`bounded name : abs(delta) <= B along w`, `noise gaussian(sigma|cov) | published_null | published_limit`,
`select mask covariate|censor|truncate observed|truncate latent`, `conditioned on X requires … [valid when …]`,
`derived from …`, `assuming …`.

Prelude (`resolve.rs:29-52`): `abs sqrt exp ln log10 min max mod sum prod integral range gaussian published_null
published_limit joint coincidence E_flat I_flat` and constants `inf ones c m_e h hbar G k_B pi`. **`E_flat`/`I_flat`
are hard-coded Rust builtins** (`num.rs:878`), for flat ΛCDM without radiation.

Units (`domain/units.rs`, `num.rs:131`): `1 m km um AU pc kpc Mpc l_Pl s Hz MHz GHz kg eV MeV GeV TeV mag k_B`. There
are **no angle units** (`mas`, `arcsec`, `rad`), no `K`, `yr`, `Gyr`, or `Msun`. `pc` is the hard-coded integer
30 856 775 814 913 673 m, a Rust constant rather than a `.plumb` convention.

In flight (worktree, uncommitted): selective/aliased imports `import std.astronomy.photometry (M_H_W, zp as ceph_zp)`, a
`convention c_si : m/s := … "authority"` item, module-level `bounded gaia_zp : abs(delta) <= … assuming …` systematics
that pool across observables by symbol, and interval bindings `at H0 in [60 km/s/Mpc, 80 km/s/Mpc]`. The import gate
is still `STANDARD_MODULES` there too.

### 1.3 Verification methods

`plumb list checkers` prints 13 ids (`evaluate/mod.rs:27`). The elaborator accepts a **different** set
(`elab.rs:1693` `CLAIM_METHODS`, `:1721` `COMPARE_METHODS`):

| Method | Kind | In `plumb list`? | What it decides |
| --- | --- | --- | --- |
| `gaussian_ldlt` | compare | yes | exact χ² = rᵀC⁻¹r by exact-rational LDLᵀ (`num.rs:897`); shared nuisances folded into C; bounded boxes if present |
| `bounded_gaussian` | compare | yes | same code path (`compare.rs:1719`); χ² enclosure [lo, hi] over the box of bounded systematics, max 10 (`MAX_BOX_DIMENSIONS`, `compare.rs:25`) |
| `gaussian_bound`, `postselected_bound`, `published_null_test` | compare | **no** | observation vs a `condition` bound |
| `exclusion_contour` | compare | yes | published limit vs model |
| `exact_rational`, `exact_enumeration` | claim | first only | exact ℚ evaluation, table folds |
| `exact_symbolic` | claim | yes | polynomial / radical-field identity |
| `exact_scaling` | claim | yes | multiplicative invariance ⇒ structural non-identifiability (e.g. BAO's H0·r_d) |
| `exact_witness` | claim | yes | counterexample witness |
| `sos_certificate`, `finite_monotone_bound`, `asymptotic_ratio` | claim | yes | positivity, finite enclosure, limit ratio |
| `interval_enclosure`, `certified_quadrature` | claim | **no** | validated interval / Gauss–Legendre-3 with a Jet6 Peano remainder (`num.rs:811`) |
| `exact_quadrature` | claim | yes | polynomial integrate-or-quadrature |
| `lean` | claim | yes | Lean 4 cert bound to goal SHA-256 |
| `bell_local_bound` | — | yes | **listed but not an accepted method name** |

### 1.4 Compare kernel semantics (`compare.rs:1696` `Kernel::run`)

Gates run in order: assets → `joint(...)` refusal (`:1913`, `UnknownDatasetDependence`) → conditioning (`:1959`) →
model resolution (`:1988`; a bridge, a theory with exactly one bridge per observed observable, an observable, or a
condition) → axes → forward model per observable (`:2244`) → selection ignorability → kernel. Each Vector row picks a
bridge arm by the last segment of its axis-item `role` (`pick_arm`, `:1414`). The arm binder takes the row
`coordinate` (`"z=0.03"`), and arms may read same-row table cells (`tb["L7"]`). Arithmetic is exact ℚ where possible
and 128-bit outward-rounded intervals otherwise (log10, sqrt, quadrature). A χ² enclosure that straddles `accept`
gives `Unresolved`. Outcomes (`domain/verdict.rs:95`): `Compared`, `Conflict{DeclaredBudgetExceeded}`,
`NonIdentifiable` (an unbounded `bounded` term along a non-zero response), `SystematicsLimited`, `Unresolved`, or
`Blocked{RefusalReason}`.

Every compare is a fixed-point evaluation. The `joint_mean.plumb` comment says so explicitly ("evaluates chi2 at the
declared theta := 1 only").

### 1.5 Nuisances and bounded systematics

- `shared n along w`: σ_n·w columns pool by nuisance name across all observables **inside one compare**
  (`compare.rs:2623-2652`). The rank-1 terms are added to C, which is exact Gaussian marginalisation. Static checks:
  P0315 `NuisanceDoubleCounted` (the nuisance is also inside the cov) and P0312 `BoundedInCovariance`
  (`syntax/diag.rs:30`).
- `bounded b : abs(delta) <= B along w`: never enters C. The kernel encloses χ² over the vertex box (`box_chi2`,
  `compare.rs:3255`). `<= inf` gives `NonIdentifiable`. On main a bounded term is per observable; pooling by symbol
  is in flight.
- Nothing pools across *different* compares, and nothing pools across modules (there are no modules).

### 1.6 Assumption propagation and conditioning

- The ledger (`evaluate/ledger.rs:173`) is the union of the observable's `assuming`, noise `assuming`,
  `conditioned … requires`, the shared nuisance's `assuming`, the theory `grants` reached through the bridge/theory,
  and defs reached by name. Each entry records `introduced_by`.
- The conditioning gate is **one-directional**: only the *observed* side's `conditioned on … requires X` must be
  granted by the *model* side or an `assuming` judge.
- `scope … obligation B after A` orders evaluation topologically, unions A's ledger into B, and propagates `Blocked`
  as `BlockedByUpstream` (`check.rs:120-200`). It carries no values.
- `derived from` paths are **free tags**: never resolved (`resolve.rs:761`, `Stage::DerivedFrom(_) => {}`), so no
  lineage graph exists. There's no cycle diagnostic either; `check.rs:266` notes "before M3 P0330 rejects cycles".
  P0322 `OntologyInMeasurement` enforces rule 5.

### 1.7 Artifacts and receipts

- Artifacts are JSON only, with strict schemas: `plumb.axis_manifest/v0`, `plumb.table/v0` (string-decimal cells),
  `plumb.matrix/v0` (dense `entries: [[string]]`), and `plumb.lean_certificate/v0` (`elab.rs:20-23`, `ir.rs:452-512`).
  There is no CSV, FITS, npy, or sparse/block reader.
- The receipt `plumb.receipt/v1` (`verdict.rs:239`) is an `AttemptEnvelope` (attempt id = `attempt-<ir12>`,
  `timestamp_utc`, `std_lock_sha256`, `inputs_sha256`, `ir_sha256`, `body_sha256`) plus an `AuditBody` (coverage,
  per-obligation `Finding` with disposition, ledger, `active_biases`, `checker_id`, `bridge_id`, and `measures` as
  exact-rational strings). It is written atomically (`evidence/mod.rs:76`). `std_lock_sha256` is a placeholder,
  `sha256("builtin-std-v0")` (`runner/mod.rs:141`). `AuditBody.emitted_artifacts` exists but is **always empty**.

### 1.8 What the docs claim vs what the code does

| docs/architecture.md claim | Reality on main |
| --- | --- |
| `std/` written in `.plumb` | no `std/` directory. `import std.X` is a name tag checked against `STANDARD_MODULES` (`resolve.rs:15`); nothing is loaded |
| Module loader and lockfile | `src/loader` exists and is tested, but isn't wired in. It loads artifacts from the **std** lock only; workspace modules get an empty store (`loader/mod.rs:342-354`) |
| Result stacking | **missing**: no syntax or IR for consuming a compare/claim output |
| Bias pooling "across imported measurements" | within one compare only |
| Cycle detection (imports/defs/derived-from/after) | **missing**: `derived from` is unresolved, and an `after` cycle falls back to lexicographic order |
| Indirect contradictions / minimal conflict cores | **missing** |

### 1.9 Experiments (scratchpad, `plumb` release build)

**A. Toy 2-rung ladder (parallax → Cepheid PL zero point → SN M_B), as separate scalar observables:**
`compare ladder_joint : mW_mw, mW_host, mB_host ~ ladder` fails with
`P0302 the model is a scalar 'cepheid.mag_w_host' but the observation is a scalar 'cepheid.mag_w_mw'`.
`check_roles` (`elab.rs:1619-1654`) requires **all** observables in a joint compare to have the same role or
identical axis-role sequences. A parallax (a dimensionless stand-in, since there's no angle unit) can't join a
magnitude compare at all.

**B. The same ladder as one stacked `Vector[ladder_axes, mag]`, with mixed per-row roles** `mu_anchor, anchor_ceph,
host_ceph, host_sn, flow_sn`, one bridge with 5 arms (the last is `M_B + 5*log10(c*z/(H0*10 pc))`), a shared Cepheid
zero-point nuisance, a bounded metallicity term, and a JSON cov. **Works.** At the exact solution χ² ∈ [1.6e-6,
0.899] (box over metallicity), and at H0 = 73 χ² ∈ [2.39, 3.29]. The receipt and trace show a 6-assumption ledger.
This is how Plumb can represent the SH0ES y = Lq system: as **one vector, not composed rungs**.

**C. Linear design matrix `| y => tb["L0"]*q0 + … + tb["L4"]*q4`** at a hand-computed q̂ gives exact χ² = 0, so
y = Lq *evaluation* is expressible.

**D. Failing probes:**
- `import rungs.anchors` gives `P0122 unknown import`.
- `value c.mu` (consuming a compare's parameter) gives `P0120 could not resolve 'c.mu'`.
- `at mu in [18 mag, 19 mag]` gives `P0102 expected ':=', found 'in'` (in flight).

**E. Tension:** `compare hubble_tension : h0_ladder ~ h0_cmb` (73.04±1.04 vs 67.36±0.54, with CMB `conditioned on
lcdm_fit requires ontology.lcdm_early`) gives `CONFLICT chi2 = 80656/3433` (= 23.49, pull 4.85). The ledger
correctly includes `ontology.lcdm_early`. **Swapping the sides gives `BLOCKED(IncompatibleConditioning)`** unless
you add `assuming ontology.lcdm_early`. Tension is therefore directional. The witness text quotes χ² even when
`accept` is on `pull`, and `pull` isn't stored in `measures`.

**F. Scope ledger stacking:** `scope … obligation tension after ladder_fixed_point` merges the ladder's 6
assumptions into the tension finding. The H0 *value* still has to be hand-copied into `inference h0_ladder` (an
untracked copy, which is exactly what the vocabulary forbids).

**G. Performance (release build, synthetic SN Hubble diagram):**

| Case | n | Wall time |
| --- | --- | --- |
| diag C, bridge with `log10` (kinematic q0) | 25 / 50 / 100 / 200 | 3.0 / 6.0 / 12.0 / 24.3 s (≈0.12 s per row, dominated by validated log10) |
| diag C, linear bridge | 25 / 200 | 0.004 / 0.65 s |
| dense C (diag + rank-3, 6-sig-fig decimals), linear bridge | 50 / 100 | 1.9 / 36 s (≈n^4.3, exact-ℚ coefficient growth) |
| dense C, log10 bridge | 100 / 200 | 48.7 s / >10 min (killed) |
| design matrix 47 cols, diag C | 1000 | 42 s (cov JSON 5 MB) |
| design matrix 47 cols, diag C | 3000 | **Failed: "bridge `design`: evaluation step budget exhausted"** (`MAX_EVAL_STEPS = 200_000` per compare, `compare.rs:28`); the diagonal cov JSON is 45 MB |

**H. Certified quadrature for r_s:**
`claim abs(r_s - 147 Mpc) <= 3 Mpc := by certified_quadrature`, with the integrand c/(H0·√(3(1+Ra))·√(Ω_r+Ω_m a+Ω_Λ a⁴))
over a ∈ [0, 1/1060], passes but takes **305 s**. The same integral in dimensionless form takes **0.15 s**. The
reason: quadrature stops on an *absolute* width in SI units (`num.rs:808` 1e-12, `claims.rs:744` 1e-11). For a
result of ~4.5e24 m that means relative 1e-36, so every panel bisects to `depth 12`.

**UX nit:** the terminal prints the value and unit with nothing between them, so `chi2=25/41` means "25/4" in
unit "1". The receipt keeps them separate.

---

## 2. What the ladder needs, mapped to present / partial / missing

| # | Requirement | Status | Evidence and the gap |
| --- | --- | --- | --- |
| R1 | Multi-file workspace (hubble-tension imports std plus local `ladder.*` modules) | **partial** | `loader::load_program(entry, workspace_root, std_root)` resolves `import a.b` → `<ws>/a/b.plumb` and `std.x` → `<std>/x.plumb`, verified by `<std>/lock.json`. But the runner doesn't call it, `resolve.rs:56-70` still rejects non-listed imports, and all modules merge into **one flat namespace** (a duplicate `M_B` in two modules gives P0121). Selective/aliased imports are in flight |
| R2 | Lockfile pinning across repos | **partial** | `plumb.lock/v1` with per-module `revision/supersedes` and artifact `path/sha256/byte_length` exists, and it refuses duplicate/unknown keys, traversal, and symlink escape. Only the std lock feeds the artifact store, and there's no workspace lock or `plumb lock` CLI. The receipt `std_lock_sha256` is a placeholder |
| R3 | Data artifacts referenced from another repo | **partial** | Today any file in the nearby `data/` dirs is hashed and served by sha. That works for hubble-tension's `data/` if the module sits one or two levels below it, but it's implicit: there's no declared path, cwd `examples/data` leaks in, and only JSON schemas parse |
| R4 | Stacked results (an M_B or H0 posterior with covariance and ledger consumed downstream) | **missing** | There's no "output" of a compare (`measures` are strings). `emitted_artifacts` is unused, and `derived from` is unchecked. Only the ledger propagates, via `scope … after` |
| R5 | SH0ES GLS y = Lq, 3492×47, C 3492² (solve for q, not just evaluate χ²) | **missing (solve)** / **partial (evaluate, small n)** | You can evaluate χ² at a supplied q̂ (expt C). There's no solver, no optimality certificate, no Σ_q. Scale fails three ways: exact LDLᵀ cost, the step budget, and dense-JSON matrix size |
| R6 | Fitting/profiling vs fixed-point compare | **missing** (interval boxes in flight) | Every compare takes a point. In-flight `at H0 in [a, b]` gives a box *input*, but nothing yet minimises over it |
| R7 | Shared nuisances across rungs (zero points, metallicity γ, R_V) pooling by symbol; marginalisation | **partial** | Gaussian pooling and analytic marginalisation work across observables *within one compare*. Bounded pooling is in flight. There's no pooling across compares or modules, and no *free* (flat-prior, profiled) parameter except as a theory param fixed by `at` |
| R8 | Bounded systematics | **present** (≤10 per compare) | The vertex-box χ² enclosure works. The 2¹⁰ cap is fine for the ladder's ~5–8 bounded terms |
| R9 | log/magnitude transforms, distance modulus | **present but slow** | `log10`, `5*log10(D/10 pc)` validated. Costs ≈0.12 s per row; Pantheon+ (1701 rows) would take about 3.5 min per compare |
| R10 | Kinematic q0/j0 expansion | **present** | A polynomial in z inside an arm (tested with q0) |
| R11 | Certified quadrature for r_d, D_M | **partial** | `certified_quadrature` and `integral(x in range(a,b), …)` are sound, but the absolute-in-SI tolerance makes them about 2000× slow. Limits must be exact and finite (use a = 1/(1+z)). `I_flat` is a Rust builtin with no radiation |
| R12 | Large artifacts (CSV/FITS 10³–10⁴ rows, dense cov) | **missing** | JSON string matrices only. There's no FITS (SH0ES y/L/C are FITS float32), no CSV (Pantheon+ `.dat`, and `.cov` as text N²), and no sparse or blocked matrices. `Matrix.includes` exists but isn't used for composition |
| R13 | Performance of exact kernels | **blocker at n ≳ 200 dense** | See §1.9 G. A validated floating LDLᵀ with a rigorous error bound is needed; keep exact-ℚ for small n |
| R14 | Circularity detection (an SN-calibrated M_B feeding back; the same SNe in calibrator and HF) | **missing** | No lineage graph; `derived from` isn't resolved; no dataset-overlap (row identity) tracking across observables |
| R15 | Conditioning on ΛCDM for CMB/BAO | **present** (one-directional) | `conditioned on … requires ontology.cold_dark_matter` plus the theory `grants` gate works (DESI example). P0322 keeps ontology out of measurements |
| R16 | Two-sided tension "A and B conflict at ≥ kσ under ledger L" | **partial** | A ~ B Gaussian compare plus `accept abs(pull) <= k` works for scalars. It's direction-dependent (expt E), there's no σ-equivalent for multi-dof χ², and you have to type the inputs in by hand |
| R17 | Minimal conflict cores / assumption hitting sets | **missing** | No obligation relates sets of compares, and no scenario/relaxation construct (e.g. "same ladder without `regime.leavitt_law_universal`") |

---

## 3. Roadmap (each item is one PR, pure core, with pass/conflict/refusal fixtures)

Ordered so the shortest path reaches a real result (M1). Every PR ships a spec in `tests/spec/` with intended pass,
conflict (where applicable), and refusal fixtures, per AGENTS.md rule 4. None adds a semantic JSON schema. The
binary readers are data-only parsers for numeric artifacts.

### Track A: workspace and provenance (unblocks everything)

- **A1. Wire `loader::load_program` into `plumb check`/`validate`** (`--workspace <dir>`, `--std <dir>`), and
  replace the `STANDARD_MODULES` gate with "the import was loaded".
  - Pass: two-file workspace. Refusal: missing module, unpinned std module.
  - The flat namespace stays for now; the in-flight selective imports cover aliasing.
- **A2. Workspace lockfile artifacts into the store** (`loader/mod.rs:342-354`). A workspace `plumb.lock` lists data
  artifacts by path, sha256, and byte_length. Drop the cwd `examples/data` fallback for non-example targets.
  - Refusal fixtures: byte-length mismatch, unlisted artifact.
- **A3. Receipt provenance.** Record the real `std_lock_sha256` and the workspace lock sha in the envelope instead of
  `sha256("builtin-std-v0")`.
  - Conflict fixture: `plumb compare` refuses receipts with differing locks.
- **A4. Angle and time units as std conventions** (`mas`, `uas`, `rad`, `yr`). Needs the in-flight `convention` item.
  This lets parallaxes be typed honestly.

### Track B: data scale

- **B1. Binary numeric artifact readers.**
  - FITS image HDU (BITPIX −32/−64, big-endian) → `Vector`/`Matrix`, converted exactly to dyadic ℚ. CSV/whitespace
    tables with declared columns.
  - Parsing stays pure (`&[u8]` → typed); I/O stays in the loader.
  - Refusals: NaN/Inf, a wrong NAXIS or shape, a non-symmetric "covariance".
- **B2. Per-row eval budget and a shared log10/sqrt cache.** Make `MAX_EVAL_STEPS` per row or per arm instead of per
  compare (`compare.rs:28`), and memoise the transcendental enclosures.
  - Refusal fixture: a pathological arm still halts.
- **B3. `validated_ldlt` compare kernel.**
  - An f64 Cholesky proposal, then a rigorous a-posteriori enclosure: an exact/interval residual check on the solve
    gives a certified χ² interval. If the enclosure is too wide, the result is `Unresolved{BoundTooLoose}`, never a
    pass.
  - Exact `gaussian_ldlt` remains the reference for n ≲ 100.
  - Triad: pass on the Pantheon+-sized fixture, `NonPositiveDefinite` refusal, and an ill-conditioned case that comes
    out `Unresolved`.
- **B4. Relative quadrature tolerance** (`num.rs:808`, `claims.rs:744`): target width relative to |enclosure|, or
  computed in declared units. Fixture: the r_s integral in SI finishes under 1 s.

### Track C: solve and stack (the M1 core)

- **C0. Heterogeneous joint compares.** When the model is a theory with one bridge per observable, allow different
  roles and units per observable (relax `check_roles`, `elab.rs:1619`). This is needed for the *factorised* ladder
  (anchors, Cepheids, SNe as separate observables sharing params). Refusal: a mismatched role with a single bridge.
- **C1. `fit` obligation for linear-Gaussian models, using a certificate.**
  - The user (or an external, versioned backend) supplies q̂ and Σ_q as a pinned artifact.
  - Plumb checks two things inside validated enclosures: the normal equations Lᵀ C⁻¹ (y − L q̂) ≈ 0, with the
    tolerance stated as a fraction of σ_q, and Σ_q · (Lᵀ C⁻¹ L) ≈ I. It also checks that every bridge arm is affine
    in the fitted params, via the existing MPoly lowering.
  - Outcome: `Compared` with χ²_min and the fitted block. A wrong q̂ gives `Conflict`. A non-affine arm, or
    non-identifiability (singular LᵀC⁻¹L, cf. `exact_scaling`), gives a refusal.
  - Plumb keeps only the checking kernel; it doesn't grow into a general optimiser.
- **C2. Emitted inferences (stacked results).**
  - `inference h0_ladder := fit shoes_gls select H0` (or the equivalent `from` clause) produces a new
    `Scalar`/`Vector` observable whose value and covariance come from the verified fit.
  - Its ledger is the fit's ledger, and its `derived from` is the fit obligation, resolved.
  - Persist it in `AuditBody.emitted_artifacts` (sha → path) so a downstream module can pin the emitted artifact
    like any other data and cross-check the receipt.
  - Refusal: consuming an emitted inference whose producing obligation is `Blocked` or `Conflict`.
- **C3. Box profiling for small nonlinear fits (M2).** Building on the in-flight `at p in [a, b]`, certify
  min χ² over a box by branch-and-bound on interval enclosures (≤4 params). The output is a χ²_min enclosure and a
  Δχ² ≤ k confidence box.

### Track D: graph and tension (M3)

- **D1. Lineage graph and P0330 cycles.**
  - Resolve `derived from` to obligations and observables, and build a pure DAG over imports, defs, derived-from,
    after, and emitted inferences.
  - Reject structural cycles. Add an epistemic check: an observable conditioned on, or derived from, a node that
    (transitively) consumed that observable.
  - Add per-row dataset identity (axis item ids) so the same SN can't silently appear in both the calibrator and the
    Hubble-flow vectors.
- **D2. Symmetric tension obligation.** `tension a, b := by gaussian_ldlt` (or a symmetric mode of `compare`): union
  both sides' conditioning into the ledger instead of gating one side, and report χ², dof, and a certified
  σ-equivalent (a 1-dof pull is exact; for k dof, a validated χ² survival-function enclosure).
- **D3. Conflict cores and assumption hitting sets.**
  - A `scenario`-style relaxation declared in `.plumb`: the same obligation with a theory or measurement swap that
    grants or drops named assumptions. Evaluate every declared variant.
  - Then compute, in pure set code over `BTreeSet`s, the minimal subsets of assumptions whose removal turns
    `Conflict` into `Compared` (MCS/MUS enumeration over a small, declared universe).
  - Report them as findings with exact ledgers.
  - Triad: a core found, no core (robust conflict), and a refusal when variants don't share the obligation's
    observables.

### Milestones for the showcase

| Milestone | Statement Plumb certifies | Needs |
| --- | --- | --- |
| **M0** (today, no Plumb changes) | Toy stacked-vector ladder at fixed points; a scalar `h0_ladder ~ h0_cmb` tension with hand-copied published numbers; scope/after ledger; golden receipts. It's a smoke test and ledger demo only. Its weakness: the H0 values are copies | nothing |
| **M1** (first real result) | "From the pinned R22 y (3492), L (47×3492), C (3492²) [Pantheon+SH0ES DataRelease, `SH0ES_Data/`], the GLS solution q̂ satisfies the normal equations within enclosure; χ²_min = …; H0 = 73.0x ± 1.0x km/s/Mpc." The result is emitted as `inference h0_ladder` with a ledger naming the anchors (N4258 maser, LMC DEB, MW parallaxes), the Leavitt-law universality, SN standardisability, and the stat model | A1, A2, A3, B1, B2, B3, C1, C2 |
| **M2** | "Under flat ΛCDM (`ontology.lcdm_early`): BBN ω_b (D/H) + a CMB θ* or r_d prior + DESI DR2 BAO (the 13-row example already in plumb/examples) gives H0_early = 67.x ± 0.x." r_d is computed by certified quadrature, not imported, and the H0·r_d degeneracy is shown with `exact_scaling`. Emitted as `inference h0_early` | M1 infra + B4, C3, A4 |
| **M3** | "`h0_ladder` and `h0_early` conflict at ≥ 4σ under the union ledger L. The minimal assumption hitting sets that dissolve it are {…}" (e.g. {regime.leavitt_law_universal + N4258 anchor}, {ontology.lcdm_early via an EDE variant changing r_d}, {SN calibrator/HF survey tie}) | D1, D2, D3 |

Why M1 first: it's the canonical public end-to-end system, a single linear GLS with a single published answer to
reproduce (rule 3: one pinned claim). And the work it forces (workspace, binary artifacts, scalable validated LDLᵀ,
certificate fitting, emitted inferences) is exactly the infrastructure M2 and M3 reuse. A factorised per-rung
version (needs C0 and C2) can follow as M1b, cross-checking the monolithic fit; agreement between the two is itself
a strong golden claim.

---

## 4. Recommended layout for `hubble-tension`

```text
hubble-tension/
  plumb.lock                    # plumb.lock/v1: workspace modules + every data artifact (path, sha256, byte_length)
  vendor/plumb/                 # git submodule pinned to a Plumb commit; provides std/ and std/lock.json
  ladder/                       # workspace modules -> `import ladder.<...>`
    units.plumb                 # conventions not yet in std (mas, uas, yr); promoted to std.core later
    assumptions.plumb           # shared assumption ids (regime.*, calibration.*, ontology.*)
    nuisances.plumb             # shared zero points, metallicity gamma, R_V, as nuisance/bounded symbols
    anchors/{n4258_maser,lmc_deb,mw_parallax}.plumb
    cepheids/{pl_relation,hosts}.plumb
    trgb/*.plumb  jagb/*.plumb
    sn/{calibrators,hubble_flow,pantheon_plus}.plumb
    shoes_r22.plumb             # M1: monolithic y = Lq fit -> inference h0_ladder
    early/{bbn,cmb_compressed,desi_bao,sound_horizon}.plumb   # M2 -> inference h0_early
    tension.plumb               # M3: tension + relaxation scenarios
    scopes/hubble_audit.plumb   # frozen obligation list with `after` edges
  data/
    raw/<source>/<exact upstream filename>   # byte-identical downloads, never edited
    converted/<name>.<ext>      # only until B1 lands: deterministic conversions, also pinned
  scripts/
    fetch.py                    # URL -> data/raw, verifies sha256 from plumb.lock, refuses mismatch
    convert_*.py                # pure, deterministic, input/output digests checked; deleted once B1 lands
    solve_r22.py                # external GLS proposer -> q_hat / Sigma_q certificate artifact (M1)
  receipts/<milestone>/<attempt-id>/{receipt.json,report.md}   # committed golden receipts, never overwritten
  research/
```

Conventions:
- Run it as `plumb check ladder/shoes_r22.plumb --workspace . --std vendor/plumb/std --out receipts/m1/...`. A1 adds
  those flags; `load_program` already takes these three roots.
- Module paths map 1:1 to files (`loader::module_path_to_rel_file`). Segments must be identifiers and **not
  keywords**, so no directory may be named `measurement`, `theory`, `scope`, and so on. The `std.` prefix is
  reserved.
- Until namespaced or selective imports land, prefix item names per rung (`r22_q`, `n4258_mu`) to avoid flat-merge
  collisions (P0121).
- Large upstream files (the 48.8 MB SH0ES C, the ~33 MB Pantheon+ covs) shouldn't be committed. Pin them in
  `plumb.lock` and fetch them with `scripts/fetch.py`. The fetch URLs belong in the script, not in semantic JSON.
- Until A2/B1 land, M0 can rely on today's implicit discovery: JSON artifacts in `ladder/../data/` (the module's
  parent or grandparent `data/` dir) are found by sha256 automatically.
- Promotion: once a module's receipt is golden and reviewed, copy it into `plumb/std/cosmology/ladder/...` as a new
  locked revision (`revision`, `supersedes`). Never edit a pinned revision in place (rule 7). hubble-tension then
  switches its import to the `std.` path and keeps the receipt diff as evidence.

---

## 5. Risks and open questions

- **Certificate tolerance semantics (C1):** "normal equations ≈ 0 within ε" needs ε stated in σ_q units and
  recorded in the receipt. Otherwise it's a hidden tolerance knob (rule 4: never weaken a tolerance to pass).
- **float32 inputs:** SH0ES y, L, and C are float32. Converting them to exact dyadic ℚ is faithful to the bytes, but
  C may be only marginally SPD after rounding. B3 must refuse (`NonPositiveDefiniteCovariance`) rather than
  regularise.
- **Directional conditioning gate** (expt E): fix it in D2. Don't paper over it with `assuming` clauses on tension
  compares, which inject ontology from the wrong side.
- **`plumb list` vs accepted methods drift** (`bell_local_bound` is listed but not accepted; `certified_quadrature`,
  `interval_enclosure`, `exact_enumeration`, and the three bound methods are accepted but not listed). This is
  cosmetic, but the showcase will cite method ids, so the two lists should be reconciled first.
- **Concurrency with in-flight work:** C3 builds on interval bindings, and R7 bounded pooling builds on module-level
  `bounded` (worktree `t3/syntax-convention-bounded-imports`). Sequence Track C after that lands.
