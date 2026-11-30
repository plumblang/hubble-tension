# plumb-hubble

A machine-checked audit of the Hubble tension, built with [Plumb](../plumb) from public data releases: the local
distance ladder from geometric anchors to SNe Ia, and the early-Universe chain from BBN and the CMB through BAO.

**Status: parked until Plumb is close to finished.** The survey, spec and capability plan are done (`research/01–05`,
[ROADMAP.md](ROADMAP.md)). Until work resumes, ROADMAP.md is a requirements input that Plumb's design decisions are
checked against. The T0 summary ladder already runs on today's Plumb.

## The target result

> Re-derived from byte-pinned public releases, with no published H0 copied in, the local distance ladder (the
> SH0ES R22 3492-row linear fit) and the early-Universe inverse ladder (BBN D/H + CMB θ* + DESI DR2 BAO, with the
> sound horizon r_d computed by certified quadrature) are jointly inconsistent at a threshold frozen before
> evaluation.
>
> Neither SNe Ia nor BAO fix H0 on their own. SNe fix H0 only together with their absolute magnitude M_B, and BAO
> fix only the product H0·r_d. So the conflict is between the calibration of M_B and the calibration of r_d.
>
> Over the declared assumption graph, Plumb lists every minimal conflict core (smallest inconsistent subset of
> inputs and assumptions) and every minimal hitting set (smallest set of assumptions whose removal restores
> consistency). Two examples of the kind of statement it can then certify: late-time H(z) changes alone can't
> dissolve the tension unless the SN survey cross-calibration is dropped too, and the conflict survives every corner
> of the declared bounded-systematics box. Plumb can't say which assumption nature violates. It certifies what each
> proposed fix has to give up.

Two numbers show the structure: DESI DR2 measures h·r_d = 101.54 ± 0.73 Mpc. Combined with the SH0ES H0 of
73.17 ± 0.86, that gives r_d = 138.8 ± 1.9 Mpc, compared with 147.09 ± 0.26 Mpc from Planck under ΛCDM (≈4.3σ,
computed naively from DESI 2503.14738 and SPT 2506.20707 §VI). The H0 tension and the r_d tension are the same
contradiction.

### Why Plumb rather than a notebook

- **Inputs are pinned bytes.** Every input is a sha256-pinned upstream file. Each derived number carries its full
  assumption ledger.
- **Bounds stay out of the covariance.** Deterministic model choices (extinction law, TRGB edge detector, BBN
  nuclear rates, recombination code) are `bounded` systematics, never variance added in quadrature. Results are
  certified over the whole bounded box, not only at its centre.
- **Shared nodes are caught mechanically.** If two "independent" probes share an input, Plumb flags it. Examples:
  FRBs and BAO+BBN both use ω_b, TDCOSMO reuses the uncalibrated SN sample, and flow-corrected masers depend on
  ladder distances.

## Candidate headline claims (in build order)

1. **M_B vs r_d.** From the R22 matrices and the early-Universe chain: each triple of {ladder M_B, uncalibrated SN
   shape, BAO, BBN + θ* r_d} is consistent; all four together are not.
2. **Multi-indicator cores.** In the H0 Distance Network (H0DN, 2510.23823) compared with the combined SPT+Planck+ACT
   CMB result (CMB-SPA), no single indicator appears in every conflict core. Dropping Cepheids, SNe Ia or NGC 4258
   still leaves 2.6–5.9σ. A single fix inside the ladder has to hit something every path shares: the anchors
   together, the Hubble-flow velocities, or the statistical model.
3. **Bounded-box robustness.** SH0ES/H0DN vs CMB is in conflict at every vertex of the declared systematics box,
   while SH0ES vs CCHP (Freedman's Chicago–Carnegie TRGB/JAGB programme) is consistent at every vertex. Every bound
   width cites a published table.
4. **Late-time fixes need two broken assumptions.** In a cosmographic H(z) family, BAO + uncalibrated SNe exclude
   H0 ≥ 72 unless the SN survey cross-calibration is also given up.

## Ladder DAG

```text
LOCAL                                                        EARLY UNIVERSE
Gaia/HST parallax ─┐                                         BBN D/H, nuclear rates ─► ω_b ─┐
LMC/SMC DEBs ──────┼─► Cepheid PL (γ_Z, crowding) ─┐         CMB θ*, ω_c ───────────────────┼─► r_d (z_drag, quadrature)
NGC 4258 maser ────┘   TRGB / JAGB / Miras ────────┼─► SN Ia calibrators ─► M_B            │        │
                                                   │                        │               │        │
                                                   │                        ▼               │        ▼
                                                   │      uncalibrated Hubble-flow SN ◄──► DESI DR2 BAO (H0·r_d)
                                                   │      shape E(z), peculiar-velocity              ▲
                                                   │      corrected                                  │
                                                   └──────────── H0 = f(M_B) ═══ conflict ═══ H0 = g(r_d)
                                                                                                     │
                                       late-time H(z) (ΛCDM, w0wa, cosmography) enters BAO and θ* ───┘
```

M_B and r_d meet at the uncalibrated SN + BAO bridge. Independent probes (TDCOSMO lensing time delays, GW sirens,
MCP megamasers, SBF, SN II, FRBs, cosmic chronometers) attach as side inferences, with their shared nodes declared.

## Data traps already found

Each one is pinned and declared, never silently fixed.

- **q0 = −0.55 and j0 = 1 are baked into the SH0ES data vector y**, in the Hubble-flow rows 3215–3491. Testing a
  non-ΛCDM H(z) means rebuilding those rows from m_B and z, or using the M_B form, so a w0wa bridge on R22 must come
  out blocked.
- **Two release files look like answers but aren't the paper's fit.**
  - `lstsq_results.txt` gives H0 = 73.32, not the paper's 73.04. It's the prior centre, not the solution.
  - The Nov-2021 y vector and the later `Pantheon+SH0ES.dat` are different versions: they differ by up to 0.055 mag
    on calibrator rows.
  - We pin one version.
- **Some covariances fold model choices into Gaussian variance.** Pantheon+ STAT+SYS and DESI's BAO systematics
  both do this. Each is declared as a statistical-model assumption and split by systematic group where the files
  allow.
- **The released DESI DR2 covariance doesn't match Table IV of the paper.** The LRG3+ELG1 D_M/r_d error is 6%
  larger. We pin one and never mix them.
- **"CMB" combinations can already contain BAO.** P-ACT-LB (Planck+ACT+lensing+DESI BAO) includes DESI, so adding
  DESI again double-counts it.
- **The BBN nuclear-rate choice moves ω_b by ~3σ** (Cooke+2018). It is a bounded model choice, not noise.
- **Gaia data releases supersede anchors.** A new Gaia release (DR4 is the first) must supersede every Milky Way
  parallax pin as a new revision, never as an edit in place.

## What this cannot establish

- **Which fix is true.** Ranking hitting sets by physical plausibility is a prior, not a theorem.
- **Undeclared systematics.** Cores are minimal only relative to the declared assumptions. Analyst-choice spread is
  real: the CosmoVerse TRGB challenge (2611.05468) found a spread 3.4× the quoted errors.
- **Upstream pixels and simulations.** HST/JWST crowding photometry, BBC bias simulations, lens kinematics and GW
  calibration are not re-derived. The released matrices and budgets enter as named upstream assumptions.
- **Full CMB likelihoods.** Compressed (θ*, ω_b, ω_c) priors certify ΛCDM/r_d bookkeeping. Damping-tail, A_L and
  extended-model (e.g. early dark energy) adjudication need Boltzmann codes behind a versioned backend. Where
  profile and Bayesian summaries disagree, Plumb reports non-identifiable.
- **Bayesian evidences.** From summaries, Plumb can give naive Nσ, Gaussian parameter differences and bounded worst
  cases, but not evidences.
- **The choice of threshold.** Thresholds and metrics are pre-registered in a frozen `scope`, and cores are
  reported at both 3σ and 5σ.
- **New physics from a theory swarm.** Automated candidate screening is expected to yield a certified catalogue of
  known resolution classes plus coverage gaps, not new physics.

## Milestones

| | What gets certified | Plumb capabilities needed |
| --- | --- | --- |
| **K0** | Referee holes closed: enforced workspace locks, leak-free ledgers, non-diluted per-block checks, two-sided χ²_min enclosures, and observable-group all-cores. | workspace module-pin check; selective-import closure & namespacing; bridge-scoped grants; Planck (H0, r_d) covariance fix; per-block budgets & partition Δχ²; χ²_min enclosures; per-observable `Uncovered`; relative quadrature tolerance; all-cores enumeration |
| **F1** | First publishable receipt: M_B vs r_d at T0, then T1 (BBN ω_b + CMB θ* + DESI DR2 with r_d by certified quadrature) — every triple consistent, all four inconsistent, with all minimal cores and hitting sets. | witness-first checking and memoised quadrature panels for T1 nonlinear checks |
| **K1** | Scope as referee: candidates can swap, free, and relax, never alter data, obligations, or budgets; swarm becomes safe to run. | parameterised `scope ... for T`; `plumb audit`; candidate whitelist and assumption quarantine; complexity ledger with literal counting; witness artifact import; `audit_body/v2` with `next_action` and attempt chains |
| **S0** | Mock-universe calibration (null ΛCDM, +0.15 mag anchor offset, −4% r_d shrink) measuring false-discovery rate and power before touching real claims. | external orchestrator MVP and canary suite (runs against K1) |
| **K2** | Variants, relaxations, and counter-constraint coverage: exhaustive hitting sets over declared relaxations, minimal systematic stretch factors, and H0DN / bounded-box / late-time claims. | `variant ... swap/free/relax`; consequence closure; declared `relaxable` knobs and minimal-scale solver; relaxation hitting sets; predictive-surplus (`Accommodation`) and counter-constraint coverage gates |
| **S1** | One-knob census at T1: certified catalogue across Contradicted, Uncovered, NotContradicted, Accommodation, and Explains, plus explicit coverage gaps; swarm becomes useful here. | frozen T1 scope and blind holdout (runs against K2) |
| **M1 / T2** *(parallel track)* | SH0ES R22 (3492 rows, 47 parameters, 3492² covariance) re-derived from raw FITS bytes, emitting `h0_ladder` / `mb_ladder` factors (cross-checked by factorised M1b), plus Pantheon+ and H0DN T2 ingestion. | FITS/CSV readers; per-row eval budget; validated floating-point LDLᵀ; scope-pack cache and f64 screener; GLS fit certificate; emitted factors; row-ID data-leaf overlap gate |
| **K4** | Claim-grade scoring: licensed `Explains@T` verdicts, size-2 census (S2), and sealed predictions for future releases (Gaia DR4, DESI DR3, JWST). | fit-optimality certificates and confidence-box enclosures; prequential log-score obligation; emitted sealed predictions |
| **K5** | External T3 backend protocol (Boltzmann / full CMB likelihoods) for at most ~10 finalists, recorded strictly as backend-evaluated, never kernel-certified. | versioned backend manifest and discrepancy-bound ledger; profile-vs-Bayesian `NonIdentifiable` gate |

Full definitions, anti-gaming rules, latency targets, and commit-by-commit details are in [ROADMAP.md](ROADMAP.md).

## Layout and relationship to Plumb

```text
research/   survey notes: anchors, SNe Ia, early Universe, independent probes, Plumb gap analysis
notes/      working notes (neon-style-advice.md: framing and .plumb style conventions)
ladder/     .plumb modules, one rung or dataset per file (anchors/, cepheids/, trgb/, sn/, early/), plus
            shared.plumb (cross-rung nuisances only) and tension.plumb / scopes/ (audits)
data/       raw/<source>/<upstream filename>: byte-identical, sha256-pinned in plumb.lock, fetched by scripts/fetch.py
receipts/   golden receipts per milestone, never overwritten
```

This repo uses Plumb the way a scientist would and is not part of it. A module moves into `plumb/std` only after its
receipt is golden and it has been reviewed, and then as a new locked revision. Large upstream files (the 48.8 MB
SH0ES covariance, the Pantheon+ covariances) are pinned and fetched, never committed.
