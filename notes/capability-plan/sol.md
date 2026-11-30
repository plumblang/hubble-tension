# Sol | Inference semantics for the Hubble flagship

## 1. Decisions

| Decision | Position | Confidence | Rationale |
| --- | --- | --- | --- |
| D1. Scope of inference | Use (a) for screening, make (b) the main path, keep (c) for affine Gaussian elimination and small certified profiles, and run (d) through external backends. | High | Fitting is necessary to distinguish a bad parameter choice from a bad model. Certifying a fit is within Plumb's remit. |
| D2. Structure vs fit | Prove symmetries, rank, domain and bounds first. Fit identifiable combinations and check joint compatibility on the remaining domain. | High | More optimizer iterations cannot break a symmetry or repair circular calibration. |
| D3. Passing parameters | Export a typed likelihood factor over retained coordinates with its premises and dependence. Allow exact quadratic compression, certified local surrogates and versioned likelihood handles. Distinguish profile, posterior and witness outputs. | High | A point and covariance encode a likelihood only under specific sampling and compression assumptions. |
| D4. Joint vs sequential | Use one joint model by default. Allow sequential elimination when factor ownership, conditional dependence and the retained interface establish equivalence for the requested statistic. | High | Disjoint catalogs can still share calibrations, nuisance parameters and prior information. |
| D5. Fidelity | T0 published summaries, T1 validated compressed factors, T2 released data-vector likelihoods, T3 mechanism-specific upstream reanalysis. Promote by validity, coverage and decision margin. | High | A candidate that changes the reduction must be tested on a product that can see that change. |
| D6. Performance | Target warm p95 T0 ≤100 ms, T1 ≤2 s, T2 ≤60 s for the supported release-level audit, and T3 ≤8 h per predeclared backend job. Measure setup and coverage separately. | Med | Content-addressed reuse, validated float linear algebra and reduced parameter spaces make the first two tiers viable for thousands of candidates. |
| D7. Swarm and verdicts | Submit a candidate module and optional numerical evidence to an assessor-owned scope. Return evidence strength, scope coverage and a calibrated or explicitly exploratory comparison. | High | A shared witness answers compatibility. Improvement requires a common likelihood or predictive test and a search-aware decision rule. |
| D8. Build boundary | Keep general optimizers, samplers, Boltzmann and survey pipelines, mutable semantic stores and unrestricted candidate executables outside the kernel. | High | The kernel should check explicit evidence and compose reviewed factors. |

## 2. Current state

I built and tested committed `main` at `f34b552` from a snapshot in a temporary directory. While the tests ran,
`main` advanced to `d781ffe`, which promoted the astronomy and cosmology standard-library modules. The
evaluator and fitting gaps below apply to both commits. The Hubble checkout's `ladder/` and `data/` contained
placeholders when inspected.

| Topic | Correction to research/05 and the earlier sweep |
| --- | --- |
| Workspace and pins | R1–R3 are substantially implemented. The CLI loads workspace imports and `from` artifacts through the loader, checks workspace and std lockfiles, and receipts use the loaded input and std digests. Selective imports and canonical symbol origins exist. A FITS or CSV reader is a separate gap. [Runner](/home/szymon/Projects/plumb/src/runner/mod.rs:83), [loader](/home/szymon/Projects/plumb/src/loader/mod.rs:390), [resolver](/home/szymon/Projects/plumb/src/syntax/resolve.rs:41). |
| Standard library and numerics | `std` is real and locked. `E_flat` and `I_flat` are `.plumb` definitions. K, year, arcsec and mas exist. Fixed/interval bindings and a parameter-box evaluation path exist. General survey artifact readers, scalable validated floating-point solves and precision control for the sound-horizon integral remain gaps. [Core conventions](/home/szymon/Projects/plumb/std/core.plumb:7), [cosmology](/home/szymon/Projects/plumb/std/cosmology.plumb:4), [units](/home/szymon/Projects/plumb/src/domain/units.rs:138), [LDLᵀ](/home/szymon/Projects/plumb/src/evaluate/num.rs:900), [quadrature](/home/szymon/Projects/plumb/src/evaluate/claims.rs:738). |
| Heterogeneous joint feasibility | R5–R6 are partly implemented. `consistency_graph` has one bridge per observed role, fixed values and finite search intervals, a native affine box search with convex tangent lower bounds, and interval branch-and-bound for nonlinear predictions. It can stop at the first passing witness. It requires an absolute `chi2` budget and does not deliver a calibrated fit test, an optimum or a reusable fit covariance. The ordinary `gaussian_ldlt` example's `at` check remains pointwise. [Bridge resolution](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:173), [role gate](/home/szymon/Projects/plumb/src/syntax/elab.rs:1633), [budget](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:63), [affine solver](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:853), [nonlinear solver](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:1133). |
| Stacking and bias | R4/R7 are partly implemented. Exact affine functions of observables propagate upstream noise loadings, shared Gaussian columns and bounded responses. Canonical shared keys pool within a joint comparison. The graph and `after` carry dependencies and ledger, while `emitted_artifacts` remains empty. A `witness.theta` measure cannot be imported as a fitted parameter or likelihood. [Affine propagation](/home/szymon/Projects/plumb/src/evaluate/compare.rs:2662), [joint assembly](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:309), [receipt body](/home/szymon/Projects/plumb/src/check.rs:85). |
| Lineage and conditioning | R14 is partly implemented. Structural cycle checks and shared literal/table-leaf alias and circular-calibration gates are wired in. Leaf identity uses artifact digest and column or literal origin. It misses physical overlap under different bytes, columns or release IDs. Joint assembly uses block-diagonal residual noise plus declared shared terms. Distinct leaves still need a scientific justification for factorization. `valid when` is checked over the graph's parameter box, and the ordinary compare's directional grants gate and truncation refusal still matter. [Cycles](/home/szymon/Projects/plumb/src/evaluate/graph.rs:435), [leaf identity](/home/szymon/Projects/plumb/src/evaluate/graph.rs:602), [gates](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:1349), [conditioning](/home/szymon/Projects/plumb/src/evaluate/compare.rs:2079), [selection](/home/szymon/Projects/plumb/src/evaluate/compare.rs:2315). |
| Tension and cores | R16 remains open for symmetric, dependent or non-Gaussian results with a calibrated sampling interpretation. R17 is partly implemented. The checker shrinks one conflicting subset of observation groups at fixed budget, recording whether each deletion is feasible. It does not enumerate all cores or certify assumption repairs. Candidate fixes that replace likelihoods or change thresholds can invalidate monotonicity. [Core shrink](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:1236), [verdicts](/home/szymon/Projects/plumb/src/evaluate/consistency.rs:1426). |

**New in `d781ffe`.** The standard library now includes representative geometric, Cepheid and SN rungs,
the pinned DESI DR2 vector with covariance and the BAO scaling claim, and sound-horizon enclosures at
supplied Planck parameters and drag redshift. The network compares published Planck and SH0ES summaries.
It therefore provides the T0 baseline and several pieces of T2. The R22 matrix re-fit and a fitted
BBN–CMB–BAO factor remain separate milestones. [Local rung](/home/szymon/Projects/plumb/std/astronomy/sne_ia.plumb:29),
[BAO factor](/home/szymon/Projects/plumb/std/cosmology/cmb_bao.plumb:9),
[drag integral](/home/szymon/Projects/plumb/std/cosmology/recombination.plumb:22),
[summary network](/home/szymon/Projects/plumb/std/cosmology/hubble_ladder.plumb:35).

In that network, Planck `H_0` and `r_d` come from the same Table 2 fit. Their distinct literal identities
allow the current checker to include both with zero cross-covariance. I reproduced its two-summary
Planck–SH0ES conflict after removing the Planck `r_d` factor and explicitly assuming Planck–SH0ES residual
independence. That reduced scratch check certified `chi2_min.lo = 322624/13117 ≈ 24.596` against budget 16.
An audit using both Planck quantities needs a joint factor or conditional representation. The separate
DESI–SH0ES–Planck `r_d` comparison returned a witness with `chi2.hi ≈ 23.831` against budget 25.
The DESI standard-library input names the fiducial validity premise without a numeric `valid when`
predicate. The witness establishes budget feasibility under the declared premises.
[Planck summary lineage](/home/szymon/Projects/plumb/std/cosmology/cmb_bao.plumb:19),
[DESI conditioning](/home/szymon/Projects/plumb/std/cosmology/cmb_bao.plumb:13).

**Live scratch results.** `cargo build --locked` and `cargo run --locked --bin plumb -- --help` ran on the snapshot.
A locked two-file workspace loaded local selective imports and `std.statistics`. With observations 0 and 2 and
standard deviations 0.1, `consistency_graph` found a passing witness for one anchor, then certified joint
`chi2_min.lo = 200` on `theta ∈ [−1,3]` against budget 9, with `core.minimal = proved`. Those distinct leaves
were combined without a dependence declaration. Adding an affine copy of the first anchor alongside its source
was blocked as `UnknownDatasetDependence`. Within a single affine result, `(a + 1) − a + b` gave
`chi2 = 900` for a zero prediction, as expected after exact noise cancellation. Referencing `only_a.theta` in
a new inference gave P0120. A scratch copy of the SN example refused its observed truncation.
The DESI example verified free-ruler scaling, passed its conditioned fixed-point comparison at χ² ≈ 11.229,
and blocked use without the fiducial CDM premise. Its threshold result covers that point and the pinned
compressed product. On `f34b552`, fmt, strict Clippy, all 376 tests and catalogue validation passed.
Validation covered 12 std modules and 12 example modules with 47 findings. On `d781ffe`, the build, fmt,
strict Clippy, the five ladder integration tests and validation of all 18 std modules passed.

## 3. Design

### 3.1 Shared assignments and distinct statistical operations

A scope freezes the observation factors, units and roles, selection, dependence, candidate admissibility domain,
estimand and statistical procedure. Each released dataset contributes one likelihood over its actual data and
one account of its exclusions. Each shared physical parameter, calibration quantity and bounded assumption gets
one canonical identity. One model assignment feeds all bridges. A scope may require both a joint discrepancy
budget and block-level diagnostics calibrated under that same fit, so one large dataset cannot conceal a
probe-specific failure. Independent best fits are useful diagnostics and cannot witness a joint pass.

| Operation | Meaning and evidence |
| --- | --- |
| Point evaluation | Evaluate a specified model assignment. A passing value witnesses the declared predicate there. A failing value excludes that assignment. |
| Fit | Find an MLE or explicitly named penalized or MAP optimum over admissible coordinates. Report objective and optimizer bounds, with a rank or identifiability result. Feasibility can stop early. An estimate, profile or model comparison needs its own optimality evidence. |
| Profile | For retained ψ, maximize likelihood over nuisance η at each ψ, or minimize a named deviance. Export an enclosure for the resulting function and its domain. A profile confidence set uses a calibrated likelihood-ratio cutoff. A profile curve carries no probability mass. |
| Marginalize | Integrate likelihood over η with a specified conditional measure. A Gaussian random calibration has a defined distribution. Bayesian inference multiplies by a prior once and normalizes the posterior. State the normalized density, integration error and measure for any evidence calculation. |
| Bound | Keep deterministic shifts δ in their declared set and share them across factors. State whether the claim needs one favorable δ, exclusion for every δ, or feasibility for each δ with θ refitted. Numerical error is an enclosure on the calculation. |

For Gaussian residuals `r = y − f(θ) − Bδ` and `η ~ N(0,S)` with linear response `Aη` and statistical
covariance `C`, integration gives `V = C + ASAᵀ` and `−2 log L = rᵀV⁻¹r + log det V + n log(2π)`.
Minimizing `(r−Aη)ᵀC⁻¹(r−Aη) + ηᵀS⁻¹η` gives the same quadratic term. The profile and marginal
objectives can differ by parameter-dependent normalization, even with Gaussian conditional noise. Profiling an
unconstrained nuisance calls for a projection or Schur complement, with no Gaussian penalty. An empirical
calibration factor may contribute its own data and likelihood rows. A Bayesian prior represents a declared
measure. Both must record their origin, so a calibration packaged as a factor and as a prior is consumed once.

For a profile likelihood ratio, certify both \(Q_{\min}\in[L,U]\) and
\(Q_{\mathrm{prof}}(\psi)\in[L_\psi,U_\psi]\) using the same objective and data.
Their difference lies in \([\max(0,L_\psi-U), U_\psi-L]\). A confidence-set implementation can
classify its interior, exterior and unresolved boundary using that enclosure and the calibrated cutoff.

A frozen deterministic budget `Q ≤ T` over `(θ,δ) ∈ D × B` supports the following verdicts.

- **Feasible** requires a checked admissible witness with certified `Q_hi ≤ T`.
- **Excluded** requires a checked lower bound `inf Q > T` over the entire admissible domain, with tails
  covered when unbounded. Local optimizer failure and incomplete subdivision yield **Unresolved**.
- **Systematics-sensitive** can be established by a passing witness with allowed shifts and a certificate
  that the center (or another declared admissible shift) fails for every θ. A straddling interval alone is
  unresolved. For robustness of agreement, `∀δ ∃θ` and `∃θ ∀δ` answer different questions. Conflict at all
  vertices fails to prove conflict over the box since a convex quadratic may have an interior minimum.
- Missing input, incompatible conditioning, unknown dependence or unsupported likelihood gives **Blocked**.
  **NonIdentifiable** attaches to a requested estimand with a demonstrated symmetry or null direction.
  A model may have a feasible fit and an unidentifiable parameter simultaneously.

A frequentist verdict adds a sampling statement for a frozen test and null, with refitting under that null.
In an interior affine Gaussian model with known covariance and `n` independent whitened directions,
`Q_min ~ χ²_{n−rank(C⁻¹/²X)}` after fitting `X`. Include independently measured calibration rows when they
are modeled as data. For validated positive-semidefinite data, count the retained covariance rank and check
null-space constraints. Count neither redundant columns nor purely Bayesian prior rows as observations. Active
bounds, estimated scatter, learned selection, hierarchical latent effects and flexible templates can invalidate
the simple reference law. Use justified asymptotics or a frozen simulation calibration including masks,
profiling and refits. A composite-null level claim needs uniform calibration or a justified least-favorable bound.
Report calibration and simulation error separately from objective error.

A Bayesian verdict instead reports a posterior quantity, a predeclared posterior predictive discrepancy or a
Bayes factor under named proper priors and a normalized likelihood. Specify which data were used to predict
which. In-sample posterior predictive checks are diagnostics with their own calibration. A posterior interval
and a profile confidence set answer different questions. Divergent EDE profile and posterior results call for
reporting both, checking modes and prior sensitivity, and testing identifiability separately. For truncated or
selected data the likelihood must include the selection normalization and, where modeled, the counts. E.g.,
conditioning on inclusion divides the selected density by its modeled inclusion probability, which can change
with θ and η. A versioned published bias correction needs a validity domain and lineage for its simulations.
[SN systematics and conditioning](/home/szymon/Projects/plumb-hubble/research/02-type-ia-supernovae.md:243),
[EDE and metric discussion](/home/szymon/Projects/plumb-hubble/research/04-independent-probes-and-landscape.md:219).

### 3.2 What crosses a module boundary

A **likelihood factor** is the default composable result. A Bayesian update can also consume a verified
posterior under the sequential rule below. Publish display summaries independently of those interfaces.
Require these fields in `.plumb` and its typed IR. Bulk values and certificates may be pinned numeric artifacts.

| Field | Minimum contract |
| --- | --- |
| Coordinates | Canonical parameter or observable roles, ordered axes, units, parameterization, regime and valid support. Provide transforms and, for densities, their Jacobians. Include shared latent quantities retained for consumers. |
| Operation and evidence | Distinguish likelihood, profile, posterior, predictive distribution, and point/witness. Bind upstream objective, evaluator version, result and numeric evidence to pinned input, IR and receipt digests. Record approximation error, covered region and the operations for which the error bound applies. |
| Likelihood contents | Provide a function or data and normalization for its reconstruction, including additive constants when required for absolute goodness of fit or evidence. Record nuisance treatments, objective offset, covariance or precision, rank, selection and nuisance bounds. |
| Premise footprint | Transitive ontology, calibration and statistical assumptions, fixed values, domains, priors including normalization and coordinate measure, alternative models, compression premises and applicability checks. An existential witness records its coordinates as witness values. Restrictions on the domain are premises for exclusion and inference. |
| Data and covariance lineage | Canonical survey, release, object, host, observation, training/calibration and row IDs where available, with inclusion/supersession relations. Bind the factor to source covariance blocks, response operators or cross-covariance, and record which effects have already been integrated, profiled or built into the release. |

Start with a normalized affine Gaussian factor. For `y = Xq + ε` with fixed SPD `V`, record
`G = XᵀV⁻¹X`, `h = XᵀV⁻¹y`, `c = yᵀV⁻¹y`, axes and `log det V + n log(2π)` as needed.
For fixed deterministic shifts, condition on them or keep them as extra columns with their bounds. This form
preserves likelihood differences and the original residual constant. With full rank it gives the equivalent
`q̂` and `Σq = G⁻¹` for the sampling distribution of the GLS estimator, with the offset and provenance retained.
With deficient rank export the constrained subspace and null directions, plus any identifiable projections.
A downstream prior may identify additional directions only conditionally on that prior. A Fisher matrix from a
nonlinear model only gives local curvature at the declared fiducial or mode. For approximate Gaussian
compression, check an error bound on log-likelihood differences over the whole domain used in the claim, or
over a smaller certified domain with controlled tails as needed. Propagate that error into verdict margins.
Calibration against the full likelihood on benchmark regions can justify a reviewed screening domain,
while sampled agreement alone cannot certify uniform error. Absolute fit and evidence need their own
normalization, offset and support checks.

For an actual rung boundary, export the joint host-distance factor on ordered \(\mu_{\mathrm{host}}\) and
the anchor, zero-point and metallicity coordinates needed by downstream probes. Keep signed response
columns and the residual covariance of the host distances. This allows the same maser uncertainty to cancel
in a same-host difference and remain present in an absolute distance. Retain \(\mu_{\mathrm{host}}\) until
the SN calibrator likelihood has been combined. [Primary-indicator interface](/home/szymon/Projects/plumb-hubble/research/01-anchors-and-primary-indicators.md:37).

For `M_B/H_0` or `H_0/r_d`, retain the invariant combinations and shape parameters. At fixed expansion shape,
uncalibrated SNe constrain `M_B − 5 log₁₀(H_0/H_ref)`, invariant under
`(H_0,M_B) → (sH_0,M_B + 5 log₁₀s)`. BAO constrains `H_0 r_d`, invariant under
`(H_0,r_d) → (sH_0,r_d/s)`. With both calibrations free, a common scaling can preserve both
invariants. A coordinate transformation can make a ridge tractable. It cannot create information along it.
For asymmetric, multimodal or boundary-dominated cases prefer a pinned likelihood evaluator or tabulated
likelihood with interpolation error, coordinate support and tail treatment. Chains carry weights, original
priors and sampling diagnostics, including effective sample size and mode coverage. They can support a
posterior predictive calculation or Bayesian reweighting with adequate support and weight diagnostics.
They cannot establish a global profile bound or recover a likelihood in eliminated dimensions. A failure of
importance sampling triggers joint refitting. [BAO scaling fixture](/home/szymon/Projects/plumb/examples/cosmology/desi_bao.plumb:62),
[SN factorization sketch](/home/szymon/Projects/plumb-hubble/research/02-type-ia-supernovae.md:359).

### 3.3 When sequential fitting is legitimate

Let `s` include every shared parameter and latent variable and let `a,b` be private. The default joint
model is `L_A(D_A | s,a)L_B(D_B | s,b)` only after proving or declaring residual conditional independence
given `s` under the intended sampling model. Conditional on shared variables, private profiling commutes with
multiplication for separable feasible domains. Private marginalization commutes when the measures factorize
conditionally and the private variables are absent from downstream factors. Eliminate each shared variable
once, after combination. In the affine Gaussian case use block elimination. With private block `G_aa` SPD,
the profiled precision and information are `G_ss−G_sa G_aa⁻¹G_as` and `h_s−G_sa G_aa⁻¹h_a`.
Keep the eliminated constant, rank and any domain constraints. Integrating a Gaussian block adds the
appropriate determinant and requires its stipulated measure. A shared bounded shift may stay in the retained
interface and is never converted to variance.

Bayesian sequential updating is exact when the first posterior on retained variables is normalized under the
intended prior and measure, its privately marginalized variables are not needed subsequently, and the next
likelihood is appropriate conditional on what was retained. Use `p(s|A)L_B(B|s)` once in that case.
Multiplying two posteriors trained under the same prior on `s` reuses that prior. Recover a likelihood factor by
dividing out the known positive prior on the retained space only if its conditional nuisance integration and
support match the target. Any removed modes and prior cutoffs restrict reuse. For evidence with a valid
factorization, multiply \(Z_A\) by \(\mathbb E_{s|A}[L_B(B|s)]\). A normalized upstream chain rarely
supplies \(Z_A\) or enough tail coverage by itself.

For Gaussian joint noise use a full block likelihood or the conditional factor `L(B|A,θ)`.
The residual for B given A is `r_B−C_BA C_AA⁻¹r_A` with covariance
`C_BB−C_BA C_AA⁻¹C_AB`. Equivalence holds with this conditional factor and `L(A|θ)`,
including the correct normalizations. If estimators are derived with linear maps `J_A,J_B` from the
same primitive data covariance `C`, their cross-covariance is `J_A C J_Bᵀ`. Separate shared
latent contributions enter via their signed loadings unless the primitive covariance already includes them.
For a difference use `V_A+V_B−V_AB−V_BA`. For exact duplicates consume the primitive factor once
or use a joint transformation with certified rank and support. Distinct events with shared host,
common selection or a shared flow field still need an explicit sampling/dependence model.

Composition gates run before the fit:

1. Expand factor lineage to canonical observation IDs and dependency groups, including training and fitted
   calibration products. Reject accidental repeated likelihood contributions and model-side reuse as
   independent validation. Same bytes catches aliases, while ID mapping catches overlap after rebinning
   and reduction. Where identification or cross-dependence is unknown, block that composition or predeclare
   a scientifically justified dependence sensitivity set and certify across it.
2. Check the shared interface against the consumer's parameters, domains, excluded variables and nuisance
   treatments. Reject independent marginalized factors that each integrated the same shared calibration.
   For already absorbed terms, use the matching full covariance or revert to the primitive factors.
3. Require likelihood kind, retained support and approximation budget to satisfy the consumer's operation.
   Check roles and conditioning before calculating. Treat alternative releases of the same data as replacements.
4. Enforce these gates on Hubble fixtures. R22 Hubble-flow rows embed `q0,j0` and share SNe with Pantheon+
   shape. A late-time candidate must use calibrator-only `M_B` plus one coherent SN likelihood, or rebuild
   the flow rows and their dependence. A DESI-containing CMB+BAO posterior cannot be appended to DESI.
   A common NGC 4258 calibration links Cepheid and TRGB estimates even when their stars differ. A reused
   Planck low-ℓ prior links CMB combinations. [R22 release and traps](/home/szymon/Projects/plumb-hubble/research/02-type-ia-supernovae.md:98),
   [early-side traps](/home/szymon/Projects/plumb-hubble/research/03-early-universe-and-inverse-ladder.md:355),
   [probe dependencies](/home/szymon/Projects/plumb-hubble/research/04-independent-probes-and-landscape.md:180).

### 3.4 Fix, free, pin, and evidence from solvers

- `fix q := v because premise` substitutes an exact convention or explicitly conditional value. It narrows the
  parameter domain, changes estimability and can change the sampling law. A value chosen using the audit
  data is fitted or tuned and must enter the footprint and calibration. A witness assignment is not itself
  a license to fix a parameter for exclusion.
- `free q in D` declares admissible support and the dimension of the search. In frequentist inference it
  specifies no prior, while Bayesian inference requires a separate measure, including what “uniform” means.
  A range endpoint that excludes a fit is a load-bearing premise. A shift chosen by an optimizer has to
  satisfy the same domain used for the bound.
- `pin q from anchor.factor` binds the anchor constraint to q through a typed identity or calibration bridge.
  It contributes the factor once with its original dependence, covariance or non-Gaussian form and bounds.
  Artifact hash pins concern bytes. A statistical pin concerns an uncertain relation. Freeing q can coexist
  with its calibration factor. Discarding that factor is a separate reviewed variant that changes coverage.
- `profile out η` and `marginalise η under measure` identify the eliminated symbols, measure where applicable
  and output kind. Equality-constrained foreign symbols carry their canonical identity. Freeze a sector by
  recording every substitution or imported factor and the hash of the frozen variant. Show a premise diff
  when a candidate relaxes an assumption.

The runner dispatches versioned proposer adapters. The pure kernel gets typed data and numeric evidence, with
no process calls. The first R22 certificate should validate the covariance solve and rank of the whitened
3492 × 47 design, use a verified spectral bound for a residual-to-solution error, and certify
`q̂`, `Q_min` and covariance or precision enclosures with the adopted treatment of independent calibration
rows. An unscaled “normal equations approximately zero” test can hide a large error along a weak direction.
Record exact FITS decoding and the original axis order. Verify SPD and bound rounding errors for solves,
quadratic forms and log determinants independently of the input statistical uncertainty. For constrained
affine models use a primal witness and a global tangent/dual lower bound. For \(r=y-Xq-B\delta\), the
identity \((r-Vu)^\top V^{-1}(r-Vu)\ge 0\) gives \(Q\ge 2u^\top r-u^\top Vu\) for any proposed \(u\).
Check \(X^\top u=0\) for unbounded free directions and minimize the affine terms over the certified
finite domains. This lets the kernel check a small global certificate even when the solver is external.
Extend the existing small nonlinear checker with verified parameter-box coverage and archived bounds for exclusion.
An invalid optimizer certificate fails evidence validation and leaves the hypothesis unresolved.

### 3.5 Progressive fidelity and measured cost

Targets are proposed warm p95 wall times on a reference 8-core workstation with pinned artifacts local.
Benchmark cold load/factorization separately (T2 ≤2 min target). All targets include gates, numerical
checking and receipt assembly. T2 refers to the supported standard background and release-level ladder.
A full backend profile, simulation campaign or proof with difficult boxes needs its own stated budget and
reports coverage on termination.

| Tier | Hubble case and applicable claim | Target and work |
| --- | --- | --- |
| T0 | R22 local `H_0` under its published analysis, calibrator-only `M_B` when applicable, Planck `r_d` or `H_0` under its published model. Freeze alternative summaries as replacements and declare their lineage and uncertainty types. Screen scaling, required coherent shifts and summary-level conflicts. | ≤100 ms. Parse/resolve cached modules, dimension and lineage pruning, exact scalar and small matrix checks. |
| T1 | Use DESI DR2 correlated `(h r_d,Ω_m)` in its shape domain, a joint early-CMB `(θ_*,ω_b,ω_bc)` factor with its prior treatment, BBN `ω_b` or `(ω_b,N_eff)` where valid, and an independent calibrator-only `M_B` or appropriate local block. Choose compatible inputs, preserving the `−0.92` DESI correlation and CMB covariance rather than multiplying marginals. | ≤2 s. Multi-factor profiles in identifiable coordinates, cached normalized quadratics, bound checks and dimensionless/relative-tolerance `r_d` quadrature. |
| T2 | Pin SH0ES R22 FITS `y,L,C`, Pantheon+ corrected magnitudes and covariance with an explicit ownership partition or joint model, DESI DR2 13 release vector and matching covariance, BBN D/H response, and a scoped CMB bandpower likelihood where necessary and available. Compute `r_d` from the declared sound-speed and drag model, with recombination backend or validated approximation. Label compressed observational inputs as conditional even at this tier. | ≤60 s for the standard release-vector audit. Whiten once, cache `G,h,c` and low-rank updates where certified, then vary candidates and their few relevant blocks. Budget backend fits separately. |
| T3 | Mechanism-specific SN photometry/retraining/selection and crowding, BAO reconstruction or catalog-level extraction, or full CMB multifrequency likelihood for perturbation changes. Use existing pipelines with exact version/data pins. Pixels and unreleased calibrations remain outside the initial scope. | ≤8 h for a bounded backend job where supported. Tag computation as externally reproduced unless the claimed result has checkable evidence. |

Cache byte parsing, factorization, whitening and reduced blocks by content digest including row mask, units,
model/IR, priors, domains, selection, use-site operation and algorithm version as applicable. Invalidate
dependent nodes on any change. Reuse verified SPD and residual bounds across candidates only for identical
numerical problems. Parallelize independent candidates, factor blocks and certified box subdivisions, with
deterministic reduction and receipt ordering. Bind numeric tolerances to decision margins and profile
resolution. Benchmark data loading, linear algebra, transcendental enclosures and subset audits separately.
Limit expensive core enumeration to promoted candidates. No latency target authorizes skipping a factor.

**Promotion.** Before a run, freeze tier scope, baseline, application gates, metric, stopping rules and budget.
A certified core may prune a candidate only if its proof survives the higher tier's domain and likelihood
replacement, or its mechanism leaves that factor unchanged and its data product valid. Otherwise it
establishes a tier-specific result. Advance a candidate with a shared witness or decision-relevant promise
and unresolved higher-fidelity obligations. Advance ambiguous cases when the numerical or compression margin
can change the decision. Route invalid compressions directly to the earliest faithful likelihood, even when a
lower tier was blocked. E.g., a change to perturbations can invalidate the acoustic-angle compression even
with small movement in `θ_*`. Lack of a required implementation leaves an explicit coverage gap. Advance to
T3 only when a finalist's proposed mechanism or precision claim depends on those upstream reductions.
[Early compression and releases](/home/szymon/Projects/plumb-hubble/research/03-early-universe-and-inverse-ladder.md:274).

### 3.6 Swarm protocol and comparison

A candidate submission contains `.plumb` theory/variant and reviewed-interface implementations, parameter
roles and domains, explicit differences from the baseline and optional checkable witnesses. The scope and
data pins, thresholds, dependence declarations, priors used for ranking and backend policies belong to the
assessor. The receipt gives scope hash and coverage, which regimes and reductions apply, fit/minimum bounds,
rank and active constraints, fold assignments and scores, premise diff, reusable fit artifacts, and conflict
cores with their minimality status. The next action follows the gap, such as provide a bridge, decompose
an overlap, supply a faithful likelihood, or tighten a bound. Keep a record of attempted and revised candidates
and the observations and feedback they saw.

Attach a provenance path from every verdict to its consumed factors and scientific premises. Factor ownership
prevents repeat likelihood contributions. Premises can be shared by any number of factors and appear once by
identity in the footprint. Treat a fitting receipt as evidence about a declared likelihood under those premises.

Require assessor approval for new observation bridges, nuisance budgets or physical domains before measuring
success. Block scope shadowing, silent row or factor drops, data-derived priors masquerading as independent
information, and candidate-defined executable evaluators. A richer noise or selection model can be tested
with normalized likelihood and held-out data. Inflating error bars until residuals pass cannot count as a
better explanation.

- **“Consistent with all observations”** means no required obligation in a *named frozen observational scope*
  is missing and a shared assignment satisfies the joint and any predeclared block predicates, with applicable
  reductions and a checked numerical margin. If a calibrated frequentist test was specified, state its
  non-rejection or rejection at the declared level and report residuals and power limitations. If using
  Bayesian predictive checks, specify their scope, conditioning and probability interpretation. Unknown
  dependence, unsupported regimes, failed certificates and open observations remain visible. Hitting a
  threshold in a collection of separate point estimates cannot establish joint compatibility.
- **“Explains data better”** requires a frozen primary comparison, a common observed outcome and support,
  explicit selection normalization or predictive conditioning, and a decision margin accounting for calculation
  and sampling uncertainty. A candidate that fits its training data better and still fails a mandatory probe
  has an in-sample improvement alongside that conflict. If likelihoods differ in normalization or sample
  definition, use a common predictive target before ranking. Report joint absolute fit and tension first.
- **Profile likelihood ratio** `2(ℓ̂_alt−ℓ̂_base)` is a test statistic for predeclared nested families under
  calibrated regularity. Use rank difference in nested regular affine Gaussian models. For a nonnegative
  EDE amplitude with shape parameters unidentified at zero, calibrate the search/refit procedure under the
  null or use a justified bound. A useful cross-probe diagnostic under independent Gaussian blocks is
  `Q_joint,min − ΣQ_block,min`, with reference DoF given by separate-minus-joint design rank in the linear
  regular case. Under dependence, compare coupled and split models using the same full joint likelihood.
- **AIC/BIC** are exploratory rankings using the same maximized likelihood and justified estimable
  complexity. AIC uses `2k` and BIC `k log n` under their respective assumptions. Count refitted/tuned
  parameters where the formula applies. Avoid inventing `n` from compressed bins, repeated SNe or correlated
  data, or treating `k` from latent, singular or regularized models as simple column count. Use calibrated
  predictive evaluation when those conditions fail. **Evidence** integrates a normalized likelihood against
  proper priors over the full model support. Compare matched likelihoods under predeclared prior/model weights
  and report sensitivity and integration error. Neither AIC/BIC nor a Bayes factor supplies a frequentist
  discovery p-value.
- **Selection by the swarm.** Thousands of related candidates, diagnostics, masks and revisions generate
  trials. Use discovery data for proposals, nested grouped resampling including proposal/model selection
  when feasible, and a fixed finalist budget for held-out scoring. Split by actual dependence groups,
  e.g. host, survey or release with independent observation lineage. Hold out the relevant correlated
  calibration/selection information as well or explicitly score its conditional predictive law. Compare
  held-out log predictive densities with a frozen material-improvement rule and uncertainty on the paired
  difference. Baseline and finalists use the same training and scoring protocol. Keep holdout scores blind
  until finalists and thresholds are frozen. Repeated feedback makes a holdout part of discovery.
- **Multiplicity.** For a fixed hypothesis family with valid local p-values, use a dependence-robust
  family-wise correction such as Holm. For adaptive discovery calibrate the maximum improvement by
  rerunning the entire frozen proposal, selection and refit algorithm under a defensible null, or perform
  one-shot independent confirmation with an announced multiplicity or sequential spending rule. Applying
  a correction to only the winners cannot restore valid p-values. Publish exploratory rankings when
  retrospective adaptation makes calibration infeasible. Predeclare a Bayesian model-class prior if
  reporting posterior model probabilities over a searched family. Evidence for a nominated model does
  not measure how the search behaves under a frequentist null.

**Do not build**

- A native general-purpose optimizer, MCMC, nested sampler, or hierarchical modeling runtime.
- A Boltzmann solver, pixel pipeline, or general survey reduction engine inside Plumb.
- A semantic JSON catalogue, implicit conversions from estimates or samples to likelihoods, or a
  general-purpose scripting hook for candidates.
- A score that trades missing coverage against passing tests or calls a local optimum a global exclusion.

## 4. Roadmap

1. **M0, scoped geometry and honest screening.** Start from the std T0 local/early comparison. Separate the
   dependent Planck summary pair and pin the two-factor comparison with explicit dependence assumptions.
   Pair the existing BAO invariance with an SN scaling claim in log coordinates. Add a refusal for a
   compressed factor applied outside its domain. This establishes what the observable combinations
   can identify and which higher-data claims remain open.
2. **M1, first release-level result.** Add a byte-pinned R22 reader with axes and calibration row semantics,
   a validated dense solve, and a separate affine-GLS certificate. Re-derive `5 log₁₀ H_0` and its sampling
   uncertainty from the November 2021 `y,L,C` fit before converting to `H_0`. Keep the fit's Gaussian
   covariance and separately declared model-choice bounds. Match the intended released fit variant before
   comparing to its publication. Record the treatment of the dummy coordinate and external constraint rows
   when counting rank and DoF. Use published fit values only as independent reproduction targets.
   Version-lock the result and separate the covariance certificate from the first fit claim.
3. **M1b, reusable likelihoods.** Ship factor export/import and physical observation identity/cross-covariance
   gates. Verify a factorized ladder against the monolithic likelihood for the same row partition, shared
   interface and model. Add one held-out inference fixture and one invalid overlap per composition path.
4. **M2, inverse ladder.** Pin one DESI DR2 vector/covariance pair and the BBN and CMB provenance. Verify the
   `r_d` and `θ_*` convention and sound-horizon enclosure in distinct PRs. Profile a small identifiable
   early-side parameterization and compare it with the local `M_B` calibration through explicit SN+BAO
   observables. Confirm the four-factor conflict hypothesis and each deletion with witnesses and bounds.
   Preserve released-likelihood assumptions and show dependence sensitivities.
5. **M3, constrained swarm.** Once T0/T1 promotion and one M2 release-level adjudication work end to end,
   admit predeclared local calibration, `r_d` and late-time family variants into discovery. Publish coverage
   and compare finalists on T2 and held-out likelihood factors. Enumerate cores at a fixed monotone budget,
   with subset coverage reported. For finite declared repair variants, re-check each repair and establish
   minimality with the appropriate smaller-variant checks. Add T3 adapters only for a specific candidate
   mechanism and available data.

Each PR pins one scientific claim, release, conditioning or kernel contract, includes the pass/conflict/refusal
triad where applicable, and records the numeric and scientific scope of its result.

## 5. Risks and open questions

- R22 `q0,j0`, Pantheon+ bias corrections and DESI fiducials constrain the questions the releases can answer.
  Which exact R22 calibration-only likelihood and SN cross-covariance can be recovered? Resolve this before
  treating any ladder split as equivalent.
- Several desirable CMB compressions start as posteriors, with selection and support inherited from the
  original run. For every release, establish recoverability of a usable factor and exact unrounded inputs.
  If unavailable, restrict to explicitly conditional screening or use a more faithful backend.
- Covariance conditioning and uncertainty provenance can dominate the numerical work. Rounded release data
  may fail SPD or include model-choice components without a released decomposition. Expose refusal or scoped
  sensitivity. Any change of representation or justified correction becomes an explicit pinned revision.
- Certifying infeasibility for a flexible `H(z)` family or a hierarchical likelihood may be expensive or
  infeasible. Tighten a structural restriction or give an unresolved result with its covered domain.
  A fast external solution and a reviewed backend version establish reproducibility, with certificate
  strength stated independently.
- A universal joint discrepancy can hide local failures. Probe-wise tests and recalibrated subgroup thresholds
  do not automatically preserve monotonicity for core enumeration. Keep the diagnostic core predicate frozen
  and distinct from the calibrated significance of a search over cores.
- Held-out independence is scientific. Define how to handle training overlap, public-data knowledge and
  analysis choices before claiming confirmation. If all suitable releases have influenced the swarm,
  prospectively freeze predictions for independent future data.
- Read `all observations` as the named current scope with explicit open obligations. Observational consistency,
  a higher predictive score and a physically explanatory mechanism are separate claims with separate evidence.
