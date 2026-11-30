# Plumb Capability Plan and Roadmap (`plumb-hubble`)

**Status: parked until Plumb is close to finished.** Until then this is a requirements input for Plumb's design:
checking a Plumb decision means checking it against §2–§10 here. Decisions on the open questions are in §12.

Definitive capability plan for the Hubble-tension flagship and theory-verification swarm, governed by
[JUDGMENT.md](notes/capability-plan/JUDGMENT.md) and verified against Plumb `main` @ `d781ffe` (2026-11-30).
Milestone prefixes (`K*` = kernel/referee, `F*` = flagship claim, `S*` = swarm experiment, `M*` = data-scale
re-derivation) and diagnostic codes (`P0xxx`) are explained inline. Source paths `src/...` and `std/...` refer to
[Plumb](../plumb) at `d781ffe`.

## 1. Is fitting overextension?

Fitting is **not** overextension as long as Plumb *verifies* fits rather than acting as the estimator of record (all
five plans). Plumb checks published summaries, certifies externally proposed fits (generalised least squares, GLS,
solutions and dual bounds), and runs natively only a narrow core: exact affine elimination and validated interval
branch-and-bound (B&B) on at most 4 nonlinear parameters. It never runs posterior sampling, Markov chain Monte Carlo
(MCMC), nested sampling, Bayesian evidences, Boltzmann codes, or hierarchical models. External optimisers and agents
are untrusted proposers; the pure Rust kernel decides, and every receipt replays deterministically with zero external
processes. Structural checks (scaling degeneracies, identifiability, conditioning, cycles, data-leaf aliasing) run
first as millisecond kill-switches providing the only universal ("for all") family retirements, while every headline
still rests on a certified numerical enclosure on pinned data so referees cannot dismiss it as known folklore
(Bernal et al. 2016; Aylor et al. 2019).

## 2. Verdict vocabulary

Audits against a frozen, lockfile-pinned scope return a tier-qualified verdict from five scientific classes (plus
`Refused` for static gate errors, `SystematicsLimited` when a conflict disappears only inside declared deterministic
bounds, `NonIdentifiable` for an unconstrained estimand or profile-vs-marginal split, and `Unresolved` when search or
numerical precision runs out—never treated as a pass):

- **`Contradicted`:** Certified universal lower bound $\inf_{\theta,\delta}\chi^2 > B$ over the entire declared
  parameter and systematic box (or a violated block budget), with minimal conflict core(s) and ledger. Final for that
  box; widening the box registers a new candidate.
- **`Uncovered`:** At least one required scope observation is blocked on incompatible conditioning
  (`IncompatibleConditioning`) or lacks a bridge at tier $T$. Never a survivor; forces tier promotion (§3).
- **`NotContradicted@T`:** Full coverage at tier $T$, with **one shared witness** $\theta^*$ in the declared boxes
  satisfying **every pre-registered per-block $\chi^2$ budget** (and declared partition-tension $\Delta\chi^2$) (Opus,
  Fable). A single global $\chi^2$ budget is disallowed because many well-fit rows dilute a real single-probe pull.
- **`Accommodation`:** Passes `NotContradicted@T` (and may beat a $\Delta\chi^2$ cutoff), but fails **predictive
  surplus**: at least one new parameter loses identifiability when the baseline's conflict-core observations are
  removed (Opus). Reported with the assumption hitting set it relabels (e.g., an $M_B$ step at $z \approx 0.01$
  relabels dropping calibrator-to-Hubble-flow Type Ia supernova, SN Ia, universality). This gate is essential: any
  1-parameter knob between the ladder and cosmic microwave background (CMB) recovers $\sim 23\text{–}25$ in $\chi^2$
  (23.49 for SH0ES—Supernovae and $H_0$ for the Equation of State of dark energy—Riess et al. 2022, R22, total error
  1.04 vs Planck; 24.60 at fit error 1.01), beating a 1-degree-of-freedom (DoF) Bonferroni cutoff at $N = 10^4$
  ($\chi^2_1 = 20.84$ at $\alpha = 0.05$) (Opus).
- **`Explains@T`:** `NotContradicted@T`, plus **predictive surplus** (Opus), plus a certified worst-case **held-out
  (prequential) log-score gain** over the frozen baseline $\ge \ln(N_q/\alpha)$, where $N_q$ counts cumulative
  claim-grade queries in the campaign (at $\alpha = 0.05$: $7.16$ nats / $\Delta\chi^2 \approx 14.3$ at $N_q = 64$;
  $9.90$ nats / $\Delta\chi^2 \approx 19.8$ at $N_q = 1000$) (Fable), plus mandatory sealed predictions for future
  releases. In-sample $\Delta\chi^2$ and Akaike Information Criterion ($\Delta\mathrm{AIC}$) are ranking signals only.

## 3. Fidelity tiers and the promotion rule

| Tier | Hubble-flagship inputs | Role |
| --- | --- | --- |
| **T0** | Published scalars with explicit conditioning: $H_0$, $M_B$, $a_B$, baryon acoustic oscillation (BAO) $h\cdot r_d$, Planck $r_d$, Big Bang nucleosynthesis (BBN) $\omega_b$, H0 Distance Network (H0DN) Table 4. | Routing, structural scaling kills, sanity checks. |
| **T1** | Correlated compressed likelihoods: Dark Energy Spectroscopic Instrument (DESI) DR2 13-row BAO + covariance, early-$\Lambda$CDM $(\theta_*, \omega_b, \omega_c)$ 3×3 block, BBN $\omega_b$ with nuclear-rate choice `bounded`, binned uncalibrated SN Ia shape, $M_B$ with anchor split, $r_d$ by certified quadrature. | **Where the swarm lives** ($10^3\text{–}10^4$ candidates). |
| **T2** | Byte-pinned public data vectors: SH0ES R22 FITS (Flexible Image Transport System) $y, L, C$ ($3492\times 47$), Pantheon+ (1701 SNe), Dark Energy Survey 5-Year (DES-SN5YR) / Dovekie, H0DN FITS covariances. | Flagship re-derivation (M1), tier coherence, $\le 200$ survivors. |
| **T3** | External backends (CLASS/CAMB Boltzmann codes; full Planck, Atacama Cosmology Telescope [ACT], South Pole Telescope [SPT] TT/TE/EE temperature and E-mode polarisation likelihoods) behind versioned pins. | Finalists only ($\le 10$). Tagged **backend-evaluated**, never kernel-certified. |

Photometry, crowding simulations, Spectral Adaptive Lightcurve Template (SALT2/SALT3) fits, and BEAMS with Bias
Corrections (BBC) pipelines are **out of scope** and enter only as named upstream assumptions (Opus, Astra).

**Forced promotion rule (Opus, Fable):** Promotion is forced by the conditioning gate. A candidate blocked on an
observation's `conditioned on ... requires` clause is never excused; it must face that observation one tier deeper
(`supersedes_for`):

```plumb
inference cmb_early : Vector[lemos_lewis_axes, Dimensionless]   -- (100*theta_star, omega_b, omega_c) (Opus)
  value          ll23["value"]
  noise          gaussian(cov := ll23_cov) assuming stat.gaussian_compression
  conditioned on early_lcdm_marg requires regime.lensing_isw_marginalised
  supersedes_for rd_planck when not ontology.lcdm_early
```

Moving from tier $T$ to $T+1$ also requires `NotContradicted@T` (zero certified conflicts on applicable blocks),
re-declared—not best-fit-shrunk—parameter boxes (Opus), and **baseline tier coherence**: each T1 summary must first be
certified as a consequence of its T2 vector under the baseline so T1/T2 splits reflect physics, not compression drift
(Fable).

## 4. Cross-module result passing and parameter semantics

**Factor form (v1) (Fable, Opus):** Cross-module outputs are **affine-Gaussian-plus-box factors**, never posterior
samples, kernel density estimates (KDEs), or opaque likelihood handles. Each factor carries: (1) value and statistical
covariance $\Sigma_{\mathrm{stat}}$ (or canonical quadratic $G, h, c$ keeping the residual constant for goodness of
fit, Astra/Sol) on typed axes/units; (2) signed loadings on shared Gaussian nuisances by canonical `(module, symbol)`
key; (3) deterministic `bounded` systematic responses kept strictly outside $\Sigma_{\mathrm{stat}}$ so shared bounds
add coherently and cancel cleanly; (4) primitive data leaves (row/object IDs at T2), assumption ledger, conditioning,
and `valid when` domain; and (5) for **fitted** outputs, certified minimiser $\hat{\theta}$, Fisher/precision block,
and a **Gaussianity-defect bound** over the active domain (e.g., $\Delta\chi^2 \le 25$) (Fable).

Opaque likelihood handles belong strictly to T3 backends. One- and two-dimensional tabulated likelihood grids for
non-Gaussian side probes (Time-Delay COSMOgraphy [TDCOSMO] lensing, gravitational-wave [GW] sirens) are **deferred to
v2** (Neon); until then they enter as published bounded envelopes or are refused.

**`fix` / `free` / `pin` / `profile` / `marginalise` semantics (Neon, Sol, Opus, Fable):**
- `fix p := v because <premise>`: witness in `Compared` ($\exists$), load-bearing ledger premise in `Conflict`
  ($\forall$) and emitted fits (**verdict polarity**).
- `free p in [a, b]`: domain box profiled by minimisation/B&B; finite endpoints enter the ledger on `Conflict`.
- `pin p from upstream.p`: desugars to adding the emitted factor into the joint likelihood via an identity bridge,
  retaining covariance, shared loadings, bounded responses, data leaves, conditioning, and ledger.
- `profile`: eliminates private parameters via certified Schur complement (affine) or profile box ($\le 4$ nonlinear).
- `marginalise`: analytic Gaussian marginalisation ($V = C + A S A^\top$) applies **only** to declared Gaussian
  nuisances. Nonlinear marginalisation over free theory parameters is not offered: where profile and Bayesian marginal
  summaries diverge (early dark energy, EDE, under ACT DR6 + DESI DR2), the verdict is `NonIdentifiable`.

```plumb
fit sn_cal_mb_fit : sn_calibrators_mB ~ sn_cal_model            -- cross-module fit emission & pinning (Neon)
  pin     mu_hosts from cepheid_hosts_fit.mu_hosts              -- carries anchor/ZP/metallicity Jacobians & ledger
  free    M_B in [-20 mag, -18 mag]
  emit    (M_B)                                                 -- calibrator-only: row-ID disjoint from HF SNe
  accept  chi2 <= 75
  := by validated_gls with sn_cal_prop
```

## 5. Joint vs sequential fitting

The **joint fit** on one shared parameter assignment and combined noise model is the ground-truth semantics;
**sequential stacking** (`pin p from upstream.p`) is an optimisation licensed if and only if all five gates pass
(Fable, Sol, Astra): (1) upstream is affine in exported coordinates or carries a certified Gaussianity-defect bound
within tolerance; (2) every shared parameter is exported with full covariance (blocking marginal $H_0$ where $M_B$ is
needed); (3) data leaves are disjoint, down to row/object IDs at T2 (blocking R22/Pantheon+ SN reuse and
Planck+ACT+lensing+DESI BAO [P-ACT-LB] + DESI double counting); (4) shared nuisances and bounds travel by canonical
symbol without folding into $C$ (`P0315` `NuisanceDoubleCounted` via `Matrix ... includes`; `P0312`
`BoundedInCovariance`); and (5) consumer grants upstream `conditioned on` requirements and stays inside `valid when`
(blocking $w_0 w_a$ on R22 Hubble-flow rows with baked-in $q_0 = -0.55, j_0 = 1$).

Today's `main` @ `d781ffe` already enforces conditioning (`src/evaluate/compare.rs:2079`), cycles (`P0330`,
`src/evaluate/graph.rs:435`), table/literal data-leaf aliasing (`graph.rs:935`), circular calibration (`graph.rs:959`),
and box `valid when` (`src/evaluate/consistency.rs:1390-1415`). Any failure returns `Blocked` and forces a joint fit.

## 6. Performance targets and how to meet them

| Tier | Warm target (single candidate) | Cold / special budget |
| --- | --- | --- |
| **T0** | $\le 50\text{ ms}$ | — |
| **T1** | $\le 1\text{ s}$ witness check; $\le 10\text{ s}$ certify (p50) | Scope pack built once per frozen scope |
| **T2** | $\le 60\text{ s}$ on a warm scope pack | Cold covariance proof $\le 120\text{ s}$ (8 cores, $\le 2\text{ GiB}$ resident set size [RSS], Astra) |
| **T3** | Hours (external backend queue) | $\le 1\text{ s}$ in kernel to emit `Uncovered` / `escalate_tier: 3` |

At these targets, 10,000 daily proposals (all T0, 10% T1, 1% T2 witness, 0.1% T2 exclusion) consume $\approx 1{,}800$
core-seconds/day—3–6 physical cores (Astra). Current `main` misses them because exact-$\mathbb{Q}$ dense
$\mathrm{LDL}^\top$ (`src/evaluate/num.rs:900`) scales $\sim n^{4.3}$ (1.87 s at $n = 48$, Astra), `Interval::log10`
costs $\sim 293\text{ ms/value}$ (Astra), `MAX_EVAL_STEPS = 200_000` (`src/evaluate/compare.rs:31`) is per compare,
quadrature (`num.rs:825`, `src/evaluate/claims.rs:738`) uses absolute SI width ($10^{-12}/10^{-11}$), and blind B&B
hits a search cliff (0.53 s midpoint hit on `desi_shoes_rd_honest`, 13.5 s wide $r_d$, $>30\text{ s}$ at budget 23,
50.6 s at T0 edge budget 12).

**Strategy—accelerate witness checking, not in-kernel search:**
1. **Untrusted `f64` screener (Opus):** Discards ~99% of junk proposals cheaply (`screened, uncertified`); certify
   survivors and class representatives only.
2. **Content-addressed scope pack (Fable, Astra):** Cache data-side factorisations, spectral floors, whitened designs,
   and baseline $\chi^2_{\min}$ once per scope by `(plumb_version, std_lock_sha256, inputs_sha256,
   obligation_ir_sha256)` in the runner; pure core stays disk-free and verifies cheap a-posteriori certificates (Neon).
3. **Validated floating-point linear algebra above $n \approx 50\text{–}100$ (Astra, Neon):** External `f64` Cholesky /
   Linear Algebra PACKage (LAPACK) proposes $F$ and $z$; the kernel proves symmetric positive-definiteness (SPD) via a
   shifted factor bound ($C_s - 2mI \approx FF^\top$, $\|E\|_\infty < m \Rightarrow C_s \succeq mI$) and bounds
   $r^\top C^{-1} r$ via directed-rounding blocked dot products ($\ell_{\mathrm{lo}} \le Q \le \ell_{\mathrm{hi}} +
   \|r - Cz\|^2/m$). Exact $\mathbb{Q}$ stays the reference below $n \approx 50\text{–}100$ (Astra replayed synthetic
   $n = 3492$ in 5.75 ms; benchmark real R22 conditioning on pinned FITS bytes).
4. **Witness-first checking, affine duals, and candidate-level parallelism:** Witness checks take one forward pass;
   affine exclusions check a dual vector $u$ ($Q \ge 2u^\top y - u^\top V u - 2h_D(X^\top u) - 2h_\Delta(B^\top u)$,
   Astra/Sol); quadrature switches to relative tolerance and memoised panels; parallelism runs across candidates at
   process level rather than inside the kernel.

## 7. The swarm loop and anti-gaming contract

An untrusted external orchestrator owns scheduling, proposer large language model (LLM) agents, fitters
(SciPy/`iminuit`), a Librarian (canonical intermediate-representation [IR] diff hash deduplication after $\alpha$-renaming
and behavioural clustering), Breaker agents (trying to sneak known-false canaries past the kernel), a Curator
(receipt-only escalation packets), attempt hash-chain storage, and holdout secrecy (Fable, Neon). Plumb is the single
trusted referee: `plumb audit cand.plumb --scope std.cosmology.scopes.hubble_t1 [--witness w.json] [--parent
attempt-…] --json`, emitting `audit_body/v2` with a closed-enum `next_action` (Fable):

| Receipt status | Scientific verdict mapping | Machine `next_action` |
| --- | --- | --- |
| `refused` | Static gate tripped (whitelist, shadowing, price, lemma) | `fix_diagnostic`, `remove_forbidden_item`, `retire_by_lemma` |
| `incomplete` | `Uncovered` (conditioning block or missing bridge) | `provide_bridge`, `escalate_tier` |
| `no_witness` | `Unresolved` (no witness found; no conflict proved) | `supply_witness` (box + tightest block) |
| `contradicted` | `Contradicted` (certified core over entire box) | `retire` (core, ledger, touching relaxable knobs) |
| `vacuous` | `NonIdentifiable` / `Accommodation` (unconstrained knob) | `reduce_freedom` / label `Accommodation` + hitting set |
| `not_contradicted` | `NotContradicted@T` (one witness, all block budgets met) | `hold_for_promotion`, `tighten_or_justify` (if on box edge) |

```plumb
scope hubble.t1 for T realizes BackgroundExpansion, SoundHorizon, SnAbsoluteMagnitude   -- locked referee (Fable)
  baseline  flat_lcdm_hubble_network
  block bbn      : bbn_dh_omega_b                    accept chi2 <= 9      -- 1 row (3 sigma quantile)
  block cmb      : planck_theta_star, planck_omega_m accept chi2 <= 14.16  -- 3 rows
  block sn_shape : pantheon_plus_binned              accept chi2 <= 69.38  -- 40 rows
  block ladder   : shoes_m_b                         accept chi2 <= 9      -- 1 row
  block bao      : desi_dr2_bao                      accept chi2 <= 31.66  -- 13 rows
  order     bbn, cmb, sn_shape, ladder, bao          -- prequential release-date order; burn_in bbn, cmb
  relaxable ceph_metal_sys up to 4x, gaia_zp_bright up to 3x, sn_survey_xcal up to 3x
  price     parameter := 1, literal := 1, dropped_assumption := 1, relaxed_knob := 1
  limit     price <= 3, free_parameters <= 3 ; alpha 0.05

variant rd_rescaled of flat_lcdm_hubble_network      -- candidate diff sub-language
  swap   SoundHorizon.c_s_integrand(a) := (1 - eps) * standard.c_s_integrand(a)
  free   eps in [0, 0.1] ; grants ontology.cand.early_energy_injection
```

**Anti-gaming contract (kernel-enforced unless marked orchestrator) (Fable, Opus, Neon):**
- **Candidate whitelist & no shadowing:** Only `import`, `assumption` (in `*.cand.*`), `variant`, `def`, `claim`, and
  quarantined `bridge` are allowed; writing data, obligations, or budgets is refused statically. Shadowing `std` is
  refused (`P0121` DuplicateDefinition / proposed `P0341` StdShadowing).
- **Consequence closure & quarantine:** Swapping a theory member auto-drops its `std` grants; `*.cand.*` assumptions
  never satisfy `std` `requires`. Candidates cannot shorten $r_d$ while keeping $\Lambda$CDM's $\theta_*$ grant.
- **Complexity ledger:** Counts free parameters, dropped `std` assumptions, relaxed knobs, and every numeric literal
  outside structural constants (`pi`, small rationals), blocking fitted numbers disguised as constants (Fable).
- **Global witness, ceilings & multiplicity:** One shared $\theta^*$ across all blocks (proposed `P0340`
  GlobalWitnessConflict); `relaxable` knobs capped at cited ceilings with certified minimal stretch $\lambda$; hash-chained
  attempts (`parent`) charge $\ln(N_q/\alpha)$ per cluster (orchestrator + kernel chain check). Blind holdouts (H0DN
  leave-one-out V08/V12/V13, Chicago–Carnegie Hubble Program [CCHP] tip of the red giant branch [TRGB] / J-region
  asymptotic giant branch [JAGB], TDCOSMO-2026, SPT-3G D1, DES-Dovekie, ACT DR6 $N_{\mathrm{eff}}, m_e$) return a coarse
  bucket at promotion; escalated candidates emit sealed predictions (Gaia DR4, DESI DR3, James Webb Space Telescope
  [JWST]). Workspace module pins in `plumb.lock` are enforced on every check; canaries ship as permanent refusal tests.

**Swarm experiments (Fable, Opus):**
- **S0 (mock-universe calibration, pre-claim):** ~2,000 attempts each on three regenerated T1 scopes: (a) null
  $\Lambda$CDM, (b) $+0.15\text{ mag}$ anchor offset, (c) $-4\%$ $r_d$ shrink. Pass bar: 100% canary refusal,
  false-discovery rate (FDR) $\le \alpha$ in (a), planted mechanism leads its cluster in (b)/(c). Publishable standalone.
- **S1 (one-knob census at T1):** Starts only after S0 and Opus's **counter-constraint coverage gate** (every class
  L-a…L-m, E-a…E-g, T-a…T-d in [research/04 §4](research/04-independent-probes-and-landscape.md) has a scope block or
  explicit coverage gap). Limit: 1 free parameter or 1 relaxed knob (~200 agents $\times$ 25 attempts). Deliverable:
  certified five-verdict catalogue + coverage gaps. Falsifiable checks: no one-knob late-time $H(z)$ survives; no single
  ladder knob survives H0DN holdout; $r_d$-shrink passes T1 and returns `Uncovered` (`escalate_tier: 3`) on CMB.

## 8. K0 holes to close first

All 10 holes from `JUDGMENT.md` are **VERIFIED · STILL-OPEN** on `d781ffe` (reproductions in Verification log):
1. **Candidate referees itself** (`src/check.rs:232`, `src/syntax/resolve.rs:295`): entry module defines its own data
   and `accept` (invented `my_h0`, `chi2 <= 1000` passed). *(Closed in K1.)*
2. **Free parameters invisible** (`src/evaluate/consistency.rs:1307`, `ledger.rs:273`): `H0 + fudge` passed with a
   9-assumption ledger identical to $\Lambda$CDM. *(Closed in K1.)*
3. **Unchecked `grants` & monolithic BAO grant leak** (`ledger.rs:126-162`, `compare.rs:2050-2077`,
   `std/cosmology/hubble_ladder.plumb:10-16`): fake `ontology.standard_bbn_recombination` unblocked `planck_2018_rd`;
   `planck_vs_shoes_h0` leaked BAO's `regime.template_near_fiducial`. *(Bridge grants in K0; quarantine in K1.)*
4. **Total-$\chi^2$ dilution** (`consistency.rs:63-106`, committed `std/cosmology/hubble_ladder.plumb:44-48`):
   `desi_shoes_rd_honest` passes at `chi2.hi = 23.83 <= 25` while hiding a 3.31$\sigma$ SH0ES pull ($\chi^2 = 10.94$).
5. **`Compared` $\chi^2$ is not a minimum** (`consistency.rs:917,1136,1427-1433`): stops at first witness under budget,
   emitting no two-sided $\chi^2_{\min}$ enclosure.
6. **Planck $H_0$ and $r_d$ zero cross-covariance** (`std/cosmology/cmb_bao.plumb:19-29`, `hubble_ladder.plumb:35`,
   `src/evaluate/graph.rs:602-614`): two outputs of one Planck fit enter as independent `LiteralOrigin` leaves (Sol).
7. **`plumb check` ignores stale workspace locks** (`src/loader/mod.rs:458-461,494-508`): verifies workspace artifacts
   only, skipping `ws_lock.modules`.
8. **Selective-import closure bug & flat namespace** (`resolve.rs:101-139,252,282`): selective imports miss same-module
   dependencies (`P0120` UnresolvedName); `compare c` collides with `std.core::c` (`P0121`).
9. **Single minimal core only** (`consistency.rs:1236-1305`): greedy deletion returns one core; exhaustive claims need
   all minimal cores (MARCO—minimal unsatisfiable subset [MUS] enumeration) and assumption hitting sets (Opus).
10. **Search-cost cliff** (`consistency.rs:25,705-755,1133-1189`, `num.rs:825`, `claims.rs:738`): blind exact-$\mathbb{Q}$
    B&B and absolute-SI quadrature stall on wide boxes, tight margins, and dimensional integrals.

## 9. Integrated roadmap

Every commit obeys `AGENTS.md`: pure core, `.plumb` all the way up, one claim/contract per commit, and **pass / conflict /
refusal** triad fixtures. Order follows `JUDGMENT.md`:

- **K0 — Close the referee holes ($\approx 1$ week).**
  - *Certifies:* Trustworthy receipts, leak-free ledgers, non-diluted per-block checks, two-sided $\chi^2_{\min}$
    enclosures, enforced workspace pins. *(Holes 1–2 finish in K1; relaxation hitting sets extend in K2.)*
  - *Commits:* (1) Enforce `ws_lock.modules` in `load_program`; check `std_lock_sha256` in `compare_receipts`
    (`src/evaluate/mod.rs:126`); sync `CheckerRegistry` vs `elab.rs`; fix unit spacing (`src/report/mod.rs:39`); add
    `rad` unit. (2) Fix selective-import closure and add qualified/namespaced resolution (`resolve.rs`). (3) Bridge-scoped
    `grants` + new locked `std/cosmology/hubble_ladder.plumb` fixing Planck $(H_0, r_d)$ cross-covariance. (4) Per-block
    budgets, partition-tension $\Delta\chi^2$ (`Q_DMAP`, Raveri & Hu 2019: $\chi^2_{\min}(A\cup B) - \chi^2_{\min}(A) -
    \chi^2_{\min}(B)$), two-sided $\chi^2_{\min}$ enclosure, witnesses in declared units. (5) Per-observable `Uncovered`
    status, relative-tolerance quadrature (`num.rs:825`, `claims.rs:738`), and observable-group MARCO all-cores ($\le 20$).
  - *Triad:* Pass: locked 2-file workspace, tight $\chi^2_{\min}$ enclosure, clean Planck–SH0ES ledger. Conflict:
    diluted DESI+SH0ES fails SH0ES block; 2-core fixture returns both cores. Refusal: stale workspace `plumb.lock`;
    lock-mismatched receipts in `plumb compare`; incomplete partition.
- **F1 — First real result: $M_B$ vs $r_d$ at T0, then T1.**
  - *Certifies:* First publishable receipt (README Claim 1): each triple of $\{M_B\text{ (ladder)}, \text{uncalibrated
    SN shape}, \text{DESI DR2 BAO}, \text{early } r_d\}$ is consistent and all four conflict at $3\sigma$ and $5\sigma$,
    with `exact_scaling` proofs, all minimal cores, and assumption hitting sets. Verified at T0 on `d781ffe`:
    $\chi^2_{\min} \in (12, 12.538]$ (1 DoF). At T1, $r_d$ is computed by certified relative-tolerance quadrature from
    BBN $\omega_b$ (nuclear rates `bounded`) + Lemos–Lewis $(\theta_*, \omega_b, \omega_c)$ + DESI DR2 13-row BAO.
  - *Commits:* (1) Witness-first `f64` hint + memoised quadrature panels for $\le 10\text{ s}$ T1 fits. (2) T0 $M_B$-vs-$r_d$
    module + SN scaling proof + frozen scope. (3) T1 swap-in + golden F1 receipt.
  - *Triad:* Pass: all four triples consistent. Conflict: full 4-probe network excluded, every core hits both $M_B$ and
    $r_d$. Refusal: dropping `ontology.lcdm_early` yields `Uncovered` (tier-up); P-ACT-LB + DESI → `UnknownDatasetDependence`.
- **K1 — Scope as referee *(swarm becomes safe to run)*.**
  - *Certifies:* Candidates cannot alter data/budgets, hide parameters/literals, shadow `std`, or forge `std` grants.
  - *Commits:* (1) Parameterised `scope ... for T` + dedicated `plumb audit` (`src/bin/plumb.rs:35`). (2) Candidate
    whitelist, `*.cand.*` quarantine, `P0341` no-shadowing, `P0340` global witness. (3) Complexity ledger (with literal
    counting) + identifiability gate (`vacuous`). (4) Witness artifact import, `predecessor_attempt_id` chain check
    (`src/runner/mod.rs:124`), `audit_body/v2` with `next_action` and fingerprint.
  - *Triad:* Pass: 1-param $r_d$-rescale → `Uncovered` (`escalate_tier: 3`), `price = 2`. Conflict: baseline $\Lambda$CDM
    → `Contradicted`. Refusal (canaries): `accept chi2 <= 1000`, `fudge`, hidden fitted constant, forged grant, shadowing.
- **S0 — Mock-universe calibration.**
  - *Certifies:* Empirical FDR ($\le \alpha$), 100% canary refusal, and recovery power of the orchestrator + referee loop.
  - *Deliverables:* External orchestrator minimum viable product (MVP: hash-chain registry, SciPy/`iminuit` proposer,
    clustering, Breaker canaries) + 3 pinned synthetic T1 scopes (null, $+0.15\text{ mag}$ anchor, $-4\%$ $r_d$).
  - *Triad:* Pass: planted mechanisms lead their clusters. Conflict: null scope stays $\le \alpha$ false claims.
    Refusal: 100% canary and Breaker rejection.
- **K2 — Variants, relaxations, and counter-constraint coverage.**
  - *Certifies:* Assumption hitting sets over declared relaxations, minimal stretch $\lambda$, and README Claims 2–4.
  - *Commits:* (1) `variant ... swap/free/relax`, consequence closure, scope `relaxable` knobs with ceilings. (2) Minimal
    stretch $\lambda$ solver + relaxation-basis MARCO hitting sets (`audit_cores ... := by hitting_sets`). (3) Predictive
    surplus (`Accommodation` classifier) + Opus's counter-constraint coverage gate.
  - *Triad:* Pass: `{late H(z), SN x-cal}` dissolves conflict; SH0ES vs CCHP passes across bounded box. Conflict:
    late $H(z)$ alone fails; H0DN all-cores proves no single indicator hits every core. Refusal: undeclared knob /
    ceiling exceeded; zero-surplus candidate labelled `Accommodation`; missing counter-constraint flagged.
- **S1 — One-knob census at T1 *(swarm becomes useful)*.**
  - *Certifies:* Certified five-verdict catalogue of single-knob variants/relaxations at T1 + coverage gaps.
  - *Deliverables:* Locked `hubble.t1` + blind holdout (H0DN V08/V12/V13, CCHP TRGB/JAGB, TDCOSMO-2026, surface
    brightness fluctuations [SBF], Megamaser Cosmology Project [MCP] masers, DES-Dovekie $M_B$, ACT DR6 $N_{\mathrm{eff}},
    m_e$); ~200 agents $\times$ 25 attempts; receipt-only escalation packets.
  - *Triad:* Pass: $r_d$-rescale survives T1 and triggers `escalate_tier: 3`. Conflict: one-knob late $H(z)$ retired;
    single ladder knobs fail H0DN holdout. Refusal: $z < 0.01$ $M_B$ step classified `Accommodation`.
- **Parallel track — M1 & T2 data scale *(runs in parallel with K1–S1)*.**
  - *Certifies:* SH0ES R22 ($3492 \times 47$) re-derived from byte-pinned FITS (`PantheonPlusSH0ES/DataRelease` @
    `c447f0fea7`), emitting `h0_ladder`/`mb_ladder` factors (fit error $\pm 1.01$; $0.3$ variant scatter separate),
    cross-checked by factorised ladder M1b, plus Pantheon+ (1701) and H0DN FITS; establishes baseline tier coherence.
  - *Commits:* (1) Pure FITS image header data unit (HDU, `BITPIX -32/-64` big-endian) and comma-separated values (CSV)
    readers (reject Git Large File Storage [LFS] pointers, NaN/Inf, asymmetric $C$); per-row `MAX_EVAL_STEPS` +
    transcendental cache. (2) `validated_ldlt` (shifted-factor SPD + directed-rounding dot products), affine dual
    certificate, scope-pack cache, untrusted `f64` screener. (3) `fit ... := by validated_gls` + emitted v1 factor
    (`AuditBody.emitted_artifacts`, `src/check.rs:94`, `pin`) + row-ID `DataLeaf` overlap gate. (4) `plumb-hubble` M1,
    M1b, Pantheon+/H0DN T2 modules.
  - *Triad:* Pass: R22 FITS certified within $0.001\text{ km/s/Mpc}$; M1b matches M1. Conflict: `lstsq_results.txt`
    ($H_0 = 73.32$) rejected by normal equations. Refusal: LFS pointer / non-SPD $C$; $w_0 w_a$ on R22 $y$ (baked-in
    $q_0 = -0.55$); R22 + Pantheon+ HF row overlap; mixed Nov-2021 / `.dat` versions.
- **K4 — Claim-grade scoring.**
  - *Certifies:* Licensed `Explains@T` verdicts and size-2 census (S2).
  - *Commits:* (1) Fit-optimality certificate (affine Schur/dual; interval Newton / box cover $\le 4$ nonlinear) +
    $\Delta\chi^2 \le q$ confidence-box enclosure. (2) Prequential obligation ($\ge \ln(N_q/\alpha)$) + sealed
    `prediction` receipts (Gaia DR4, DESI DR3, JWST).
  - *Triad:* Pass: S0(c) planted truth clears $\ln(N_q/\alpha)$. Conflict: tuned accommodation gives $G_{\mathrm{lo}}
    \le 0$. Refusal: reordered prequential blocks or unlocked holdout.
- **K5 — T3 backend protocol *(finalists only, $\le 10$)*.**
  - *Certifies:* Version-pinned CLASS/CAMB + full CMB likelihood runs with published code-discrepancy bounds, tagged
    **backend-evaluated**, never kernel-certified.
  - *Commits:* External backend manifest + import carrying code/precision/discrepancy ledger + profile-vs-Bayesian
    divergence check (`NonIdentifiable`).
  - *Triad:* Pass: $\Lambda$CDM baseline matches locked $r_d, \theta_*$. Conflict: high-$\Delta N_{\mathrm{eff}}$
    excluded by damping tail. Refusal: unpinned backend; divergent EDE profile vs Bayesian summaries → `NonIdentifiable`.

## 10. Do-not-build list

Do **not** build inside Plumb: (1) MCMC, nested sampling, Hamiltonian Monte Carlo (HMC), or Bayesian evidences; (2) a
general nonlinear optimiser in the kernel (B&B stays at $\le 4$ nonlinear parameters); (3) Boltzmann or recombination
partial differential equation (PDE) solvers; (4) SALT/BBC/photometry pipelines, hierarchical models, or emulators in
the trusted path; (5) posterior samples, KDEs, or opaque likelihood handles as stacked results; (6) free-function $E(z)$
candidates; (7) theory generation, LLM calls, schedulers, databases, or leaderboards inside Plumb; (8) plausibility
ranking or "% verified" scores; (9) candidate-authored scopes or thresholds; (10) automatic covariance repair; (11)
brute-force search over all assumption combinations; (12) new semantic JSON schemas; (13) `interface`/`reduction`
auto-discovery before one hand-run swarm round.

## 11. Expectation management

The realistic yield of the swarm is a **certified catalogue** of known resolution classes plus **coverage gaps**:
shrinking $r_d$ by $\sim 4\%$, shifting $M_B$ by $0.14\text{–}0.19\text{ mag}$, late-time $H(z)$ paired with SN
cross-calibration (size 2), or a local void. Likely genuinely new outputs are: the **H0DN all-cores result**; the
**systematics-conspiracy number**; a **neutral SH0ES-vs-CCHP sample-selection certificate**; and a **census complete
relative to the registered candidates and knobs** with mock-calibrated error rates. New physics is unlikely, and
[README.md](README.md) says so plainly. The early-dark-energy dispute lives in full CMB likelihoods (T3 only), so Plumb
cannot settle it.

## 12. Decisions (owner-delegated, 2026-11-30)

The owner delegated these calls to the judge. They are binding until revisited.

1. **Swarm headline.** The swarm phase claims a *certified catalogue* of resolution classes, the *coverage gaps*
   (classes no ingestible observation can kill) and the *mock-calibrated error rates* of the loop. It does not claim
   new physics. An `Explains@T` result is reported as a candidate for scrutiny, not as a discovery.
2. **SH0ES R22 (M1).** Runs as a parallel track to K1/S0. The swarm at T1 doesn't need it, but it is **required before
   the flagship is shown publicly**, because credibility with ladder practitioners rests on re-deriving R22 from bytes.
3. **Thresholds.**
   - `Contradicted` is claimed at a 5σ-equivalent budget.
   - 3–5σ is reported as a *tension*, never as a conflict.
   - `NotContradicted@T` requires every pre-registered block to be under 3σ at one shared witness.
   - Cores and hitting sets are reported at both 3σ and 5σ.
   - The campaign family-wise α is 0.01, so `Explains@T` needs a held-out log-score gain ≥ ln(N_q/0.01).
4. **Workflow.** There are no PRs. Each roadmap item is a sequence of one-claim commits pushed straight to Plumb
   `main` by whichever session does the work, each with its pass/conflict/refusal fixtures. K0–K5 are requirements
   folded into Plumb's own development order, not a separate branch of work.
5. **Timing.** The flagship is **parked until Plumb is close to finished**. Until then this document is a
   requirements input: Plumb design decisions should be checked against it (verdict semantics, factor form, tiers,
   performance targets, the do-not-build list). No ladder modules, data fetches or swarm runs happen before that.

---

## Appendix: Verification log (`main` @ `d781ffe`, 2026-11-30)

Reproduced against read-only Plumb `main` @ `d781ffe6dfb6c3c380d40d0e8250e3dbc336b595` (2026-11-30, clean tree; built
via `git archive` in a temp dir; `plumb validate` passed: 18 `std` / 3 artifacts / 10 findings; 12 `examples` / 9
artifacts / 47 findings).

| Claim / hole | Status | Evidence on `d781ffe` |
| --- | --- | --- |
| K0 #1: Invented measurement, `accept chi2 <= 1000` passes | **VERIFIED · STILL-OPEN** | `src/check.rs:232`, `resolve.rs:295`; scratch `my_h0 = 70 ± 5` → `compared` (`chi2 = 0`, 2 ms). |
| K0 #2: `fudge` param ledger identical to $\Lambda$CDM | **VERIFIED · STILL-OPEN** | `consistency.rs:1307`, `ledger.rs:273`; `H0 + fudge` → `compared` (`chi2 = 5.47`, 4 ms), exact 9-assumption match. |
| K0 #3: Unchecked `grants` & BAO grant leak | **VERIFIED · STILL-OPEN** | `ledger.rs:126-162`, `compare.rs:2050-2077`; fake grant unblocks `planck_2018_rd` (`chi2 = 64/169`); `planck_vs_shoes_h0` leaks `regime.template_near_fiducial`. |
| K0 #4: Total-$\chi^2$ dilution in DESI+SH0ES | **VERIFIED · STILL-OPEN** | Now **committed** (`std/cosmology/hubble_ladder.plumb:44-48`): `chi2.hi = 23.8306 <= 25` at midpoint $(69.7, 147.0, 0.288)$; SH0ES pull $3.307\sigma$ ($\chi^2 = 10.94$), DESI $12.78$. *(Comment's `chi2 < 23` unestablished.)* |
| K0 #5: `Compared` $\chi^2$ stops at budget (not min) | **VERIFIED · STILL-OPEN** | `consistency.rs:917,1136,1427-1433`; obs $1 \pm 1$ on $[0,10]$, budget 20 → `chi2 = 16` at $x = 5$ (true min 0). |
| K0 #6: Planck $H_0$ & $r_d$ zero cross-covariance | **VERIFIED · STILL-OPEN** | `std/cosmology/cmb_bao.plumb:19-29`, `hubble_ladder.plumb:35`, `graph.rs:602-614` (distinct `LiteralOrigin` leaves). |
| K0 #7: `plumb check` ignores stale workspace lock | **VERIFIED · STILL-OPEN** | `src/loader/mod.rs:458-461,494-508`; edited locked module → `lock --check` exit 2, `check` exit 0. |
| K0 #8: Selective-import closure & flat namespace | **VERIFIED · STILL-OPEN** | `resolve.rs:101-139,252,282`; `import rungs (cal_a)` → `P0120`; `compare c` vs `std.core::c` → `P0121`. |
| K0 #9: Single minimal core only | **VERIFIED · STILL-OPEN** | `consistency.rs:1236-1305`; 2-core fixture `{a1,a2},{b1,b2}` returned only `b1,b2`. |
| K0 #10: Search-cost cliff & absolute-SI quadrature | **VERIFIED · STILL-OPEN** | `consistency.rs:25,1133`, `num.rs:825`, `claims.rs:738`; midpoint 0.53 s, wide $r_d$ 13.5 s, budget 23 $>30\text{ s}$, T0 edge 50.6 s; dimensionless `recombination.plumb` 0.32 s vs SI integral $>8\text{ s}$ timeout. *(Fable's 74 s / $>9.5\text{ min}$ exact durations **UNVERIFIED**; cliff verified.)* |
| Planck–SH0ES conflict $\chi^2 \ge 24.596$ | **VERIFIED** | `hubble_ladder.plumb:35` (`73.04 ± 1.01` vs `67.36 ± 0.54`): `chi2_min.lo = 322624/13117` ($\approx 24.5959$), core `[planck_2018_h0, shoes_2022_h0]`, minimal proved. With total error `1.04`: `80656/3433` ($\approx 23.4943$). |
| $\chi^2_{\min} \in [12, 12.55]$ for T0 $M_B$-vs-$r_d$ | **VERIFIED** | Opus §2.3 scratch on `d781ffe`: budget 9 → conflict (`9.0382`, 4.9 s), budget 12 → conflict (`>12.0000`, 50.6 s), 4-core minimal proved; budget 12.55 → `compared` (`chi2.hi = 12.5380`, 3.5 s). |
| Hygiene: `emitted_artifacts`, `predecessor`, `audit` alias, `compare_receipts`, `bell_local_bound` / unit space | **VERIFIED · STILL-OPEN** | `src/check.rs:94`, `runner/mod.rs:124`, `bin/plumb.rs:35`, `evaluate/mod.rs:106,126-182`, `report/mod.rs:39`. |
| `research/05` R1–R3, R7, R14, C0, `std/` gaps | **FIXED-SINCE** | Closed in `45d6b20`–`d781ffe` (locked `std/`, CLI loader, cycles/aliasing/circularity, affine stacking, `consistency_graph`). |
| Astra `f64` replay (5.75 ms at $n=3492$) & `ldlt_factor` (1.87 s at $n=48$) | **UNVERIFIED** | Reported in `astra.md` on synthetic matrices at `f34b552`; not re-benchmarked here. |
