# Opus: capability plan (skeptical referee and scope guardian)

**Thesis.** Plumb should be a **decision-and-certificate engine**, not an estimator. Its job is to answer "is there any
θ in this declared box for which all these observations fit within a frozen budget, and if not, what is the smallest
set of inputs and assumptions that has to give?" It should never answer "what is H0?". Today's `main` already contains
the right primitive (`consistency_graph`: a certified ∃θ∈box decision with a minimal conflict core). Everything else
on the critical path is plumbing around it. The swarm is only worth running once the scope contains the
**counter-constraints** that kill each class of resolution, and once the verdict separates **explanation** from
**accommodation**. Without those two gates a swarm will mass-produce relabelled hitting sets that look like
discoveries.

---

## 1. Decisions

| # | Decision | Position | Conf. | One-line rationale |
|---|---|---|---|---|
| D1 | Scope of inference | **(a) + (b) + a narrow (c)**: check published summaries; certify externally proposed fits (GLS q̂, Σ_q); natively only the *decision* ∃θ∈box: χ²≤B (affine: convex dual bound; ≤4 nonlinear params: interval B&B) plus a two-sided χ²_min enclosure. **Never (d).** | high | A pass/conflict certificate is checkable and auditable. An estimate-of-record (posterior, evidence) is neither, and the community already has Cobaya/MontePython/BBC for that. Fitting is overextension **if and only if** Plumb becomes the estimator. As a *verifier of fits* it is not. |
| D2 | Structural vs numerical weight | **Structure prunes and explains; numbers decide.** Run structural claims first, as a cheap filter (scaling degeneracies, identifiability, invariance of r_d under late-time E(z), hitting-set size bounds). Every headline must still be anchored to one real-data certified number. | high | Referees will call M_B-vs-r_d structure "Bernal+16 / Aylor+19 / Knox–Millea 20; we knew". What is new is the certificate on pinned data plus exhaustive cores. Structure alone gets dismissed; numbers alone are "another whisker plot". |
| D3 | What a stacked result carries | **Gaussian compression only:** mean + covariance + *named* shared-nuisance loadings + bounded-systematic responses + ledger + `conditioned on` requirements + `valid when` domain + an explicit `stat.gaussian_compression` assumption. No posterior samples, no KDEs, no likelihood handles. Non-Gaussian upstreams are either encoded as a bounded envelope or refused. | high | Posterior samples smuggle priors and projection effects (the EDE profile-vs-Bayes split, research/04 §3.2(6)). A "likelihood handle" means running external code in the trusted path. When compression is not good enough, **reopen the upstream data vector** (tier-up) instead of passing richer objects. |
| D3' | fix / free / pin / profile / marginalise | Gaussian nuisance → analytic marginalisation (exists). `bounded` → ∃ over the box for Compared, ∀ for Conflict (exists). `free` → `at p in [a,b]` (exists). `fix` → `at p := v`, which becomes a **load-bearing premise** listed in every Conflict ledger. `pin M_B from X` → add inference X as one more observable in the joint compare (sugar only). `profile` → only as budget bisection giving a χ²_min enclosure. No marginalisation over free params (that needs a prior, which is Bayesian). | high | Each of these is already a kernel operation, or one desugaring away. Profile curves and marginal posteriors are estimator outputs. |
| D4 | Joint vs sequential | Sequential stacking is legitimate **iff** (i) the consumer grants every `conditioned on` requirement of the stacked inference; (ii) the data-leaf aliasing and circular-calibration gates pass; (iii) the consumer's predictions stay inside the upstream `valid when` domain; (iv) the consumer is affine-Gaussian in the stacked quantity, or inside a declared linearisation domain. Otherwise it is joint at a lower tier. Plumb already detects (i)–(iii), as `Blocked(IncompatibleConditioning)`, `UnknownDatasetDependence`, `CircularCalibration` and `DomainViolation`. | high | The SH0ES y vector has q0 = −0.55 baked in, DESI ratios are template-conditioned, and Planck r_d is ΛCDM-conditioned. The conditioning gate is exactly the "sequential is invalid here" detector. No new mechanism is needed. |
| D5 | Progressive tiers | **T0** published scalars (M_B, a_B, h·r_d, Ω_m, r_d, ω_b(BBN), probe H0s, H0DN Table 4). **T1** compressed but *less model-conditioned* vectors: DESI DR2 13-row D_M/r_d, D_H/r_d; Lemos–Lewis (θ*, ω_b, ω_c) early-ΛCDM; BBN D/H with rate choice as `bounded`; binned uncalibrated SN shape; per-host SH0ES/CCHP distance tables. **T1.5** an external Boltzmann backend (CLASS/CAMB, versioned, bounded code-discrepancy) that emits r_s(z*), r_d, D_M(z*) for early-universe candidates. **T2** public data vectors: R22 y, L, C; Pantheon+ 1701 rows; H0DN FITS. **T3** photometry, BBC sims, full CMB likelihoods: **out of scope**, consumed as named upstream assumptions only. **Promotion = the conditioning gate:** a candidate blocked on an observation's conditioning must face that observation at the next tier down. It is never excused from it. | high | Tiers are not a new mechanism. They are the depth at which the conditioning graph is opened. A candidate cannot "pass" by being blocked. |
| D6 | Performance | Measured today (§2.3): a 4-observable, 3-parameter T0 audit takes 1.7 s when feasible, 13 s for a conflict and 82 s for a conflict near the budget edge. The 13-row DESI vector with 2 free params takes 53 s to find a feasible witness and 180 s to certify a conflict. Targets: T0 screen ≤0.1 s and certify ≤30 s; T1 screen ≤1 s and certify ≤10 min; T2 certify ≤1 h per candidate *family* (cached). How: an **untrusted f64 screener** that discards ~99% of swarm candidates (each marked "screened, uncertified"); validated-float LDLᵀ for n>100; cache covariance factorisations and forward runs by content hash (the scope's covariance factor is shared by all candidates); parallelism across candidates, not inside the kernel. Relative-tolerance quadrature. | med | Certifying every swarm candidate exactly is 10³–10⁵× too slow, and pointless for junk. Certify survivors and winners only: a wrong discard costs little, but a wrong certified winner costs all credibility. |
| D7 | Swarm interface and verdicts | Submission = one `.plumb` module (theory + bridges onto scope observables + declared param boxes + an implicit assumption diff via `grants`), against a hash-frozen scope. No new data, no std shadowing, no new data-side assumptions. Verdicts: **Contradicted** (certified core) / **Uncovered** (blocked on conditioning at the current tier: tier-up required) / **NotContradicted@T** (every scope observation covered and every pre-registered *partition tension* Δχ² ≤ threshold) / **Explains@T** (NotContradicted, plus Δχ²_min vs baseline beating a swarm-wide multiple-testing threshold, **plus predictive surplus**: its new parameters must be constrained by an observation outside the conflict core, and must predict the hidden holdout). Otherwise it is classified **Accommodation**. | high | An absolute χ² budget is diluted by many well-fit rows, and Δχ² alone rewards relabelling: the ~23 χ² of the R22-vs-Planck tension is handed to *any* 1-parameter knob placed between the two sides, which already beats Bonferroni at N=10⁴ (χ²₁ quantile at 5×10⁻⁶ ≈ 20.8). |
| D8 | Do-not-build | §3.7: MCMC/nested sampling/evidences; a general optimiser in the kernel; a Boltzmann solver; SALT/BBC/light-curve fitting; photometry; hierarchical BHMs; emulators in the trusted path; posterior samples as a result type; free-function E(z) candidates; plausibility ranking; "% verified"; theory generation inside Plumb; reimplementing Planck/ACT likelihoods. | high | Each one is either an estimator, untrusted numerics, or a mature external ecosystem (AGENTS.md rule 8). |
| D9 | Hitting sets over what? | Over **declared assumptions**, computed from cores over observable groups and theory variants. Enumerate *all* minimal cores (MARCO-style over a universe of ≤20) at both the 3σ and 5σ budgets. Today's deletion filter returns one core. | high | Claim 2 ("no single indicator in every core") is a statement about *all* cores. One core cannot certify it. |
| D10 | When does the swarm start? | Only after (i) the M_B–r_d golden result and the R22 certificate exist, and (ii) the scope passes a **counter-constraint coverage gate**: every resolution class in research/04 §4 has at least one scope observation encoding its named counter-constraint. | high | At T0 every resolution class survives, because the observations that kill them (JWST crowding tests, SN Hubble-flow uniformity, damping tail, N_eff, S8) are not in the scope. A T0 swarm is a junk generator. |

---

## 2. Current state (verified on `f34b552`, built from `git archive` into my temp dir)

### 2.1 What `main` already supports

- **Certified box decision + conflict core: `consistency_graph`** (`src/evaluate/consistency.rs`, cc59863 + f34b552).
  - `at p in [a, b]` boxes and `at p := v` fixes (`consistency.rs:109-160`).
  - Affine path: coordinate descent with a convex-tangent global lower bound (`minimize`, `:853`). This is a
    dual-certificate-style infeasibility proof.
  - Nonlinear path: interval branch-and-bound, `MAX_BB_NODES = 4096` (`:25`, `solve_nonlinear` `:1133`).
  - Bounded systematics join as box coordinates, giving `SystematicsLimited` when they are the only reason a fit is
    feasible (`:1452-1480`).
  - Conflict core by a deletion filter, with `conflict_core.minimal = proved | unproved` and the core's ledger
    (`conflict_core`, `:1236`). It returns **one** minimal core, not all of them.
  - Refuses `p_value` budgets because the dof change across subsets (`:66-71`). This is correct, but it means there is
    no dof-aware tension metric yet.
  - Heterogeneous roles and units per observable are allowed for this method (`src/syntax/elab.rs:1634`). Research/05
    gap C0 is closed *for this method only*.
- **Lineage and dependence gates** (`src/evaluate/graph.rs`): P0330 cycles over imports, defs, `derived from`, `after`
  (`check_cycles`, `:435`); data-leaf aliasing (`:935`); circular calibration (`:959`). Both gates are wired into
  `consistency_graph` (`consistency.rs:1356-1361`).
- **Affine observable stacking** (23f3ec7): `value obs_a - obs_b` propagates noise, shared nuisances and bounded
  responses exactly, and refuses nonlinear maps of noisy inputs. Shared symbols pool by canonical `module::name`,
  including through import aliases.
- **Workspace imports work:** `import ladder.summaries` from a sibling file resolved with `--std` (verified). There
  is a `plumb lock [--check]` CLI and a real `std/` with `std/lock.json`.
- **Conditioning gate:** `conditioned on … requires` against theory `grants` (DESI example; verified that
  `desi_without_cdm` blocks).

### 2.2 Still missing (re-verified)

- **No emitted inferences.** `emitted_artifacts` is always empty (`src/check.rs:94`). Fitted values cannot flow
  downstream; only a *data-side* affine stack can.
- **Exact-rational LDLᵀ only** (`src/evaluate/num.rs:900`). No validated-float kernel. `MAX_EVAL_STEPS = 200_000`
  (`compare.rs:31`), `MAX_BOX_DIMENSIONS = 10` (`compare.rs:28`).
- **No CSV/FITS readers.** Artifacts are JSON-only.
- **Flat namespace.** `compare c` collides with `std.core`'s `convention c` (P0121, verified).
- **No χ²_min report** for a feasible decision. `Compared` reports a witness χ², not the minimum. There is no Δχ² or
  tension obligation, no all-cores enumeration, no assumption-level hitting sets, and no candidate/variant construct.

### 2.3 Experiments I ran (scratch only)

| Experiment | Result |
|---|---|
| **T0 M_B-vs-r_d**: `mb_ladder` (−19.253±0.027), `sn_intercept` a_B (0.71273±0.00176), DESI h·r_d (101.54±0.73), Planck r_d (147.09±0.26); params H0, r_d, M_B in boxes; log10 bridge | budget 9: **Conflict, core = all four, minimality proved** (each triple consistent), 12.7 s. Budget 14: Compared, witness χ² = 12.55, 1.7 s. Budget 12: Conflict, **82 s**. So χ²_min ∈ [12, 12.55] at 1 dof (≈3.5σ). README Claim 1 at T0 works **today**. |
| Same file, theory without `ontology.lcdm_early` ("EDE-like") | The whole compare is `Blocked(IncompatibleConditioning)` on `rd_early`. Correct, and it is exactly the tier-up trigger. But the kernel blocks the *whole* audit instead of reporting "rd_early uncovered; the rest feasible". |
| DESI DR2 13-row vector, H0 and Ω_m in boxes, r_d fixed, quadrature bridge | budget 20: Compared, 53 s, witness χ² ≈ 18.7 (not the minimum). Budget 8: certified Conflict, 180 s. |
| Uncommitted `std/cosmology/hubble_ladder.plumb` (another agent's in-progress work) | Its `desi_shoes_rd_honest` gets `Compared` from an **absolute χ² ≤ 25 over 15 observations**, which hides a ~1-dof SH0ES-vs-r_d tension behind 13 well-fit BAO rows. This is the dilution trap of D7, already appearing in practice. |

### 2.4 Corrections to research/05 (written at 81150ea)

- R1 multi-file workspace: now **present** (the flat namespace remains). R14 circularity/aliasing: **present** (data-leaf
  level; per-SN row identity still missing). R17 cores: **partial** (one MUS over observables, not over assumptions).
- R6 fitting/profiling: **partial**. Box ∃-decision exists; χ²_min reporting and emitted fits do not.
- §1.9-A heterogeneous joint compare: fixed for `consistency_graph` only. `gaussian_ldlt`/`bounded_gaussian` still
  require matching roles.
- §1.9-E directional tension: still directional. `consistency_graph` avoids it by putting both sides under one theory
  that must grant both sides' conditioning, which is the right symmetric semantics.
- R11 quadrature, R12 large artifacts, R13 exact-kernel scale and R4 emitted inferences: **unchanged** (still missing).

---

## 3. Design (referee's view)

### 3.1 Fitting is a decision, not an estimate

The only "fitter" Plumb owns is a three-valued decision with certificates:

- **Compared**: a rational witness θ* and δ* with χ²(θ*, δ*) ≤ B. Anyone can replay it.
- **Conflict**: a certified lower bound min χ² > B over the box (convex dual bound if affine, B&B if nonlinear), plus
  a minimal core.
- **Unresolved**: the search budget ran out. This is never a pass.

Two additions turn this into everything the flagship needs, with no estimator:

1. **χ²_min enclosure** [lo, hi]: bisect on B until lo and hi are within ε. ε is recorded in the receipt and stated in
   χ² units, so it is not a hidden tolerance.
2. **Certified external fits** for T2 GLS (R22: 3492×47). The external solver proposes q̂ and Σ_q. The kernel checks
   ‖Lᵀ C⁻¹(y − L q̂)‖ in σ_q units and Σ_q·(Lᵀ C⁻¹ L) ≈ I inside validated float enclosures. This is
   research/05 C1, unchanged, and it is the **one** place Plumb touches a "fit result". It is emitted as a Gaussian
   compression (D3).

What I explicitly reject: profile-likelihood curves, marginal posteriors, credible intervals, evidences and "best-fit
H0" headlines produced by Plumb. If someone wants H0 = 73.04 ± 1.04, it comes out of the certified GLS as a
*by-product* of the emitted compression. It is never the claim.

### 3.2 What convinces, and what gets dismissed

| Audience | Convinced by | Dismisses instantly |
|---|---|---|
| **SH0ES** | R22 re-derived from *their* y, L, C bytes, reproducing 73.04 ± 1.04 with the normal equations certified. Mechanical refusals of the standard misuses: an H0 prior instead of M_B (research/04 §3.2(1)); a w0wa bridge on y with q0 baked in → Blocked. "No single ladder indicator is in every core" computed over *all* cores of H0DN. | Summary-level "4.8σ" (they know it). Any hitting set that leans on crowding without encoding the JWST counter-test (2401.04773, NGC 3447). Bounded boxes whose widths are author judgement. |
| **CCHP** | A neutral certificate on the *sample-selection* question: SH0ES vs CCHP evaluated on the common-host subset with per-host tables, TRGB edge detector as `bounded`, and N4258 shared as a pooled nuisance. Either "consistent at every vertex on common hosts" or "the gap is in non-common hosts". | Anything calibrated only on SH0ES hosts. Quadrature-added sys (they would be right). CosmoVerse spread ignored. |
| **Planck/DESI** | The M_B formulation; DESI+BBN (CMB-free) handled as its own route; P-ACT-LB + DESI double counting refused mechanically; "late-time-only fixes are size-2 hitting sets" certified in a cosmographic family; θ* rounding traps declared. | Compressed CMB used to adjudicate EDE/N_eff/m_e (damping tail, polarisation and S8 are where those die). Gaussian treatment of the f_EDE posterior. "Not contradicted" from a scope without the full CMB. |

The common denominator is that **refusals earn trust faster than passes do.** The first deliverable should show Plumb
*blocking* three well-known misuses as much as it shows the conflict.

### 3.3 Minimum capability set (MCS) for a credible golden result

Golden result G1 (the fastest credible result, in weeks): *"At T1 (DESI DR2 13-row BAO, BBN ω_b with the nuclear-rate
choice bounded, Lemos–Lewis θ*, R22 M_B and a_B), {ladder M_B, SN intercept, BAO, early r_d} is jointly
inconsistent at the frozen 3σ and 5σ budgets. Every triple is consistent, and every minimal core contains a calibration
of M_B and a calibration of r_d. BAO is invariant under (H0, r_d)→(sH0, r_d/s), and the SN intercept is invariant under
(H0, M_B)→(sH0, M_B + 5 log10 s)."* I ran most of this at T0 today.

| MCS | Capability | Why it is in the minimum |
|---|---|---|
| 1 | **Namespaced imports** (`ladder::mb` vs `std::core::c`) | P0121 collisions will bite every flagship module. |
| 2 | **χ²_min enclosure + partition tension Δχ²** (`report delta_chi2` over a declared partition A, B: χ²_min(A∪B) − χ²_min(A) − χ²_min(B), with dof = the rank change) | Kills dilution (§2.3). This is a dof-honest metric without p-values of subsets. It is the Q_DMAP of research/04 §3.2(5), certified. |
| 3 | **All minimal cores + assumption hitting sets** over declared variants | Claims 1, 2 and 4 are universally quantified over cores. |
| 4 | **Relative-tolerance quadrature** (num.rs ~808, claims.rs ~744) | r_d computed instead of imported (305 s → <1 s per research/05 H). |
| 5 | **Per-observable coverage report**: a block on one observable marks it `Uncovered` and continues on the rest | Needed both for tier-up semantics and for the swarm. |
| 6 | **Frozen scope with pre-registered budgets, partitions, holdout list and hash** | Look-elsewhere control (research/04 §3.2(10)). |

Then G2 (SH0ES credibility) adds MCS 7–9: FITS/CSV numeric readers, a validated-float LDLᵀ, and a certified GLS plus
emitted inference. That is research/05 B1, B3, C1 and C2, which I endorse unchanged. **Nothing else is in the
minimum.** In particular, PremiseGraph polarity (prior sweep pillar 2) is mostly already implied by the ledger plus
D3', and `interface`/`reduction` (pillar 1) can wait until after the swarm opens.

### 3.4 Tiers = depth of the conditioning graph (sketch)

```plumb
-- T0: early r_d as a ΛCDM-conditioned summary.
inference rd_planck : Scalar[cmb.r_d, Mpc]
  value 147.09 Mpc
  noise gaussian(sigma := 0.26 Mpc) assuming stat.gaussian_summaries
  conditioned on planck_lcdm requires ontology.lcdm_early

-- T1: the less-conditioned inputs that r_d was computed from. A candidate that drops ontology.lcdm_early
-- faces these instead, through its own bridge (T1.5 backend when it needs r_s(z*)).
inference cmb_early : Vector[lemos_lewis_axes, Dimensionless]   -- (100 theta_star, omega_b, omega_c)
  value ll23["value"]
  noise gaussian(cov := ll23_cov) assuming stat.gaussian_compression
  conditioned on early_lcdm_marg requires regime.lensing_isw_marginalised
  supersedes_for rd_planck when not ontology.lcdm_early       -- proposed: declares the tier-down route
```

**Promotion rule.** Candidate C moves from tier T to T+1 (deeper data) iff:

1. no scope observation at T certifies Contradicted;
2. every observation that is `Uncovered` at T has a declared `supersedes_for` route;
3. C's parameter boxes are re-declared, not narrowed to its T best fit (no tuning carried across tiers).

A certified Contradicted at any tier is final for that box. Widening the box means a new candidate, and it counts
against the multiple-testing budget.

### 3.5 Verdict semantics that survive a referee

- **Not contradicted@T.** Every observation in the frozen scope S is covered (none `Uncovered`). There is ∃θ in the
  declared box with the global budget met. **And** for every pre-registered partition (ladder | early;
  calibrators | Hubble-flow; CMB | BAO+BBN; each independent probe | rest), Δχ² ≤ the threshold at that partition's
  dof. The partition list is part of the scope hash.
- **Explains@T.** Not contradicted, and:
  - (a) Δχ²_min(baseline − C) ≥ q_{k}(α/N), where k is the candidate's extra parameter count and N is the swarm's
    *cumulative* candidate count in this scope. Examples: k=1, N=10⁴ → 20.8; k=2 → 24.4.
  - (b) **Predictive surplus.** Every new parameter is identifiable *after deleting the observations of the baseline's
    conflict core*. That is a structural check on the bridge dependency graph plus the Jacobian rank by interval
    arithmetic.
  - (c) Its frozen fit predicts the **holdout** observations within budget.
- **Accommodation.** A candidate that fails (b) is a reparametrisation of a hitting set. It is reported with the
  hitting set it relabels, e.g. "M_B step at z≈0.01 ≡ drop {calibrator ≡ Hubble-flow population}". This is the most
  important anti-junk rule. Without it, every free knob placed between ladder and CMB "explains" ~20–50 χ².
- **Parameter counting** includes discrete choices: each `variant` branch tried costs one unit of N. Free functions
  (spline E(z) with m knots) count as m parameters. Unbounded or functional parameters are refused (`NonIdentifiable`).
- **Holdout** is hidden from swarm agents. Candidates: TDCOSMO-2026, SPT-3G D1, DES-Dovekie, JWST-only CCHP, plus
  temporal holdouts (anything published after the scope freeze, e.g. a Gaia DR4 anchor revision).

### 3.6 What a swarm will realistically find

- **In the first hours, at any tier, it rediscovers the known four-way map** (research/04 §4):
  - shrink r_d by ~4% (EDE, ΔN_eff, m_e, PMF);
  - shift M_B by 0.14–0.19 mag (crowding, metallicity, SN population, anchors, statistical model);
  - late-time H(z) **together with** SN cross-calibration (size 2);
  - a local void as a ladder-side flow effect.

  This is useful only as a *certified catalogue* ("H0 Olympics with certificates and ledgers"), and that is a fair
  publishable output.
- **At T0 everything survives.** The killing observations are absent: JWST crowding/NGC 3447 for L-a; anchor
  agreement for L-c; SN Hubble-flow uniformity (no step) for L-h and L-l; damping tail, N_eff, polarisation and S8 for
  E-a to E-d; DESI w0wa direction for T-a. Hence D10's coverage gate. Several of these (damping tail, S8) are
  **T3-only**. For early-universe classes the honest ceiling is therefore "NotContradicted@T1.5, Uncovered against the
  full CMB". That is where the profile-vs-Bayesian EDE fight lives (2505.08051 vs 2508.09025), and **a swarm cannot
  settle it with Plumb**.
- **The junk taxonomy to expect at scale:**
  1. knobs placed exactly in the data gap (an M_B transition at z<0.01, G_eff steps);
  2. free-function E(z) that fits by construction;
  3. combinations of three sub-threshold effects (a little EDE + a small M_B systematic + w0wa) tuned to the budget
     edge;
  4. candidates exploiting summary-level compression (non-Gaussian tails) or the absolute-budget dilution;
  5. "independent" probes that share nodes (FRB ↔ ω_b, TDCOSMO ↔ the SN sample).

  The gates cover them: (1) and (2) by predictive surplus and parameter counting; (3) by multiple testing plus a
  χ²_min enclosure (edge-tuned candidates land in `Unresolved`, which never passes); (4) by partition Δχ² and
  the compression assumption in the ledger; (5) by the aliasing gate (exists).
- **The plausible genuinely new outputs:**
  - the minimal "systematics-conspiracy number" over independent probes (research/04 §5.3);
  - the H0DN all-cores result;
  - a neutral SH0ES-vs-CCHP sample-selection certificate;
  - a list of **coverage gaps**: resolution classes that no public, Plumb-ingestible observation can currently kill.

  New *physics* has low probability. Say so up front.

### 3.7 Do-not-build list, and how overreach fails

**Do not build:**

1. MCMC, nested sampling, HMC, Bayesian evidence or suspiciousness inside Plumb.
2. A general nonlinear optimiser in the trusted kernel. B&B stays capped at ≤4 nonlinear params, and anything larger
   goes through an external proposer plus a certificate.
3. A Boltzmann or recombination solver, or HyRec/CosmoRec ports. Use CLASS/CAMB behind a versioned backend with a
   bounded code-discrepancy.
4. SALT2/SALT3 fitting, BBC bias corrections, light-curve or photometry pipelines, Cepheid crowding.
5. Hierarchical Bayesian models (BayeSN, UNITY-style) or selection-function simulation.
6. Neural or GP emulators in the trusted path.
7. Posterior samples, KDEs or arbitrary likelihood callbacks as stacked-result types.
8. Reimplementations of Planck/ACT/SPT likelihoods.
9. Theory *generation* inside Plumb. The swarm lives outside, and Plumb never sees prompts.
10. Plausibility ranking of hitting sets, "% verified" scores, or leaderboards that rank candidates on Δχ² alone.
11. Free-function or non-parametric E(z) / M_B(z) candidates.
12. Automatic data download in the kernel or runner (fetch scripts stay in plumb-hubble).
13. Per-SN row identity *before* T2 needs it.
14. `interface`/`reduction` hypergraph discovery before the swarm has run once on hand-written candidates.

**How overreach fails:**

- **Becoming a worse Cobaya.** Plumb's results will be compared to mature pipelines and lose on speed, features and
  trust. The differentiator (certificates, ledgers) disappears into "another inference code".
- **The certified-junk problem.** Rigorous certificates on inputs that silently embed ΛCDM or SH0ES choices give
  false authority. The ledger has to be the headline, not the number.
- **Kernel bloat breaks auditability.** Today it is ~27k lines of Rust. Every estimator added makes "tiny trusted
  kernel" false.
- **The swarm becomes the product.** It publishes accommodations as explanations and burns credibility on the first
  referee.
- **Tolerance drift.** Unresolved verdicts near budget edges (82 s at χ² 12 vs 12.55) tempt people to loosen ε or
  budgets. AGENTS.md rule 4 forbids it, so the receipt must show ε.

---

## 4. Roadmap (one claim per PR, triad fixtures each)

**R0. Hygiene (2–3 PRs).**
- Namespaced imports (MCS1).
- A per-observable `Uncovered` coverage in `consistency_graph` instead of a whole-compare block (MCS5).
- Relative quadrature tolerance (MCS4).

**R1. First real result: G1 at T0, then T1 (4–5 PRs).**
- `plumb-hubble/ladder/summaries/*.plumb` (T0 M_B, a_B, h·r_d, r_d, ω_b) plus the scaling claims. The receipt
  reproduces my §2.3 run with a frozen scope.
- The χ²_min enclosure plus partition Δχ² (MCS2). Fixtures: pass (consistent triple), conflict (all four), refusal (a
  partition that doesn't cover the observables).
- All-cores enumeration plus assumption hitting sets (MCS3).
- T1 swap-ins: DESI 13-row vector, Lemos–Lewis θ*/ω_b/ω_c with r_d by certified quadrature, BBN D/H with the rate
  choice `bounded`.
- **G1 golden receipt.** This is the first publishable artefact. Expect ~3–4 weeks at today's pace.

**R2. SH0ES credibility: G2 (5 PRs).**
- FITS/CSV numeric readers, then validated-float LDLᵀ, then certified GLS, then emitted inference.
- R22 y = Lq reproduced from bytes; `h0_ladder`/`mb_ladder` emitted with a ledger.
- Refusal fixtures: w0wa on y with q0 baked in, an H0 prior instead of M_B, the Nov-2021 vs later y versions mixed.

**R3. Structural headline: G3 (3 PRs).**
- "Late-time-only fixes are size-2 hitting sets" in a cosmographic family.
- H0DN Table 4 all-cores: "no single indicator in every core".
- Bounded-box SH0ES-vs-CMB at every vertex.

**R4. Swarm readiness (4 PRs). The swarm becomes useful here, and not before.**
- Candidate submission check: no new data, no shadowing, boxes declared, parameter count.
- Predictive-surplus/identifiability check (Accommodation classifier).
- Holdout mechanism plus swarm-wide N counter in the scope receipt chain.
- Untrusted f64 screener plus a content-hash cache.
- Counter-constraint coverage gate (D10) over research/04 §4. Classes without coverage are reported, not hidden.

**R5. First swarm round.**
- ~50 hand-seeded plus agent-generated candidates across the four classes, at T1/T1.5.
- Deliverable: a certified catalogue with Contradicted, Uncovered, NotContradicted, Explains and Accommodation
  buckets, and coverage gaps.
- Only then consider T2 joint refits (Pantheon+ shape, H0DN FITS) for the survivors.

**R6 (optional, gated on R5 survivors).** The T1.5 Boltzmann backend for early-universe candidates, and the SH0ES-vs-
CCHP common-host certificate.

---

## 5. Risks and open questions

- **Certification cost near budget edges.** 82 s for a 4-observable toy at χ²_min ≈ B. DESI 13 rows with 2 params
  takes 53 s to find a feasible witness and 180 s to certify a conflict.
  Exact-rational growth in `minimize` and B&B is the cause. The validated-float kernel matters for T1, not only T2.
  Open: is the convex-tangent bound tight enough for T1 nonlinear bridges, or do we need first-order Taylor-model
  enclosures (Jet6 exists)?
- **Who chooses partitions and thresholds?** They are scope-level, frozen before the swarm, and owned by the human
  cosmologist. A wrong partition list is a hidden look-elsewhere choice.
- **Predictive surplus can be too strict.** Some real physics (EDE) is primarily constrained by the CMB, which is
  partly outside the core. The surplus criterion needs "constrained by any non-core observation", not "by an
  independent probe". This is still being calibrated.
- **Compression honesty at T0/T1.** Non-Gaussian upstreams (TDCOSMO, GW sirens, EDE posteriors) need a bounded-envelope
  encoding convention. Otherwise refuse them. Open: who signs off on envelope widths (must cite published tables)?
- **Backend trust (T1.5).** A CLASS/CAMB output is an `inference` conditioned on code version and precision settings.
  The code-discrepancy bound needs a published cross-code comparison, or it is just author judgement.
- **Concurrent std work.** The uncommitted `std/cosmology/hubble_ladder.plumb` already encodes an absolute-budget
  "honest" Compared. Land MCS2 (partition Δχ²) before that pattern spreads into std, or it becomes the default
  idiom.
- **Expectation management.** The likely scientific yield is a certified map plus coverage gaps, not a resolution of
  the tension. The README's "Plumb can't say which assumption nature violates" line is the correct headline posture.
  Keep it.
