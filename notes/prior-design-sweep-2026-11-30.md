# Prior design sweep (Conditional Physics Verification Graph thread, 2026-11-30, early morning)

Condensed from a Neon-orchestrated sweep (2 Astra, 2 Opus, 2 Neon). It was written **before** Plumb commits
45d6b20 (Milestone 2: lockfile-pinned artifacts, real std/), e4b6d00, cc59863 (consistency graph + minimal conflict
cores), 23f3ec7 (unified dependency graph, lineage gates, affine observable stacking) and f34b552 (Milestone 3:
data-leaf circularity/aliasing gates, canonical nuisance keys). Some "unbuilt" items below may now exist: verify
against `main`.

## Bugs/gaps it found (verify which are still open)
1. Shared `bounded` systematics were not pooled across observables (compare.rs labelled them `{obs}.{name}`).
2. Heterogeneous multi-probe `compare a, b ~ theory` was rejected (elab.rs same-shape/role check).
3. Multi-observable compare silently assumed dataset independence (no object-overlap / shared-baked-systematic gate).
4. The assumption ledger was flat: ledger.rs and compare.rs traversals disagreed, `at` bindings never entered the
   ledger, and `conditioned on` was matched by string name.
5. Exact-rational LDLᵀ doesn't scale (n ≈ 1700–3500 needed). It needs validated floating-point Cholesky
   (Rump-style SPD check + residual enclosures).

## Five pillars it proposed
1. **Interfaces and reductions.** `interface` (canonical typed roles in std, e.g. BackgroundExpansion,
   SoundHorizon, StandardCandle). Theories say `realizes` an interface instead of naming surveys. `reduction` is a
   multi-input *relation* across scales, which allows forward prediction and backward restriction. Hypergraph
   meet-in-the-middle discovery runs against a frozen scope, and the missing links are reported as outputs. A
   4-tier cost pipeline: static pruning → exact rewrites/interval contraction → kernel checks → external backends
   + conflict-core isolation.
2. **PremiseGraph / Footprint** (a Lean `#print axioms` analogue).
   - Premises live inside data products too (BAO templates, BBC sims).
   - Three edge semantics: assumptions are idempotent; data likelihood factors are *linear* (reuse is
     DataReuse/DatasetDoubleCounted); shared nuisances pool by canonical identity.
   - **Verdict polarity:** for Compared (∃θ) a fixed parameter is a witness, not an assumption. For Conflict (∀θ)
     or estimation, every `fix` and every finite `free` box is a load-bearing premise.
   - Approximation validity domains intersect, and truncation bounds add linearly.
   - Freeze/unfreeze/swap syntax:
     - `fix Omega_m := 0.3 because "..."`
     - `pin M_B from shoes.m_b_cal`: desugars to adding that inference as a joint likelihood factor via an identity
       bridge, keeping covariance, bounded terms, data-reuse checks and footprint.
     - `free H0 in [50, 90]`
     - `variant X of Y (swap B := w0wa_cdm, free ...)`
     - `freeze <std sector> for <interface>`
     - `plumb trace --diff` and `plumb trace --suspects` (which declared relaxation clears a conflict).
   - Cycle rules: CircularConditioning, CircularCalibration, DataReuse.
   - Kernel-witnessed `valid when` against a resolved fiducial.
3. **Untrusted fitters, trusted kernel** (Lean tactics vs kernel). External optimisers (SciPy, iminuit, Cobaya,
   JAX) propose; the pure Rust kernel decides; a receipt replays with zero external processes. `fit exists θ in D`
   has these outcomes:
   - **Compared:** certify one feasible witness. This is cheap.
   - **Conflict:** needs a universal infeasibility proof over D × the bounded box.
   - **SystematicsLimited:** needs both a passing witness and a δ₋ for which every θ fails.
   - **Unresolved:** otherwise.

   Engines:
   - (a) Affine + Gaussian nuisances + bounded systematics. Marginalise analytically with V = C + A S Aᵀ. A dual
     certificate gives global infeasibility: any u with Xᵀu = 0 gives Q ≥ 2uᵀy − uᵀVu − 2Σ b_j|(Bᵀu)_j| for all θ
     and all δ in the box.
   - (b) Nonlinear bridges (Ω_m, w0, wa): interval branch-and-bound over validated enclosures. I_flat must be
     upgraded to parameter boxes.

   Anti-projection-loss: a joint conflict needs one shared assignment across all probes.
4. **SN Ia reference topology.**
   - Raw photometry is a measurement; everything from SALT fitting up is an inference.
   - Vector nuisances `along <Matrix>` (Fragilistic: ~105 passbands).
   - Discrete model choices are asymmetric bounded envelopes.
   - BBC is a kinematic RegimeApproximation with `valid when`, not ontology.
   - Data-source topology: light_curve ⊂ object ⊂ host provenance keys, plus `includes`/`supersedes`.
   - A mechanical dependence decision table: pool, Blocked(UnknownDatasetDependence), Blocked(DatasetDoubleCounted),
     compare-on-common-objects, compare families, or independent.
   - Selection effects through `debias bbc` / `truncated_gaussian` / a hierarchical backend.
5. **AI-agent audit loop.** `plumb audit candidate.plumb --theory T --scope std.scopes...` produces a 4-bucket
   report: certified conflicts and cores, compared, conditional, unchecked/missing bridges. It includes a
   machine-readable `next_action`.

   Guardrails:
   - Frozen lockfile-pinned scope.
   - No shadowing std (P0341).
   - A single global witness per scope audit (P0340).
   - No "% verified".
   - Candidate-invented assumptions are quarantined.
   - DoF/identifiability refusal.
   - Tamper-evident attempt chains.
   - Calibration/validation scope splits.

## Roadmap it proposed
- **Phase 0:** loader/std/lockfile; bounded pooling; heterogeneous compare + dependence gate.
- **Phase 1:** PremiseGraph/Footprint; fix/pin/free; cycles.
- **Phase 2:** interfaces/reductions; variant/freeze; `plumb audit`; global witness.
- **Phase 3:** `fit exists`, dual certificates, interval B&B, external witness protocol, validated Cholesky.
- **Phase 4:** flagship std.sn_ia / bao / ladder modules.
