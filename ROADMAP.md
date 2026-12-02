# Hubble literature study protocol

Plumb owns the observational backbone and its uncertainty model. This repository owns the control and one standardized analysis per proposed idea. The README pins the build and [triage index](triage_report.md).

## 1. Core principle: checker, not estimator or swarm

- **Plumb verifies fits; it is not an MCMC or theory-generation engine.** External optimizers propose witnesses (`--witness`) and linear-system reductions; the pure Rust kernel checks published summaries, certifies GLS solutions (`fit ... projected by B`) and dual bounds, and runs native exact affine elimination plus interval branch-and-bound on at most 4 nonlinear parameters. Every receipt replays deterministically with zero external processes.
- **Plumb is a simple tool that agents build their own scaffolds around.** Plumb provides a self-discoverable backbone, strict candidate quarantine, honest verdicts, and actionable diagnostics. It does **not** embed an autonomous LLM swarm, Librarian clustering, Breaker orchestration, or campaign-tracking machinery.
- **Structural checks run first** (scaling degeneracies, identifiability, conditioning, cycles, data-leaf/release aliasing) as millisecond kill-switches, while every headline claim rests on a certified numerical enclosure over byte-pinned data.

---

## 2. Verdict vocabulary

Audits against a frozen, lockfile-pinned scope return a deterministic receipt (`plumb.receipt/v1` + `plumb.audit_body/v1`).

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
| **T1** | Correlated compressed likelihoods: DESI DR2 13-row BAO + covariance, early-$\Lambda$CDM $(\theta_*, \omega_b, \omega_{bc})$ 3×3 block, Cooke D/H and Aver helium with explicit central-rate BBN responses, SH0ES-excised Pantheon+ magnitudes, the R22 full-fit magnitude marginal and analytic drag ruler, correlated chronometers, globular-cluster age. | **Primary triage backbone** (`std.cosmology.expansion`). |
| **T2** | Byte-pinned primary data vectors: SH0ES R22 FITS $y, L, C$ ($3492\times 47$), Pantheon+ (1701 SNe), DES-Dovekie, H0DN covariances. | Native re-derivation (`M1`), baseline tier coherence, finalist deep-checks. |
| **T3** | Optional versioned external backends (CLASS/CAMB Boltzmann codes; full Planck, ACT, SPT TT/TE/EE likelihoods) behind versioned pins and code-discrepancy bounds. | Optional depth for finalists only. Always tagged **backend-evaluated**, never kernel-certified. |

Photometry, crowding simulations, SALT2/SALT3 fits, and BBC pipelines are **out of scope** and enter only as named upstream assumptions.

**Conditioning-driven promotion:** A candidate blocked on an observation's `conditioned on ... requires` clause is never excused. If the primary backbone already uses the deepest available T1/T2 block directly (e.g., a native drag ruler + early CMB 3×3 rather than Planck's published $r_d$), a proposal modifying pre-recombination physics cleanly returns `Uncovered → escalate_tier` naming the exact deeper tier (full CMB damping tail at T3) required to decide it. Explicit `supersedes_for` substitution rules are useful when T0 and T1 summaries coexist in the same scope, and remain an optional refinement.

---

## 4. Cross-module factor form and stacking gates

Cross-module fit outputs (`fit ... emit` → `body.emitted`, consumed via `pin`) are **affine-Gaussian-plus-box factors**, never posterior samples, KDEs, or opaque likelihood handles. Each factor carries:
1. Certified value and statistical covariance $\Sigma_{\mathrm{stat}}$ on typed axes/units;
2. Signed loadings on shared Gaussian nuisances by canonical `(module, symbol)` key;
3. Deterministic `bounded` systematic responses kept strictly outside $\Sigma_{\mathrm{stat}}$ so shared bounds add coherently and cancel cleanly;
4. Primitive data leaves (row/object/catalogue/release IDs), assumption ledger, conditioning, and `valid when` domain;
5. For projected singular covariances (`projected by B`), verified range projection, null dimension, and discarded-contrast diagnostics.

**Parameter semantics:** `fix` (witness on `Compared`, load-bearing premise on `Conflict`), `free p in [a, b]` (profiled box, finite endpoints enter ledger on `Conflict`), `pin p from upstream.p` (adds emitted factor with full covariance, nuisances, bounds, leaves, and ledger), and analytic Gaussian `marginalise` only on declared Gaussian nuisances.

**Joint vs. sequential stacking:** The joint fit is ground truth. Sequential `pin` is licensed only when all five gates pass: affine/certified coordinate transfer, full shared-parameter covariance, disjoint data leaves (down to row/object/release IDs), canonical nuisance/bound propagation without double-counting (`includes` / `BoundedInCovariance`), and satisfied `conditioned on` + `valid when` domains. Any failure refuses (`Blocked`) and forces a joint fit.

---

## 5. Frozen study scopes

The primary scope is `std.cosmology.expansion`. Each listed budget is an executable χ² cut. An empty overlap exclusion list describes the registered data leaves. Cross-calibration covariance remains a separate empirical question.

| Block | Observations and budgets |
|---|---|
| ladder | R22 full-fit $M_B$ marginal, 9. Its variance is the magnitude diagonal of the published projection. |
| sn_shape | 20-bin SH0ES-excised Pantheon+ magnitudes, 40. |
| bao | DESI DR2 13-row distance ratios, 25. |
| early | Early CMB Gaussian, Cooke D/H (Fields central rates in the baseline), Aver helium, 9 each. |
| clocks | Correlated 15-row Moresco BC03 chronometers, 25. |
| age | Valcin cluster age with shared stellar-scale bound, 9. |

The study companions under `std.cosmology` are `growth` (DESI DR1 LRG2 and DES Y6, 9 each), `expansion.dovekie` (Dovekie 22-bin magnitude, 27; DR2 BAO, 25; R22 magnitude marginal, 9), `expansion.h0dn` (V00 joint magnitude/Hubble factor, 9; early CMB, 9; DR2 BAO, 25), `same_host` (10 paired moduli, 18) and `duality` (Artola flat-background tilt, 9). The growth reference alone carries the free fluctuation amplitude. The DESI tracer overlap excludes an independent DR1-growth plus DR2-BAO likelihood.

Dovekie uses one additive magnitude offset for the released DES and legacy moduli. Its common range is [−1, 1] mag. At the lowest bin, $z=0.02757962$, the study boxes give $0.79<E(z')<1.25$ for $0\le z'\le z$. The modulus lies between 34.64 and 36.27 mag before the offset. The observed 35.41521 mag and the marginal bound $|r_1|\le\sqrt{27 C_{11}}<0.115$ mag already restrict a feasible offset to the declared range. The R22 marginal constrains its own magnitude coordinate individually. SN 2001ah also enters Dovekie, so the joint witness covers Dovekie and BAO and excludes R22. [DES release definition of MU](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/README.md)

As a numerical cross-check, adaptive integration of the late-time distances at the three stored joint witnesses gives Dovekie supernova χ² of 25.38600 (ΛCDM), 23.17564 (CPL) and 25.15458 (screened gravity), each below 27. The common offsets are −0.00860, +0.02259 and −0.01202 mag respectively. Each χ² agrees with the compressed GL8 evaluation within $2\times 10^{-9}$ at that point.

The H0DN compressed fit fixes $q_0=-0.55$ and $j_0=1$ in its flow intercept. The control grants that approximation, while CPL requires a new flow reduction. The screened proposal also needs a network-wide mapping from the stellar response to the released coordinates. [H0DN intercept implementation](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/intercept.py)

The primary and companions keep their explicit limits of 12 price units and four additional free parameters. The price counts added parameters relative to the common reference ancestor. Parameters used exclusively by another loaded frozen scope can be absent from this probe. Inspect its block findings as well as its overall status. The scope IDs, data, budgets and study revision belong in each published analysis.

## 6. Per-candidate latency targets

| Tier | Warm target (single candidate) | Notes |
| --- | --- | --- |
| **T0** | $\le 50\text{ ms}$ | Structural checks + scalar comparisons. |
| **T1** | $\le 1\text{ s}$ witness check; $\le 10\text{ s}$ box certify (p50) | Measured end-to-end below, including fallback search when a submitted point fails. |
| **T2** | $\le 60\text{ s}$ on cached SPD certificate | Cold SPD proof $\le 120\text{ s}$ (8 cores, $\le 2\text{ GiB}$ RSS). |
| **T3** | External backend time (optional) | $\le 1\text{ s}$ in kernel to emit `Uncovered` / `escalate_tier`. |

Strategy: accelerate witness-first evaluation (`--witness`), dependency-aware quadrature/prefix memoization, and cached SPD certificates—never weaken certification tolerances or drop box verification.

---

### Measured primary audit latency

Elapsed wall time includes loading the locked workspace, checking every block and writing both output files. The Intel Core i9-9900K used a release build and warm covariance certificates. Each revised box median uses three runs. The two witness runs came from receipt generation and replay. Compiler verification shared the machine during part of the measurements. The original primary used the correlated R22 flow projection, and the revised primary uses its magnitude marginal.

| Candidate | Previous box p50 (s) | Revised box runs (s) | Revised box p50 (s) | Previous witness (s) | Revised witness runs (s) |
|---|---:|---|---:|---:|---|
| Flat ΛCDM | 20.48 | 4.97, 2.55, 2.61 | 2.61 | 19.71 | 3.72, 2.07 |
| CPL | 67.33 | 31.23, 30.15, 30.72 | 30.72 | 593.54 | 30.55, 30.08 |
| Screened fifth force | 20.57 | 6.48, 6.36, 6.43 | 6.43 | 23.18 | 5.08, 4.99 |

In this benchmark the ΛCDM and screened boxes met the 10 s median target. The historical CPL box and all three witness runs exceeded their targets. The CPL run continued searching after its reconstructed point failed the compressed CMB budget. The literature-point runs below use pinned cosmological coordinates.

At Plumb commit `49cf6d7`, a warm release-build replay of all receipts produced these primary wall times. Each cell is one complete run, including scope loading and writing its receipt. The broad CPL box declines standard early transfer; the historical conditional box still took 30.509 s and returned unresolved. Each broad case met 10 s in this run with uncovered observations. Each at-claim case exceeded 1 s.

| Literature case | Prior box (s) | At claim, study nuisances profiled (s) |
|---|---:|---:|
| Axion-like EDE | 1.942 | 1.137 |
| ACT radiation | 2.427 | 1.240 |
| ACT electron mass | 3.029 | 1.131 |
| DESI CPL | 4.447 | 5.265 |

## 7. Study and publication gates

- Run the baseline and each mechanism with the same primary and companion scopes. Keep reconstructed witnesses and paper-quoted estimates explicitly distinguished.
- A calibrated baseline exclusion, omission controls and predictive-surplus controls are required before making a corpus-wide counter-constraint claim. The primary with separate CMB, deuterium and helium blocks certifies the baseline conflict. Each proper pair of the three-observation core has a verified shared point in the original box.
- Refit the source-ordered R22 FITS data, qualify shared calibration against the excised Pantheon+ sample, and bound the uniform residuals of the fast response functions before publishing Paper II.
- Preregister the sample and double encoding. Record membership and overlap of each conflict core with the original likelihood. Count a core requiring the local absolute calibration as a tension-resolution test. Count a separate external counter-constraint only when a certified conflict remains without the tension-defining calibration and its data lineage is qualified. Report rate-prescription dependence and distinguish fixed points from full mechanism boxes. Preregister thresholds and calibrate them by dimension. The working χ² cuts alone do not establish a five-sigma claim.
- Develop deep-tier or external CLASS/CAMB checks only where named unsupported assumptions require them. Full spectra and credible-interval likelihoods remain open for appropriate mechanisms.

### Remaining editorial benchmarks

Four of the first ten corpus benchmarks are active in this batch: cold NEDE, sign-switching vacuum, distance-dependent Cepheid crowding and the SN Ia host-mass step. The following six stay open for publication. Each needs an integrated audit on the shared primary and applicable sector scopes before it has a study verdict. The unmerged branch `drafts/paused-ideas` preserves the six candidates, source references and witness files. [Draft snapshot, 1d2090d](https://github.com/sprajs/plumb-hubble/tree/1d2090d485c55bb7abdb36d6bea0a2f254fe7a1c/analyses) · [Selection protocol](research/corpus/README.md#proposed-preregistration)

| Corpus rank | Open case | Quantity or assumption to carry into the audit |
|---:|---|---|
| 2 | PMF baryon clumping (`recombination-pmf-mhd`) | Propagate the simulation-calibrated recombination history and distinguish reconstructed marginal medians from a joint fit. |
| 4 | Interacting vacuum (`ide-vacuum-h-rho-de`) | Keep the geodesic vacuum benchmark separate from the near-vacuum fluid fits and their effective-density convention. |
| 7 | Compensated ΛLTB void (`local-void-gr-compensated-ltb`) | Match the profile to the published fit and propagate the light cone into the survey's redshift and velocity frame. |
| 8 | Self-interacting dark radiation (`radiation-constant-fluid`) | Match the populated radiation history and validate the fluid acoustic phase. |
| 9 | Quartic early modified gravity (`emg-quartic-positive-xi`) | Verify the scalar-potential normalization, perturbation stability and abundance response. |
| 10 | Wess–Zumino stepped dark radiation (`radiation-wzdr-step`) | Use the fitted entropy jump and population epoch consistently for BBN and the CMB. |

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
