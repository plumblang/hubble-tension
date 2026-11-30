# Fable — capability plan, emphasis: the swarm

Audited against Plumb `main` @ `d781ffe` (2026-11-30, "Milestone 4: verified std … distance ladder"), release build
in a private target dir. Every experiment ran in my scratchpad against a byte-identical copy of `std/`. Nothing in
either repo was touched except this file.

**Judgment in one paragraph.** Plumb should not become a fitter, and it does not need to. A swarm needs a referee
that decides optimisation *statements*: "this point fits every probe" (one evaluation), "no point in this box fits"
(a certified bound), "this fit is the minimum" (a certificate). Proposing points is untrusted work for SciPy and the
agents. Posteriors, MCMC and evidences stay out. What is missing today is not numerical power but *refereeing*: a
candidate currently writes its own obligations, budgets and data, so it can pass anything. The plan below fixes that
first, then speeds up the one path the swarm uses ten thousand times: certify a supplied witness.

## 1. Decisions

| # | Decision | Position | Conf. | Rationale |
| --- | --- | --- | --- | --- |
| D1 | Scope of inference | **(a) + (b) are the product; a deliberately small (c); never (d).** (c) is what `consistency_graph` already has: exact affine profiling and interval branch-and-bound on ≤ 4 nonlinear parameters. Fitting is not overextension *as long as Plumb certifies fits and never produces posteriors*. | high | "∃ witness" costs one evaluation and "∀ bound" is a certificate; both are kernel-shaped. Sampling is neither deterministic nor certifiable. |
| D2 | Structural vs numerical | **Structural results veto, numerical results witness.** Scaling degeneracies, identifiability and dual/branch-and-bound infeasibility are the only source of ∀-statements, so they kill whole candidate *families* and are stored as lemmas. Fits only ever show that one instance is possible. Effort ≈ 30 % structural, 70 % numerical, but structural runs first and for free. | high | A swarm wastes most of its budget re-proposing members of a dead family. One `exact_scaling` lemma retires thousands. |
| D3 | What a stacked result carries | **An affine-Gaussian-plus-box factor form**: value, loadings on primitive noise sources, loadings on shared nuisances by canonical symbol, bounded responses (never folded into C), ledger, data leaves, conditioning and validity domain. For a *fitted* output add the certified minimiser, a Fisher block and a **Gaussianity-defect bound** over Δχ² ≤ 25. No samples, no opaque likelihood handles. `fix` = premise; `free p in [a,b]` = profiled; Gaussian nuisance = analytically marginalised (identical to profiling when linear); `bounded` = box-profiled with the witness reported; `pin p from fit` = desugars to a joint factor. Nonlinear marginalisation is not offered: where profile and marginal disagree the verdict is `NonIdentifiable`. | med | Profiling is an optimisation statement and certifiable; marginalising is a volume and prior-dependent (the EDE profile-vs-Bayes split in research/04 §3.2.6). |
| D4 | Joint vs sequential | **Joint is the semantics; sequential stacking is an optimisation that must be licensed.** Legal iff (i) upstream is affine in the passed parameters or its defect bound is under a frozen tolerance, (ii) every parameter shared by upstream and downstream bridges is exported with full covariance, (iii) no shared data leaf, (iv) shared nuisances travel by symbol, (v) downstream does not change anything upstream was conditioned on. Otherwise `Blocked(InsufficientInterface)` and the audit re-joins. | high | (ii) is the classic error (passing H0 where M_B was needed). (iii)–(v) are already mechanical gates on `main`; (i)–(ii) are small graph checks. |
| D5 | Fidelity tiers | **T0** published scalars (H0, M_B, r_d, h·r_d): routing and structural kills. **T1** compressed likelihoods (DESI DR2 13 rows + cov, θ*/ω_b/ω_m 3×3, BBN ω_b with bounded rates, binned SN shape, M_B with anchor breakdown, r_d by quadrature): where the swarm lives. **T2** public vectors (R22 y, L, C; Pantheon+ 1701; DES-SN5YR; H0DN). **T3** external likelihood backends (Boltzmann codes) for ≤ 10 finalists. **T4** pixels: out of scope. Promotion rule in §3.4. | high | Tier is forced, not chosen: the conditioning gate blocks ΛCDM-conditioned summaries for off-ΛCDM candidates, which is exactly the signal to climb. |
| D6 | Performance | Per-candidate audit targets: **T0 ≤ 20 ms; T1 ≤ 1 s p50, ≤ 10 s p99; T2 ≤ 60 s on a warm scope pack; T3 hours, external.** Means, in order: witness-first audits; a content-addressed *scope pack* (data-side factorisations and baseline minima computed once per scope, not per candidate); validated floating-point interval LA replacing exact ℚ above n ≈ 50; memoised quadrature rows; per-obligation memo keyed by IR-closure hash; process-level parallelism. | high | Measured today: scalar audit 6 ms; 15-row nonlinear witness check 0.9 s; 3-parameter search 1 s with narrow boxes, 74 s with a wide r_d box; a 4-parameter module > 9.5 min (killed). Search is the cliff, not checking. |
| D7 | Verdict semantics | **Not contradicted** = one shared witness inside the declared boxes at which *every pre-registered block* meets its own frozen χ² budget, with full coverage. **Contradicted** = a certified core. **Explains better** = certified worst-case *prequential* log-score gain over the frozen baseline ≥ ln(N_q/α), N_q = claim-grade queries spent in the campaign. In-sample Δχ² is a ranking signal only. Candidates may not write obligations, budgets or data (§3.5). | med-high | Verified today: a 3.3σ ladder pull hides inside an "accepted" 15-row total; and a `fudge` parameter passes with a ledger identical to ΛCDM. |
| D8 | Do not build | MCMC, nested sampling, evidences; a general optimiser; a Boltzmann solver or recombination code; SALT/BBC/photometry; a symbolic-regression or theory-generation engine; LLM calls inside the kernel; a scheduler, database or leaderboard service inside Plumb; "% verified" or any single scalar plausibility; samples or KDEs as stacked results; candidate-authored scopes or thresholds; a new semantic JSON schema (the verdict is a receipt version). | high | Rule 8, and each of these either breaks determinism or duplicates a mature tool. |

## 2. Current state (`main` @ `d781ffe`)

### 2.1 What already supports the swarm

| Capability | Where | Verified by running |
| --- | --- | --- |
| Free parameters profiled over boxes: `at H0 in [60 …, 80 …]` | `src/evaluate/consistency.rs:117` | yes |
| Exact affine minimisation with a convex tangent lower bound; interval branch-and-bound otherwise (≤ 4096 nodes) | `consistency.rs:853`, `:1133`, `:25` | yes |
| One deletion-minimal conflict core, minimality proved, core ledger in `measures` | `consistency.rs:1236` | `planck_vs_shoes_h0` → core `[planck_2018_h0, shoes_2022_h0]`, χ² ≥ 24.6 |
| Witness values in the receipt | `consistency.rs:1307` | yes (but in raw SI rationals) |
| Heterogeneous joint compares (vector + scalars, different roles) | `consistency_graph` only | yes; `gaussian_ldlt` still refuses with P0302 (`elab.rs:1593`) |
| Conditioning gate | `compare.rs:2079` | honest free-r_d candidate → `BLOCKED(IncompatibleConditioning)` against `planck_2018_rd` |
| Circular-calibration and aliased-data-leaf gates | `graph.rs:935`, `:959`; wired at `consistency.rs:1366-1371` | not re-run |
| P0330 cycles over imports/defs/lineage/`after` | `graph.rs:435` | not re-run |
| Affine observable stacking, exact cancellation of shared and bounded terms | `compare.rs:2662`; `std/astronomy/cepheids.plumb` | `cepheid_diff_cancellation` → χ² = 0 |
| Shared nuisances and bounded terms pool by canonical `module::name` | `consistency.rs:264` | not re-run |
| Real `std/` (18 locked modules, DESI DR2 artifacts), `plumb lock [--check]` | `std/lock.json`, `runner/mod.rs:83` | a stale std pin was refused while another agent was mid-edit |
| Std shadowing refused | P0121 | redeclaring `shoes_2022_h0` → error |
| Workspace-local imports | `loader/mod.rs:390` | `import cands.base` works (segment names must not be keywords: `shared` fails) |
| p-value budgets refused in graph compares | `consistency.rs:63-71` | read only |

### 2.2 Where research/05 is stale

- "Single-file, fixed-parameter checker that never solves" — **stale.** See the first three rows above.
- R1/R2 (loader not wired, placeholder `std_lock_sha256`) — **fixed.** Receipts carry the real std lock hash.
- R4 stacking "missing" — **half fixed.** Affine stacking of *observables* exists. Consuming a *fit output* does
  not: `emitted_artifacts` is still always empty (`check.rs:94`) and there is no Σ_θ.
- R7 cross-module pooling, R14 cycles/circularity, C0 heterogeneous compares, D1 lineage — **landed.**
- R11 quadrature in SI taking 305 s — **fixed**: the two `r_d_comoving` claims in
  `std/cosmology/recombination.plumb` take 0.56 s together.
- R17 cores — **partly landed**: one minimal core. Still missing: all cores, hitting sets, relaxations/variants.
- Units: `mas`, `arcsec`, `yr`, `d`, `K` now exist (`num.rs:145-159`).
- Still accurate: exact-ℚ LDLᵀ only, no FITS/CSV, no validated float LA, `MAX_EVAL_STEPS = 200_000`
  (`compare.rs:31`), 10 box dimensions (`compare.rs:28`).

### 2.3 Gaps the swarm hits immediately (all verified in scratch)

1. **A candidate referees itself.** Obligations are evaluated only from the entry module
   (`check.rs:232`, `resolve.rs:296`). A scope names concrete compares against concrete theories; it cannot be
   applied to a candidate. So the candidate writes its own `compare`, `accept` and observables. My
   `cand_fabricate2.plumb` invented `my_h0 = 70 ± 5`, set `accept chi2 <= 1000` and got `COMPARED`.
2. **Free parameters are invisible.** `cand_gaming_affine.plumb` granted every std assumption, bridged SH0ES as
   `H0 + fudge`, and got `COMPARED` (χ² ≈ 3·10⁻⁴) with a ledger *identical* to ΛCDM's, in 6 ms. Nothing in the
   receipt records that a parameter was added.
3. **Grants are promises nobody checks.** Any candidate may `grants ontology.standard_bbn_recombination` while
   changing r_d, which un-blocks every ΛCDM-conditioned summary.
4. **Total-χ² budgets dilute tension.** `desi_shoes_rd_honest` is `COMPARED` at χ² ≈ 23.8 ≤ 25, of which DESI's 13
   rows contribute 12.8 and the single SH0ES row ≈ 10.9 (a 3.3σ pull). At T2, with 5000 rows, a total budget
   detects nothing.
5. **`chi2` on a `Compared` finding is not the minimum.** Search stops once the budget is met
   (`consistency.rs:917`). There is no two-sided χ²_min enclosure, so Δχ² against a baseline cannot be certified.
6. **No witness import.** An external fitter cannot hand the kernel a point as an artifact; the only route is
   `at p := <literal>` typed into the source, which changes the IR hash of the candidate.
7. **Search cost explodes.** DESI + SH0ES + Planck r_d, 3 free parameters, narrow boxes: 1.0 s. DESI + SH0ES with
   r_d ∈ [130, 150] and no r_d anchor: 73.6 s. A module with one 4-parameter and one 3-parameter compare over four
   observables: not finished in 9.5 min (killed). Checking a supplied point on the 15 rows: 0.9 s.
8. **No attempt chain.** `predecessor_attempt_id` is always `None` (`runner/mod.rs:124`).
9. **Workspace module pins are not enforced by `check`.** After editing a module listed in `plumb.lock`,
   `plumb lock --check` refuses but `plumb check` passes with exit 0. A frozen scope living in `plumb-hubble`
   would not actually be frozen.
10. **`audit` is an alias of `check`** (`bin/plumb.rs:35`); there is no candidate-level verdict or next action.

## 3. Design: the swarm loop

### 3.1 Roles and the loop

```text
        ┌────────────── orchestrator (external; holds registry, budgets, holdout) ──────────────┐
Proposer agents ─► candidate.plumb ─► REGISTER (hash-chain) ─► plumb audit @T0 ─► verdict + next_action
     ▲                                                              │
     │  next_action                    Fitter (SciPy/iminuit, untrusted) ─► witness artifact
     └──────────────────────────────────────────────────────────────┘
Librarian: dedup, cluster, lemma library      Breaker agents: try to pass known-false canaries
Curator:   escalation packets for humans      Plumb: pure, deterministic, replayable; decides everything
```

One trusted component, everything else untrusted. A receipt must replay with zero external processes.

### 3.2 What a candidate is

A candidate is **one `.plumb` module that is a diff against a frozen baseline**, in a restricted sub-language.
Four kinds:

| Kind | What it may do | What it costs |
| --- | --- | --- |
| **Variant** (new physics) | Swap named `def`s or interface members of the baseline theory; add `free` parameters with boxes. | 1 per parameter, 1 per numeric literal, 1 per dropped std assumption. |
| **Relaxation** (systematics) | Widen a `bounded` term, loosen a nuisance prior, or free an offset, but only for knobs the scope lists as `relaxable`, up to a literature-cited ceiling. | 1 per knob; reported as required magnitude ÷ published budget. |
| **New bridge** (coverage) | Map the theory onto an observable that has no std bridge. | Quarantined; counts toward coverage, never toward "better"; reviewed by a human before escalation. |
| **Lemma** (structure) | A `claim` discharged by an exact method: a degeneracy, an identifiability result or a family-level no-go. | Free. Goes to the lemma library and is matched statically against later candidates. |

```plumb
-- cand_rd_rescale.plumb                      (variant; 1 free parameter, 1 dropped assumption, price 2)
import std.cosmology.scopes.hubble_t1

assumption ontology.cand.early_energy_injection : PhysicalOntology
  "Extra pre-recombination energy density shortens the sound horizon by a factor (1 - eps)."

variant rd_rescaled of flat_lcdm_hubble_network
  swap   SoundHorizon.c_s_integrand(a) := (1 - eps) * standard.c_s_integrand(a)
  free   eps in [0, 0.1]
  grants ontology.cand.early_energy_injection
```

```plumb
-- cand_metallicity.plumb                     (relaxation; price 1)
import std.cosmology.scopes.hubble_t1

variant metallicity_stretch of flat_lcdm_hubble_network
  relax ceph_metal_sys to 3x
```

Two rules make the diff honest:

- **Consequence closure.** A variant edits the theory, never a std bridge. `r_d` and `θ*` both read
  `SoundHorizon.c_s_integrand`, so a candidate cannot shorten r_d and keep the baseline θ*. Swapping a member drops
  the std assumptions attached to it automatically; a candidate cannot re-grant a std assumption.
- **Whitelist.** A candidate module may contain `import`, `assumption` (namespace `*.cand.*`, quarantined),
  `variant`, `def`, `claim`, and quarantined `bridge`. It may not contain `measurement`, `inference`, `artifact`,
  `nuisance`, `bounded`, `compare`, `scope`, `accept` or `expect`. Violations are static refusals.

### 3.3 Submission and verdict

The scope is the referee, written once by humans, lock-pinned, parametric in the theory under test:

```plumb
-- std/cosmology/scopes/hubble_t1.plumb       (illustrative syntax; frozen and lock-pinned)
scope hubble.t1 for T realizes BackgroundExpansion, SoundHorizon, SnAbsoluteMagnitude
  baseline  flat_lcdm_hubble_network
  -- budgets: the p = 0.0027 (3 sigma) quantile of chi2 with the block's row count
  block bbn       : bbn_dh_omega_b                      accept chi2 <= 9        -- 1 row
  block cmb       : planck_theta_star, planck_omega_m   accept chi2 <= 14.16    -- 3 rows
  block sn_shape  : pantheon_plus_binned                accept chi2 <= 69.38    -- 40 rows
  block ladder    : shoes_m_b                           accept chi2 <= 9        -- 1 row
  block bao       : desi_dr2_bao                        accept chi2 <= 31.66    -- 13 rows
  order     bbn, cmb, sn_shape, ladder, bao             -- prequential order = public release date
  burn_in   bbn, cmb
  relaxable ceph_metal_sys up to 4x, gaia_zp_bright up to 3x, sn_survey_xcal up to 3x
  price     parameter := 1, literal := 1, dropped_assumption := 1, relaxed_knob := 1
  limit     price <= 3, free_parameters <= 3
  alpha     0.05
  open      cmb_damping_tail "Full TT/TE/EE likelihood; needs a T3 backend"
```

Submission: `plumb audit cand.plumb --scope std.cosmology.scopes.hubble_t1 [--witness w.json] [--parent attempt-…]
--out dir --json`. The witness file is a raw numeric artifact (parameter name → decimal in declared units), which
rule 2 allows. The reply is `receipt.json` with an `audit_body/v2` section (unknown fields still rejected). The
values below are illustrative:

```json
{ "scope":      { "id": "hubble.t1", "tier": 1, "lock_sha256": "…" },
  "candidate":  { "ir_sha256": "…", "canonical_diff_sha256": "…", "parent": "attempt-…",
                  "fingerprint": { "dropped": ["ontology.standard_bbn_recombination"],
                                   "interfaces": ["SoundHorizon"], "shift_signs": { "ladder": "0", "bao": "-" } } },
  "verdict":    "incomplete",
  "complexity": { "free_parameters": 1, "literals": 0, "dropped_assumptions": 1, "relaxed_knobs": 0, "price": 2 },
  "coverage":   { "blocks": 5, "evaluated": 4,
                  "blocked": [{ "block": "cmb", "reason": "incompatible_conditioning",
                                "needs": "ontology.standard_bbn_recombination", "unblocked_at_tier": 3 }] },
  "blocks":     { "bao": { "chi2": ["12.61", "12.63"], "budget": "31.66" }, "ladder": { "chi2": ["0.41", "0.42"], "budget": "9" } },
  "witness":    { "H0": "72.6 km/s/Mpc", "eps": "0.052", "on_box_edge": [] },
  "score":      { "in_sample_dchi2_lo": "19.8", "rank_score": "13.2", "prequential_gain_lo": null },
  "next_action": { "kind": "escalate_tier", "to": 3, "blocks": ["cmb"] } }
```

`verdict` is one of six values, and each maps to a closed set of `next_action.kind`, so the orchestrator routes
without reading prose:

| Verdict | Meaning | Next actions |
| --- | --- | --- |
| `refused` | Static gate tripped (whitelist, shadowing, price limit, lemma match). | `fix_diagnostic`, `remove_forbidden_item`, `retire_by_lemma` |
| `incomplete` | Some block blocked or unbridged. Never ranked as a survivor. | `provide_bridge`, `escalate_tier` |
| `no_witness` | No feasible point supplied or found within the kernel's search limits; no conflict proved either. | `supply_witness` (with the box and the tightest block) |
| `contradicted` | A certified core: the summed χ² of a block subset exceeds its summed budget over the whole box. | `retire` (with core, ledger, and the relaxable knobs that touch the core) |
| `vacuous` | Passes, but a new parameter is non-identifiable or sits unconstrained across the box. | `reduce_freedom` |
| `not_contradicted` | One shared witness meets every block budget, full coverage. | `hold_for_promotion`, `tighten_or_justify` (if a witness sits on a box edge) |

Costs are asymmetric and the loop exploits that. `not_contradicted` is one point evaluation. `contradicted` needs
a global bound. So the swarm soft-kills on `no_witness` after a fixed fitter budget, and spends certified-conflict
effort only on class representatives, where the result is a publishable no-go.

### 3.4 Tiers and promotion

| Tier | Hubble content | Blocks | Audit target | Who runs here |
| --- | --- | --- | --- | --- |
| T0 | Published scalars with conditioning: H0, M_B, r_d, h·r_d, Ω_m | ~10 rows | 20 ms | everyone; 10⁴–10⁵ attempts |
| T1 | DESI DR2 vector, (θ*, ω_b, ω_m), BBN ω_b, binned SN shape, M_B + anchor split, r_d by quadrature | ~100 rows | 1 s | the bulk; 10³–10⁴ |
| T2 | R22 y/L/C (3492), Pantheon+ (1701), DES-SN5YR, H0DN FITS | ~5·10³ rows | 60 s | ≤ 200 |
| T3 | Full CMB TT/TE/EE via a versioned Boltzmann backend; Plumb certifies bookkeeping only | — | hours | ≤ 10 |

Promotion (all conditions; demotion is immediate on any certified conflict):

- **T0 → T1:** not `refused`, no certified conflict, and every blocked block names a higher tier that un-blocks it.
- **T1 → T2:** `not_contradicted` at T1 with full T1 coverage, price within the scope limit, and either rank score
  ≥ 0 or membership of the Pareto front on (dropped-assumption set by inclusion, price). At most three per cluster.
- **T2 → T3 / human:** `not_contradicted` at T2, plus either prequential gain ≥ ln(N_q/α) or a strictly smaller
  hitting set than any known survivor; plus survival of a fixed number of Breaker audits; plus sealed predictions
  emitted (§3.6).

Before any candidate climbs, the baseline must pass **tier coherence**: each T1 summary is a certified consequence
of its T2 vector under the baseline (this is flagship M1 and M2). Otherwise a T1/T2 disagreement is a compression
bug, not physics. Every status is tier-qualified: "not contradicted @T1" is never reported bare.

### 3.5 Anti-gaming

| Attack | Defence | Enforced in |
| --- | --- | --- |
| Invent an assumption that un-blocks data | Candidate assumptions live in `*.cand.*` and can never satisfy a std `requires`. Std assumptions attach to theory members and are dropped when the member is swapped. | kernel |
| Add free parameters | Counted from the IR diff into `complexity`; scope `limit`; no parameter indexed by a data row. | kernel |
| Hide a fitted number as a constant | Every numeric literal outside a small structural whitelist (small integers and their ratios, `pi`) counts as a parameter. Constants must come from std with provenance. | kernel |
| Cherry-pick observations, budgets or regime | Obligations are generated from scope × candidate. Candidates cannot write `compare`/`accept`. Claiming a block is out of regime is a coverage loss, and ranking is lexicographic on coverage first. | kernel |
| Change one prediction, keep the convenient rest | Consequence closure through interface members (§3.2). | kernel |
| Absorb tension in a big vector | Per-block budgets at one shared witness, not a total χ². | kernel |
| Widen a systematic until it fits | Only `relaxable` knobs, up to a cited ceiling. The kernel certifies the **minimal scale λ** at which a witness exists (bisection on the existing box solver) and reports it: "needs Cepheid metallicity at 2.7× its published bound". Blocks that directly test the knob stay in scope. | kernel |
| Unfalsifiable flexibility | Identifiability gate (`exact_scaling`, Jacobian rank at the witness) → `vacuous`; prequential scoring gives no credit for accommodation. | kernel |
| Overfit in sample | In-sample Δχ² is never a claim. Rank score subtracts price × ln(rows). | kernel |
| p-hack over thousands of attempts | Registration before evaluation in a hash chain; claim-grade queries are counted per *cluster* and charged ln(N_q). | orchestrator; kernel verifies chain links |
| Probe the holdout adaptively | Holdout scopes run only at promotion; reply is one bit plus a coarse bucket; a failed query burns the cluster's budget. | orchestrator |
| Resubmit a renamed duplicate | Canonical diff hash after α-renaming; behavioural fingerprint (dropped set, interfaces touched, sign pattern of block shifts). | kernel emits; orchestrator clusters |
| Shop tiers or tolerances | Tier-qualified status; `Unresolved` is never a pass; thresholds live in the locked scope. | kernel |
| Tamper with the referee | Workspace module pins enforced at audit (gap 9); candidate file is the only unpinned input. | kernel |
| Exploit a verifier bug | Canary suite of known-false candidates shipped as refusal fixtures; Breaker agents rewarded for new ones; mock universes (§3.8). | CI + orchestrator |

### 3.6 Scoring "explains the data better" honestly

Three levels, each with a different licence.

1. **Rank score (exploration, any tier).** `R = [χ²_min(B).lo − χ²_C(θ*).hi] − price × ln(rows)`. The baseline lower
   bound is certified once per scope and cached; the candidate needs only its witness. `R` orders the queue and
   gates promotion. It is never reported as significance.
2. **Prequential gain (claim grade, T1+).** Blocks are scored in the scope's frozen release-date order; `burn_in`
   blocks fit both models and are not scored. For each scored block t, both models must predict D_t using only D_<t:
   `G_lo = Σ_t [ min over box(S_t^C) of ℓ_C(D_t | θ) − max over box(S_t^B) of ℓ_B(D_t | θ) ]`,
   where ℓ is the Gaussian log-density and `box(S_t)` is a certified outer box of the Δχ² ≤ q confidence set of the
   fit to D_<t. A parameter the earlier data do not constrain keeps its whole declared box, so the candidate is
   scored at its *worst* prediction: accommodation earns nothing, and wide boxes are charged automatically. The
   claim is licensed when `G_lo ≥ ln(N_q/α)`. Under the baseline with a correct Gaussian model, a likelihood ratio
   whose numerator was fixed from past data is a test martingale, so the false-claim rate over the campaign is ≤ α
   plus the coverage error of the boxes. With α = 0.05: N_q = 64 needs 7.2 nats (Δχ² ≈ 14.3); N_q = 1000 needs
   9.9 nats (≈ 19.8). The tension is worth 20–35, so a theory that *predicts* the ladder from early data can clear
   the bar and one that merely fits it cannot.
3. **Sealed predictions (the only unleaked test).** Every escalated candidate emits `prediction` items with
   enclosures for named future releases (Gaia DR4 anchors, DESI DR3, JWST Cepheid cycles). When the release is
   pinned as a new std revision, the old receipts are re-audited unchanged.

Level 2 is honest about one limit: the agents are language models that have read the literature, so the *shape* of
a candidate may already be tuned to data that the prequential order treats as future. The union bound covers only
structures that were registered. Level 3 is the only complete answer, which is why it is mandatory for escalation.

### 3.7 Ranking, deduplication, escalation

- **Dedup.** Exact: canonical diff hash. Semantic: cluster on the fingerprint. The clusters should reproduce the
  mechanism classes in research/04 §4 (L-a…L-m, E-a…E-g, T-a…T-d); a cluster matching none is itself a finding.
- **Rank.** Lexicographic: tier reached → verdict → coverage → Pareto front on (prequential gain, price,
  dropped-assumption set by inclusion). No scalar plausibility and no "% verified".
- **Escalate** (≤ 5 packets a week, one per cluster): a packet is generated from receipts only and contains the
  diff, the ledger delta against baseline ("what it gives up"), witness values with box-edge flags, required
  magnitudes against published budgets, the tightest surviving block (its nearest kill), sealed predictions, and
  campaign statistics (attempts, cluster size, queries spent). Candidate prose is marked untrusted.
- **Also escalate** certified family-level no-gos, and verifier anomalies (passes T1, fails T2 badly).

### 3.8 What must be in Plumb, and what stays outside

| Strictly in Plumb (trusted, pure, replayable) | External orchestrator (untrusted) |
| --- | --- |
| Scope applied to a candidate; one global witness per audit | Agent roles, prompts, scheduling across tiers |
| Candidate whitelist, quarantine, consequence closure | External optimisers that propose witnesses |
| Complexity ledger, literal counting, identifiability gate | Attempt registry and hash chain storage |
| Per-block budgets; two-sided χ²_min enclosures; baseline-relative Δχ² | Holdout secrecy and query budget; α bookkeeping |
| Witness artifact import; witnesses printed in declared units | Clustering, ranking, Pareto fronts |
| Minimal-scale certificate for relaxations | Escalation packets and human queue |
| Fit-optimality certificate and confidence-box enclosure (for level 2) | Mock-universe data generation (outputs are pinned artifacts) |
| `audit_body/v2` with verdict, fingerprint and `next_action` | T3 backend execution |
| Chain link (`parent`) verified; workspace pins enforced | Lemma library index (lemmas themselves are `.plumb` claims) |
| Scope pack cache, validated float LA | Dashboards |

### 3.9 First swarm experiments

**S0 — calibrate the loop on mock universes** (before any real claim). Three T1-shaped scopes with regenerated
data: (a) pure ΛCDM, no tension; (b) ΛCDM plus a planted 0.15 mag anchor offset; (c) ΛCDM with r_d shortened 4 %.
About 2000 attempts each. Pass criteria: every canary refused; in (a) no candidate reaches claim grade more often
than α; in (b) and (c) the planted mechanism leads its cluster. This measures the false-discovery rate and power of
the whole loop, including the agents, and is publishable on its own.

**S1 — the one-knob census at T1** (the first meaningful result on the real problem). Scope `hubble.t1` as above;
holdout scope: H0DN variants V08/V12/V13, CCHP TRGB/JAGB, TDCOSMO 2026, SBF, MCP masers, DES-Dovekie inverse-ladder
M_B, ACT DR6 N_eff and m_e. Candidates limited to one knob: one free parameter or one relaxed systematic, with the
assumptions a swap drops recorded but not capped. About 200 agents × 25 attempts. Deliverable: a
certified table, one row per mechanism cluster: node broken → required magnitude ÷ published budget → tightest
counter-constraint → verdict and tier. Expected and falsifiable:

- no one-knob late-time H(z) candidate survives, with a certified no-go for the cosmographic family (README claim 4,
  found by search instead of asserted);
- no single ladder knob survives the H0DN leave-one-out holdout (research/04 §4.4);
- r_d-rescaling variants pass T1 exploration with a large rank score and come back `incomplete` on the CMB block,
  with `escalate_tier: 3`. That is the correct answer and shows the loop does not overclaim.

The census is complete *relative to the registered candidates and the declared relaxable set*, and says so.
The swarm's added value over a hand-written relaxation list is the knobs nobody listed: each arrives quarantined.

**S2 — two-knob census** to enumerate size-2 hitting sets, then claim-grade prequential scoring.

## 4. Roadmap

Each milestone is a few one-claim PRs with pass / conflict / refusal fixtures. The canaries from §2.3 become the
refusal fixtures of K1.

| # | Milestone | Content | Unlocks |
| --- | --- | --- | --- |
| **K0** | Close the referee holes (1 week) | Enforce workspace pins in `check`; two-sided `chi2_min` enclosure on `Compared`; witnesses in declared units; `gaussian_ldlt` heterogeneous or retire it for joint use. | Trustworthy receipts. |
| **F1** | **First real result: M_B vs r_d at T1** | With today's `consistency_graph` plus per-block budgets: BBN ω_b + θ* + DESI DR2 with r_d *computed* by quadrature inside the theory, against compressed M_B. Certify that each triple of {ladder M_B, SN shape, BAO, BBN + θ* r_d} is consistent and all four are not. | README claim 1 at compressed level; the baseline for every scope. |
| **K1** | Scope as referee | `scope … for T`, blocks with budgets, baseline, one global witness; candidate whitelist and quarantine; complexity ledger and literal counting; `audit_body/v2` with verdict and `next_action`; witness artifact import; `parent` chain link. | **The swarm becomes safe to run.** |
| **S0** | Mock-universe calibration | Orchestrator MVP; canary suite; three mock scopes. | Measured error rates of the loop. |
| **K2** | Variants and relaxations | `variant … swap/free/relax`, consequence closure through interface members, `relaxable` knobs, minimal-scale certificate, all cores and hitting sets over declared knobs (flagship M3). | Systematics candidates; README claims 3 and 4. |
| **S1** | **One-knob census at T1** | As §3.9. | **The swarm becomes useful.** |
| **K3** | Speed | Scope pack cache; validated float interval LA (Rump-style residual bound) with exact ℚ kept as reference below n ≈ 50; memoised quadrature rows; FITS/CSV readers. | T2; flagship M1 (R22 3492 rows) and tier coherence. |
| **K4** | Claim-grade scoring | Fit-optimality certificate (exact for affine; interval Newton for ≤ 4 nonlinear parameters), confidence-box enclosure, prequential obligation, emitted sealed predictions. | S2; licensed "explains better". |
| **K5** | T3 protocol | Versioned backend interface for Boltzmann likelihoods; results recorded as backend-evaluated, never as kernel-certified. | Adjudicating early-Universe finalists. |

F1 precedes K1 on purpose: it needs almost nothing new, gives the flagship its first certified claim, and produces
the baseline numbers that every scope pack depends on.

## 5. Risks and open questions

- **Contaminated proposers.** Language models know the published numbers. The prequential order and holdout are
  blind only to parameters, not to model shape. Sealed predictions are slow. There is no fast, fully honest test.
- **The holdout is weak.** Most independent probes are ≲ 2.7σ individually. If the holdout cannot separate
  survivors, the claim-grade bar rests on the prequential order alone. Open: is release date the right order, and
  who audits the scope author's choice of blocks? That choice is gameable by us, not by candidates.
- **Compressed summaries off-baseline.** T1 inputs are conditioned on ΛCDM-like models. The conditioning gate is
  conservative, so many early-Universe candidates will sit at `incomplete` until K5. That is honest but may leave
  the most interesting class unadjudicated for a long time.
- **Prices are conventions.** One parameter = one dropped assumption = one literal is arbitrary. Mitigation: report
  Pareto fronts, keep prices in the locked scope, and show sensitivity to them in every packet.
- **Search scaling.** Certified conflict for 4+ nonlinear parameters is out of reach in exact arithmetic today.
  If validated float LA does not bring a 10²–10³ speed-up, no-go certificates stay limited to affine families and
  ≤ 3 parameters, and more verdicts will be `no_witness` than anyone likes.
- **Quarantined bridges are unverified physics.** A candidate bridge says what a theory predicts; nothing checks
  that the stated mechanism produces it. Human review is the only gate, and it is the bottleneck.
- **Worst-case prequential scoring may be too harsh.** Scoring at the worst point of a confidence box could deny
  credit to a genuinely predictive theory with one weakly constrained parameter. S0(c) will show whether a planted
  true theory clears the bar; if not, replace the worst case with certified quadrature over the box for ≤ 2
  parameters.
- **Nothing may survive.** Then the output is the certified census and the list of what each fix must give up,
  which is the flagship's stated claim anyway.
- **Interfaces are a large design surface.** Consequence closure depends on std theories being factored into the
  right members (`SoundHorizon`, `BackgroundExpansion`). Getting that factoring wrong either blocks legitimate
  candidates or lets partial edits through. Open: how few interfaces suffice for S1?
- **Gaussianity.** Every score assumes the Gaussian likelihood is right (`stat.gaussian_compressed`). TDCOSMO, GW
  and EDE posteriors are not Gaussian; those blocks should enter as bounds or stay `open` until a better form
  exists.
