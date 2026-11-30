# Judgment on the five capability plans

Sources: `astra.md` (kernel and numerics), `sol.md` (statistical semantics), `fable.md` (swarm loop), `opus.md`
(skeptical referee) and `neon.md` (architecture and language). All five ran Plumb at `f34b552` or `d781ffe`.

## Where all five agree (adopt as-is)

1. **Fitting isn't overextension as long as Plumb verifies fits rather than producing them.** Plumb checks
   published summaries (a), certifies fits proposed by external tools (b), and natively runs only a narrow (c):
   exact affine elimination and interval branch-and-bound on ≤4 nonlinear parameters. It never runs (d):
   posteriors, MCMC, nested sampling, evidences, Boltzmann codes or hierarchical models. Fitting becomes
   overreach only if Plumb becomes the *estimator of record*. All five plans say so.
2. **Untrusted proposer, trusted kernel.** External optimisers propose witnesses, GLS solutions and dual vectors.
   The pure kernel decides, and a receipt replays with no external process.
3. **Structure runs first and numbers decide.**
   - Scaling degeneracies, identifiability, conditioning, cycle and data-overlap gates are millisecond kill-switches.
     They give the only "for all" statements, so they retire whole candidate families.
   - Every headline still needs one certified number on pinned data. Otherwise referees answer "Bernal+16 /
     Aylor+19, we knew that".
4. **The joint fit is the meaning; a sequential fit is an optimisation that must be licensed.** Today's conditioning,
   data-leaf aliasing, circular-calibration and validity-domain gates already detect most invalid stacking.
5. **Tiers.**
   - T0 published scalars.
   - T1 compressed likelihoods. This is where the swarm lives.
   - T2 public data vectors.
   - T3 external backends, for finalists only.
   - Pixels and photometry are out of scope.
6. **Speed up the checking of a supplied witness, not the search.** Use validated floating-point linear algebra
   above n ≈ 50–100, content-addressed caching, and parallelism across candidates rather than inside the kernel.
7. **Compatibility and improvement are separate verdicts.** "Explains better" needs a pre-specified, held-out,
   multiplicity-controlled test. In-sample Δχ² or ΔAIC is only a ranking signal.

## Disagreements and rulings

| Topic | Positions | Ruling |
|---|---|---|
| **What a stacked result carries (D3)** | Opus: Gaussian compression only. Fable: affine-Gaussian-plus-box factor with a Fisher block and a Gaussianity-defect bound. Neon: the same plus 1D/2D tabulated grids. Astra and Sol: typed likelihood factor, including versioned likelihood handles. | **v1 = Fable's factor form**, which is also what Opus's "named loadings" amounts to. It carries value, covariance, nuisance loadings by canonical symbol, bounded responses (never folded into C), data leaves, ledger, conditioning and validity domain. Fitted outputs add a Fisher block and a defect bound. **No likelihood handles in the trusted path**: they belong to T3 backends. Neon's **tabulated grids are deferred to v2**, for non-Gaussian side probes (TDCOSMO, GW). Until then such probes enter as a bounded envelope or are refused. Nonlinear marginalisation is not offered: where profile and marginal disagree, the verdict is `NonIdentifiable`. |
| **"Not contradicted"** | Opus and Fable: a single shared witness plus *per-block* budgets. Neon: global χ² plus subset Q_DMAP. Others: shared witness. | **One shared witness that meets every pre-registered block budget, with full coverage.** Opus and Fable both showed that a single total budget hides tension. The 13-row DESI + SH0ES network (committed on `main` at `d781ffe`, `std/cosmology/hubble_ladder.plumb`) passes at χ² 23.8 ≤ 25 while carrying a 3.3σ SH0ES pull. |
| **"Explains better"** | Opus: partition tension + Bonferroni Δχ² + predictive surplus + holdout, with an **Accommodation** class. Fable: prequential log-score gain ≥ ln(N_q/α), plus sealed predictions. Neon: ΔAIC with honest k_eff + campaign trial factor + sealed split. Sol and Astra: comparable likelihoods, held-out evidence and multiplicity control. | **Explains@T = NotContradicted, plus a held-out (prequential) log-score gain over the frozen baseline ≥ ln(N_q/α), plus predictive surplus**: every new parameter must stay constrained when the conflict-core observations are removed. Candidates that fail the surplus test are labelled **Accommodation**, with the assumption set they relabel. This matters because any one-parameter knob placed between the ladder and the CMB recovers about 23 χ², which beats Bonferroni at 10⁴ candidates. ΔAIC and Δχ² are used for ranking only. |
| **When the swarm starts** | Opus: after the golden result, R22 and a counter-constraint coverage gate. Fable: after the first result, a scope-as-referee step and mock-universe calibration. Neon: at its M3. | **Combine Fable and Opus.** The order is: first real result (F1), then the scope-as-referee contract (K1), then mock-universe calibration (S0), then the coverage gate, and only then the census (S1). A swarm at T0 generates junk, because the observations that would kill candidates aren't in the scope. |
| **Is R22 (T2) needed before the swarm?** | Opus: yes. Fable: no, T2 comes after the census. | **Run it in parallel.** The swarm at T1 doesn't need T2, but the flagship's credibility with SH0ES people does. The data-scale track (readers, validated LDLᵀ, GLS certificate) is independent infrastructure. |
| **Latency targets** | Ranges are close. | **T0 ≤ 50 ms. T1 ≤ 1 s to check a witness and ≤ 10 s to certify (p50). T2 ≤ 60 s on a warm scope pack. T3: hours, run externally.** Add Opus's untrusted f64 screener that discards junk (marked "screened, uncertified") and Fable's scope pack: data-side factorisations and baseline minima computed once per scope. |
| **Tier promotion** | Opus and Fable: promotion is forced by the conditioning gate. Others: by validity, margin and coverage. | **Forced.** A candidate blocked on an observation's conditioning must face that observation one tier deeper. Being blocked never excuses it. Moving up also requires NotContradicted at the current tier. |

## Verified holes to close before anything is called a result (K0)

Two or more agents found each of these, mostly by running code:

1. **A candidate referees itself.** It writes its own `compare`, `accept` and observables. An invented measurement
   with `accept chi2 <= 1000` passed (Fable).
2. **Free parameters are invisible.** A `fudge` parameter passed with a ledger identical to ΛCDM's (Fable).
3. **Grants are unchecked promises.** Monolithic `grants` also leak BAO premises into findings that don't involve BAO
   (Fable, Neon).
4. **A total χ² budget dilutes tension** (Opus, Fable).
5. **The χ² on a `Compared` finding is not a minimum.** Search stops at the budget, and there is no two-sided χ²_min
   enclosure (Opus, Fable).
6. **The Planck H0 and Planck r_d inputs in the `d781ffe` ladder network come from one fit**, but enter with zero
   cross-covariance (Sol).
7. **`plumb check` ignores a stale workspace lock** (Fable).
8. **Selective import closure, and a flat namespace** (Neon, Opus).
9. **Only one minimal core is returned.** Claims of the form "no X in every core" need *all* minimal cores (MARCO
   enumeration) and assumption hitting sets (Opus).
10. **There is a search-cost cliff.** A 3-parameter fit takes 1 s with narrow boxes and 74 s with a wide r_d box. A
    4-parameter module did not finish in 9.5 minutes (Fable, Neon).

## Integrated roadmap

- **K0: close the referee holes** (≈1 week). Items 3–8, the observable-group all-cores part of 9, and the witness-first and relative-quadrature part of 10, each with pass/conflict/refusal fixtures. Items 1–2 close structurally in K1, and the assumption hitting sets of item 9 close in K2 (correction from Neon's verification pass).
- **F1: first real result.** M_B vs r_d at T0, then at T1, with r_d *computed* by relative-tolerance quadrature
  from BBN ω_b + θ*.
  - The claim: each triple of {ladder M_B, uncalibrated SN shape, DESI DR2, early r_d} is consistent and all four
    are not.
  - It comes with all minimal cores, assumption hitting sets and a frozen scope.
  - This is the first publishable receipt. Opus already reproduced it at T0 on `main`: χ²_min ∈ [12, 12.55] at
    1 dof.
- **K1: scope as referee.** The swarm is safe to run once this lands.
  - Scopes apply to candidates.
  - Candidates may swap, free and relax, but never write data, obligations or budgets.
  - Candidate-invented assumptions are quarantined.
  - A complexity ledger counts numeric literals as parameters.
  - Witnesses can be imported as artifacts.
  - A versioned verdict receipt carries `next_action`, with attempt chains.
- **S0: mock-universe calibration**, run by an external orchestrator. Three mock scopes: no tension, a planted
  0.15 mag anchor offset, and a 4% r_d shrink. This measures the loop's false-discovery rate and power, and is
  publishable on its own.
- **K2: variants and relaxations.** `variant … swap/free/relax`, declared `relaxable` knobs, hitting sets over those
  knobs, and Opus's counter-constraint coverage gate.
- **S1: one-knob census at T1.** The swarm becomes useful here.
  - The deliverable is a certified catalogue: Contradicted, Uncovered, NotContradicted, Accommodation, Explains.
  - It also lists coverage gaps: resolution classes no ingestible observation can kill.
- **Parallel track, M1 and T2:** FITS/CSV readers, validated-float LDLᵀ, scope-pack cache and the f64 screener,
  then a GLS certificate and emitted factors. This yields R22 re-derived from bytes and `h0_ladder` / `mb_ladder`
  emitted as factors.
- **K4: claim-grade scoring.** Fit-optimality certificate, prequential obligation and sealed predictions for future
  releases.
- **K5: T3 backend protocol** (Boltzmann) for at most ~10 finalists. Results are recorded as backend-evaluated,
  never as kernel-certified.

## What not to build (union of the five lists)

- MCMC, nested sampling or evidences.
- A general optimiser in the kernel (branch-and-bound stays at ≤4 nonlinear parameters).
- Boltzmann or recombination solvers.
- SALT/BBC/photometry pipelines, hierarchical models, or emulators in the trusted path.
- Posterior samples, KDEs or opaque likelihood handles as stacked results.
- Free-function E(z) candidates.
- Theory generation, LLM calls, schedulers, databases or leaderboards inside Plumb.
- Plausibility ranking or "% verified" scores.
- Candidate-authored scopes or thresholds.
- Automatic covariance repair.
- Brute-force search over all combinations of assumptions.
- New semantic JSON schemas.
- `interface`/`reduction` auto-discovery before one hand-run swarm round.

## Expectation management

The realistic yield of the swarm is a **certified catalogue** of the known resolution classes, plus a list of
**coverage gaps**. The classes: shrink r_d by ~4%; shift M_B by 0.14–0.19 mag; late-time H(z) together with SN
cross-calibration (size 2); a local void. The likely new outputs are:

- the H0DN all-cores result;
- the systematics-conspiracy number;
- a neutral SH0ES-vs-CCHP sample-selection certificate;
- a census that is complete relative to the registered candidates and knobs.

New physics is unlikely, and the README should say so. The fight over early dark energy lives in the full CMB
likelihoods, which are T3 only, so Plumb can't settle it.

## Open questions for the owner

1. Is "certified catalogue + coverage gaps + mock-calibrated error rates" an acceptable headline for the swarm phase?
2. Run R22 (M1) in parallel with K1/S0, or strictly before the swarm, as Opus wants?
3. Thresholds: report at both 3σ and 5σ? And which campaign α?
4. K0 touches Plumb `main` while other sessions are committing. Who owns those PRs?

**Resolved 2026-11-30:** the owner delegated all four. See ROADMAP.md §12. In short: yes to the catalogue headline;
R22 runs in parallel but is required before any public showing; 5σ for Contradicted, 3σ for block budgets, campaign
α = 0.01; no PRs (one-claim commits straight to `main`); the flagship is parked until Plumb is close to finished.
