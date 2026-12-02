# Plumb Capability Plan and Roadmap (`plumb-hubble`)

**Status: active flagship proof of concept.** Checked against Plumb `main` @ `166ccc3` and `plumb-hubble` @ `4346e75`.

`plumb-hubble` is the **first proof-of-concept domain** for Plumb's compile-to-validate workflow: lock one self-discoverable observational backbone, encode proposed solutions from the literature as one self-contained `.plumb` file each, and let Plumb act as a strict, simple referee—like Lean or a unit-test harness that human physicists and AI agents bash proposals against. Once this pattern is proven end-to-end on the Hubble tension, the same workflow extends to recent papers across the other physics fields already represented in Plumb's `std/` and `examples/`.

This document is the requirements input for Plumb's core design. All ten historical K0 referee holes from `d781ffe` are closed on `80aa15a`; what remains is a short, focused path to clean literature triage—with the autonomous discovery-swarm apparatus retired to keep Plumb simple and mess-free.

---

## 1. Core principle: checker, not estimator or swarm

- **Plumb verifies fits; it is not an MCMC or theory-generation engine.** External optimizers propose witnesses (`--witness`) and linear-system reductions; the pure Rust kernel checks published summaries, certifies GLS solutions (`fit ... projected by B`) and dual bounds, and runs native exact affine elimination plus interval branch-and-bound on at most 4 nonlinear parameters. Every receipt replays deterministically with zero external processes.
- **Plumb is a simple tool that agents build their own scaffolds around.** Plumb provides a self-discoverable backbone, strict candidate quarantine, honest verdicts, and actionable diagnostics. It does **not** embed an autonomous LLM swarm, Librarian clustering, Breaker orchestration, or campaign-tracking machinery.
- **Structural checks run first** (scaling degeneracies, identifiability, conditioning, cycles, data-leaf/release aliasing) as millisecond kill-switches, while every headline claim rests on a certified numerical enclosure over byte-pinned data.

---

## 2. Verdict vocabulary

Audits against a frozen, lockfile-pinned scope return a deterministic receipt (`plumb.receipt/v1` + `plumb.audit_body/v1`).

**Implemented on Plumb `166ccc3` (`AuditStatus` in `src/domain/verdict.rs`):**
- **`Contradicted` (`contradicted`):** Certified universal lower bound $\inf_{\theta,\delta}\chi^2 > B$ over the declared parameter and systematic box (or a violated per-block budget), with bounded MARCO minimal conflict core(s) and assumption ledger. Final for that box; widening the box registers a new candidate.
- **`Uncovered` (`uncovered`):** At least one required scope observation is blocked (`IncompatibleConditioning` → `escalate_tier` with `unsatisfied_conditioning`, or `MissingBridge` → `provide_bridge`), unassessed, or excluded from `global_joint` due to overlap (`joint.excluded`). Never a survivor.
- **`NotContradicted` (`not_contradicted`):** Full coverage of the executable scope with **one shared witness** $\theta^*$ in the declared boxes satisfying **every pre-registered per-block $\chi^2$ budget** (and declared partition-tension $Q_{\mathrm{DMAP}}$ where applicable). A single global $\chi^2$ budget is disallowed because well-fit rows dilute a real single-probe pull.
- **`Accommodation` (`accommodation`):** Passes `NotContradicted`, but fails **predictive surplus**: at least one candidate-added parameter is read only by observations inside the baseline's conflict core(s). Reported via `audit_summary.accommodation` (`parameters`, `conflict_core`, `relabeled_assumptions`) with `next_action: reduce_freedom`—preventing single-knob ladder-to-CMB fudges from looking like genuine survivors.
- **`SystematicsLimited` (`systematics_limited`):** Conflict disappears only inside declared deterministic `bounded` systematic intervals.
- **`Unconstrained` (`vacuous`):** Exceeds declared scope complexity limits (`price` / `free_parameters`) or contains unused/non-identifiable parameters.
- **`Unresolved` (`unresolved`):** Search or numerical precision ran out—never treated as a pass (`next_action: supply_witness`).
- *(Static refusals `P0341`/`P0342`/`P0343` and type/unit/lock errors exit with code 2 before audit receipt emission; machine-readable refusal output is tracked in `GAPS_FOR_PLUMB.md`.)*

**Explicitly deferred (not needed for literature triage):**
- **`Explains` / campaign-multiplicity scoring:** Requiring prequential held-out log-score gain $\ge \ln(N_q/\alpha)$ across a sequential search campaign plus sealed future predictions. Paper II claims no "explains"—it reports `NotContradicted` survivors alongside their full assumption ledger, auxiliary-scope columns, and open checks.

---

## 3. Fidelity tiers and conditioning-driven promotion

| Tier | Hubble-flagship inputs | Role |
| --- | --- | --- |
| **T0** | Published scalars with explicit conditioning: $H_0$, $M_B$, $a_B$, BAO $h\cdot r_d$, Planck $r_d$, BBN $\omega_b$, H0DN Table 4. | Sanity checks, structural scaling kills, quick routing. |
| **T1** | Correlated compressed likelihoods: DESI DR2 13-row BAO + covariance, early-$\Lambda$CDM $(\theta_*, \omega_b, \omega_{bc})$ 3×3 block, BBN $\omega_b$ (nuclear rates `bounded`) + $Y_P$, SH0ES-disjoint binned SN Ia shape, calibrator-only $M_B$, $r_d$ by certified quadrature, correlated chronometers, globular-cluster age. | **Primary triage backbone** (`hubble.backbone`). |
| **T2** | Byte-pinned primary data vectors: SH0ES R22 FITS $y, L, C$ ($3492\times 47$), Pantheon+ (1701 SNe), DES-Dovekie, H0DN covariances. | Native re-derivation (`M1`), baseline tier coherence, finalist deep-checks. |
| **T3** | Optional versioned external backends (CLASS/CAMB Boltzmann codes; full Planck, ACT, SPT TT/TE/EE likelihoods) behind versioned pins and code-discrepancy bounds. | Optional depth for finalists only. Always tagged **backend-evaluated**, never kernel-certified. |

Photometry, crowding simulations, SALT2/SALT3 fits, and BBC pipelines are **out of scope** and enter only as named upstream assumptions.

**Conditioning-driven promotion:** A candidate blocked on an observation's `conditioned on ... requires` clause is never excused. If the primary backbone already uses the deepest available T1/T2 block directly (e.g., native $r_d$ quadrature + early CMB 3×3 rather than Planck's published $r_d$), a proposal modifying pre-recombination physics cleanly returns `Uncovered → escalate_tier` naming the exact deeper tier (full CMB damping tail at T3) required to decide it. Explicit `supersedes_for` substitution rules are useful when T0 and T1 summaries coexist in the same scope, and remain an optional refinement.

---

## 4. Cross-module factor form and stacking gates *(implemented on `80aa15a`)*

Cross-module fit outputs (`fit ... emit` → `body.emitted`, consumed via `pin`) are **affine-Gaussian-plus-box factors**, never posterior samples, KDEs, or opaque likelihood handles. Each factor carries:
1. Certified value and statistical covariance $\Sigma_{\mathrm{stat}}$ on typed axes/units;
2. Signed loadings on shared Gaussian nuisances by canonical `(module, symbol)` key;
3. Deterministic `bounded` systematic responses kept strictly outside $\Sigma_{\mathrm{stat}}$ so shared bounds add coherently and cancel cleanly;
4. Primitive data leaves (row/object/catalogue/release IDs), assumption ledger, conditioning, and `valid when` domain;
5. For projected singular covariances (`projected by B`), verified range projection, null dimension, and discarded-contrast diagnostics.

**Parameter semantics:** `fix` (witness on `Compared`, load-bearing premise on `Conflict`), `free p in [a, b]` (profiled box, finite endpoints enter ledger on `Conflict`), `pin p from upstream.p` (adds emitted factor with full covariance, nuisances, bounds, leaves, and ledger), and analytic Gaussian `marginalise` only on declared Gaussian nuisances.

**Joint vs. sequential stacking:** The joint fit is ground truth. Sequential `pin` is licensed only when all five gates pass: affine/certified coordinate transfer, full shared-parameter covariance, disjoint data leaves (down to row/object/release IDs), canonical nuisance/bound propagation without double-counting (`includes` / `BoundedInCovariance`), and satisfied `conditioned on` + `valid when` domains. Any failure refuses (`Blocked`) and forces a joint fit.

---

## 5. Unified frozen Hubble backbone & triage workflow

The historical `plumb-hubble` layout routed 15 candidates across 9 different narrow scopes, included `open` lines that forced `audit_summary` to `uncovered`, and collapsed several candidates to single-point boxes (`[69.03, 69.03]`). Literature triage replaces that with **one canonical, data-disjoint primary scope** plus internally disjoint auxiliary scopes:

### Primary scope: `hubble.backbone` (data-disjoint, zero `open` lines)
All six blocks share zero underlying data leaves (verified by `global_joint` reporting empty `joint.excluded`), declare `baseline flat_lcdm_...`, explicit `allow`, complexity `limit`, and per-block $3\sigma$ / $5\sigma$ budgets:
1. **`ladder`:** calibrator-only R22 `mb_projection` (no Hubble-flow SNe, no baked-in $q_0 = -0.55, j_0 = 1$).
2. **`sn_shape`:** SH0ES-disjoint 20-bin `pantheon_disjoint_sn` (all 281 SH0ES CIDs removed; same photometric system as R22 calibrators).
3. **`bao`:** `desi_dr2_bao` (13 rows; excludes derived `desi_hrd` and DR1 tracers).
4. **`early`:** `early_cmb_gaussian` (3×3 $\theta_*, \omega_b, \omega_{bc}$) + `t1_cooke_baryons` (nuclear rates `bounded`) + `aver_2021_yp`, with $r_d$ computed natively by certified quadrature (excludes Planck $H_0$/$r_d$ marginals).
5. **`clocks`:** `cc15_correlated` (15-row Moresco BC03 cosmic chronometers).
6. **`age`:** `valcin26` (globular-cluster cosmic age; excludes `valcin21`).

Backbone-wide known limits (CMB damping tail, non-FLRW BAO transfer, CF4 velocities, Weyl potential) are documented once beside the scope rather than as `open` lines inside `hubble.backbone` so `NotContradicted` remains reachable.

### Disjoint auxiliary / diagnostic scopes (reported as side columns, never merged into primary)
- `hubble.ladder_paths` (H0DN V00 + leave-one-out V08/V12/V13 + orthogonal O1/O2 — replaces R22, never co-loaded with it)
- `hubble.sn_system` (DES-Dovekie 22-bin survey split with $\Delta M_{\mathrm{legacy}}$ or Union3 — tests SN-system sensitivity)
- `hubble.local_matched` (10 NGC 4258-anchored Cepheid/TRGB/JAGB hosts)
- `hubble.growth` (DESI DR1 ShapeFit $f\sigma_{s8}$ + DES Y6 $S_8$ — kept out of primary due to shared DESI tracers)
- `hubble.independent` (TDCOSMO, sirens, masers, SBF, EPM, FRB)
- `hubble.local_structure` (Kenworthy+19 / CF4 void checks)

### Triage workflow & anti-gaming contract *(enforced by Plumb `80aa15a`)*
An external thin batch script (or any user/agent workflow) runs `plumb audit paper_XXXX.plumb --theory T --scope hubble.backbone [--witness w.json] [--parent prev.json] --json`:
- **Candidate whitelist (`P0342`), `*.cand.*` quarantine (`P0343`), no shadowing (`P0341`):** Candidates may only declare `assumption` (in `*.cand.*`), `theory`, `def`, `predict`, `audit`, and `claim`; they cannot author data, scopes, budgets, rules, or forged `std` grants.
- **Complexity ledger & global witness:** Counts effective free parameters, constant-folded numeric literals (blocking fitted numbers disguised as constants), and dropped baseline grants; `global_joint` enforces one shared witness across all blocks; `--parent` chains revisions; workspace `plumb.lock` pins every module and artifact.
- **Dual evaluation per paper:** *At-claim* (`--witness` set to the paper's quoted best fit) and *over-box* (the paper's quoted physical prior/95% box — never point-interval hacks in the `.plumb` file).
- **Deterministic controls (replaces synthetic mock-universe `S0`):** Before triaging any corpus paper, verify: (1) baseline $\Lambda$CDM is `Contradicted` on `hubble.backbone`, (2) all four leave-one-node-out $\Lambda$CDM triples are `NotContradicted`, (3) anti-gaming canaries are refused (`P0341`–`P0343`), and (4) known accommodations ($z < 0.01$ $M_B$ step, free calibrator-to-flow $\Delta M$) are flagged as `Accommodation`.

---

## 6. Per-candidate latency targets

| Tier | Warm target (single candidate) | Notes |
| --- | --- | --- |
| **T0** | $\le 50\text{ ms}$ | Structural checks + scalar comparisons. |
| **T1** | $\le 1\text{ s}$ witness check; $\le 10\text{ s}$ box certify (p50) | Needs broader dependency-aware quadrature/integrand memoization beyond the current 64-entry closed-integrand cache. |
| **T2** | $\le 60\text{ s}$ on cached SPD certificate | Cold SPD proof $\le 120\text{ s}$ (8 cores, $\le 2\text{ GiB}$ RSS); SPD disk memo + parallel `validate` are landed on `80aa15a`. |
| **T3** | External backend time (optional) | $\le 1\text{ s}$ in kernel to emit `Uncovered` / `escalate_tier`. |

Strategy: accelerate witness-first evaluation (`--witness`), dependency-aware quadrature/prefix memoization, and cached SPD certificates—never weaken certification tolerances or drop box verification.

---

## 7. Focused remaining roadmap

### Completed on Plumb `166ccc3` & `plumb-hubble` `4346e75`
- **All 10 K0 referee holes closed:** candidate quarantine (`P0341`/`P0342`/`P0343`), role-scoped grant authority, complexity ledger with literal counting and unused-parameter detection, per-block $\chi^2$ budgets + `global_joint`, two-sided `chi2_min` bounds + `q_dmap`, Planck $(H_0, r_d)$ shared-posterior refusal, workspace module + artifact `plumb.lock` enforcement, selective-import closure + qualified names, bounded MARCO all-MUS enumeration (20-core cap), and relative adaptive quadrature.
- **Core K1, K2 triage gates, and T2 linear-algebra engine landed (`166ccc3`):** `plumb audit`, `--witness`, `--parent` chains, predictive-surplus `Accommodation` gate, `supersedes_for` tier-fallback routing (`P0323`), shared quadrature memoization across graph & dense paths, fractional `pow` at `0`, `certified_root`, pure CSV/FITS readers, `validated_ldlt`, native projected GLS (`fit ... projected by B`, `emit`, `pin`), transitive `active_biases`, disk SPD memo, and parallel `plumb validate`.
- **Hubble migration, unified backbone scope, and batch triage harness (`4346e75`):** All 32 JSON artifacts migrated `/v0` → `/v1`, 46 modules + 39 receipts passing, canonical 9-block data-disjoint scope (`hubble.backbone_t1`, zero `joint.excluded`) + companion scopes built, 4 starter box+witness papers audited end-to-end via `scripts/triage_papers.py` (with `baseline_lcdm` → `contradicted`, `early_rd_shift` & `late_w0wa` → `uncovered`, and `screened_fifth_force` → `accommodation`).

### Active remaining milestones (in order)

1. **Backbone solver polish (`GAPS_FOR_PLUMB.md` #1–2).**
   - Existential bounded-systematic handling in `validated_consistency`, active-dimension splitting in `global_joint`, clean `open`-entry metadata, and machine-readable `--json` output on exit 2 static refusals.
2. **Native raw GLS re-derivation (`M1` — required before Paper II publication).**
   - Wire native 3,492×47 SH0ES R22 FITS GLS (already verified working numerically on `80aa15a`/`166ccc3`: $\chi^2_{\min} \in [3552.75858, 3552.76010]$) into `plumb-hubble` with source-ordered manifests and row IDs, and resolve H0DN's decimal-exported 255×255 covariance null-space rounding (`\|CN\|_\infty \approx 5.04 \times 10^{-18}`) via exact construction or a certified rounding-aware projection.
3. **Pilot triage (17 H0 Olympics models) → full pre-registered arXiv corpus (~75 papers).**
   - Run via `scripts/triage_papers.py` with double encoding, equation citations, steelman rule, and at-claim + over-box audits. Produce Paper II's certified per-class triage table, "killed by an unused counter-constraint" rate, and coverage-gap map.

### Optional / future depth (non-blocking)
- **Versioned external physics backends (T3):** CLASS/CAMB + full CMB TT/TE/EE likelihoods behind pinned code/precision/discrepancy manifests for the handful of finalists that clear T1/T2 (and analogous external backends for other physics domains).
- **Tabulated 1D/2D likelihood grids (`noise tabulated(...)`):** For asymmetric non-Gaussian side probes (TDCOSMO, GW sirens, FRB, KiDS-Legacy).
- **Prequential holdout / `Explains` scoring:** Only if ever making statistically calibrated discovery claims rather than literature triage.
- **Additional flagship domains:** Repeat the same locked-backbone + one-file-per-paper workflow on recent papers in other physics fields built on Plumb's multi-field `std/`.

---

## 8. Do-not-build list

Do **not** build inside Plumb:
1. MCMC, nested sampling, HMC, or Bayesian evidence integrators;
2. A general nonlinear optimizer in the kernel (interval B&B stays at $\le 4$ nonlinear parameters);
3. Boltzmann or recombination PDE solvers inside the trusted kernel;
4. SALT/BBC/photometry pipelines, hierarchical models, or emulators in the trusted path;
5. Posterior samples, KDEs, or opaque likelihood handles as stacked results;
6. Free-function $E(z)$ candidates;
7. Autonomous theory-generation swarms, LLM calls, Librarian clustering, Breaker frameworks, schedulers, databases, or leaderboards inside Plumb;
8. Plausibility rankings or "% verified" scores;
9. Candidate-authored scopes, data, or thresholds;
10. Automatic silent covariance repair;
11. Brute-force search over all assumption combinations;
12. New semantic JSON schemas;
13. Automatic `interface`/`reduction` discovery before hand-run triage demonstrates the need.

---

## 9. Binding decisions

1. **Flagship headline:** `plumb-hubble` / Paper II delivers a **certified compile-to-validate triage catalogue** of real Hubble-tension papers against one frozen backbone, quantifying the "killed by an unused counter-constraint" rate, explicit assumption ledgers, accommodation flags, and remaining coverage gaps. It does not claim new physics.
2. **SH0ES R22 native FITS (`M1`):** Not a blocker for starting the triage harness, but **required before Paper II is shown publicly** for credibility with distance-ladder practitioners.
3. **Statistical thresholds:**
   - `Contradicted` is claimed at a $5\sigma$-equivalent budget.
   - $3\text{–}5\sigma$ is reported as a *tension*, never a conflict.
   - `NotContradicted` requires every pre-registered block to clear its $3\sigma$ budget at one shared witness.
   - Minimal conflict cores are reported at both $3\sigma$ and $5\sigma$.
4. **Workflow:** One-claim commits directly on `main` with pass / conflict / refusal triad fixtures; `GAPS_FOR_PLUMB.md` tracks active kernel requirements cleanly.
5. **Status:** **Unparked.** The core Plumb referee prerequisites are now in place on `80aa15a`; `plumb-hubble` proceeds directly through migration, backbone consolidation, `M1`, and arXiv triage.
