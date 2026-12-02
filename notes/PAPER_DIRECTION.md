# Hubble Paper & Project Direction (Maintainer Notes)

**Purpose of this note:** Clarifies the overarching scientific goal of `plumb-hubble` and Paper II (`../plumb-papers/hubble/main.tex`) before the next major revision. Do not treat the current baseline-ladder draft as the final scope of the paper.

## Why the current draft does not yet tell the whole story

Right now, `../plumb-papers/hubble/main.tex` covers only the baseline ladder and a handful of familiar alternatives (intro, data, early, local, SNe, independent probes, conclusions—with no triage section yet). Cosmologists already know the Hubble tension is real and have already analyzed the baseline datasets; re-establishing the baseline clash is **only the calibrated starting point**, not the main contribution.

## The actual point of `plumb-hubble` and Paper II

The real goal is to demonstrate a **Lean-style "compile-to-validate" referee for physics** on a real, contentious literature—starting with the Hubble tension as our first proof-of-concept domain (before repeating the same pattern on recent papers across other physics fields):

1. **The Observational Backbone (built, needs migration & consolidation):**
   Encode the observational network once—with byte-pinned releases, covariances, shared nuisances, bounded systematic intervals, and explicit model assumptions—as **one canonical, data-disjoint primary scope** (`hubble.backbone`, with zero `open` lines) paired with internally disjoint **auxiliary/holdout scopes** (`hubble.ladder_paths`, `hubble.sn_system`, `hubble.local_matched`, `hubble.growth`, `hubble.independent`, `hubble.local_structure`).
   - *Honest current state:* The repo currently holds calibrated, partly compressed scopes and 15 pilot audits pinned to an older Plumb commit (`4224fb2`), split across 9 separate scopes. Consolidating into one locked primary backbone (and migrating to current Plumb `HEAD`, plus native raw SH0ES R22 / H0DN GLS checks) is the immediate prerequisite before triage begins.

2. **Literature Triage on Real arXiv Papers (the main contribution):**
   Take a pre-registered corpus of proposed Hubble-tension solutions from arXiv. For **each** paper, write **one self-contained `.plumb` file** specifying the proposed mechanism within the referee's declared roles, licensed reductions, and executable scope, and push it through `plumb audit` against the exact same frozen backbone. The referee produces a full, honest verdict taxonomy—never conflating static compilation/refusal errors with completed audit verdicts:
   - **Not a definite candidate** (excluded before encoding, logged with IDs: reviews, free-function $E(z)$, no parametrized model).
   - **Refused (encoding QA)** (exit 2: type/unit/axis or candidate-quarantine errors `P0341`/`P0342`/`P0343`, fixed and logged—not a scientific verdict).
   - **Contradicted** (`contradicted`, with all minimal conflict cores at $3\sigma$ and $5\sigma$ and full assumption ledger). **Headline metric:** how often the killing block lies *outside* the paper's own dataset list ("killed by an unused counter-constraint").
   - **Uncovered** (`uncovered`), split sharply by `next_action`: `provide_bridge` (`MissingBridge`—the paper does not predict a required observable) vs. `escalate_tier` (`IncompatibleConditioning`—the paper drops an assumption of a compressed block and names the exact deeper tier/observation required, such as the full CMB damping tail or a non-FLRW BAO transfer).
   - **SystematicsLimited** (`systematics_limited`—conflict disappears only inside declared deterministic systematic bounds).
   - **Unconstrained** (`vacuous`—exceeds complexity limits or introduces unused/non-identifiable parameters).
   - **Accommodation** (passes `NotContradicted` but fails predictive surplus: an added parameter becomes unidentifiable once the baseline conflict-core blocks are removed, reported with the assumption/core it relabels).
   - **Surviving (`NotContradicted`)** (one shared witness $\theta^*$ clears every pre-registered per-block $3\sigma$ budget—reported alongside its full `*.cand.*` / dropped-grant assumption ledger, complexity `price`, auxiliary-scope columns, and the open checks still required to decide it).
   - **Unresolved** (`unresolved`—search or precision ran out; never counted as a survivor).

## Making the triage referee-proof

To withstand methodological scrutiny ("how did you pick papers and avoid encoding bias?"):

- **Deterministic controls before any paper is encoded:** (1) baseline $\Lambda$CDM is `Contradicted` on `hubble.backbone`, (2) every leave-one-node-out $\Lambda$CDM triple is `NotContradicted`, (3) anti-gaming canaries (`accept chi2 <= 1000`, `fudge` knob, hidden fitted literal, forged grant, shadowing) are refused, and (4) known accommodations ($z < 0.01$ $M_B$ step, free calibrator-to-flow $\Delta M$) are flagged as `Accommodation`, never survivors.
- **Pre-registered corpus (~75 papers):** Stratified across the 24 landscape classes in `research/04-independent-probes-and-landscape.md` (~3 papers per class) from the Di Valentino+21, Schöneberg+22, and CosmoVerse+25 tables plus a fixed-window astro-ph.CO arXiv query, sampled with a published seed—including the 17 Schöneberg+22 "H0 Olympics" models as an external calibration subset. Never exclude T3-only papers (they belong in `Uncovered → requires T3`).
- **Frozen backbone & dual evaluation:** Commit the exact Plumb commit, `std_lock_sha256`, `plumb.lock`, and scope budgets *before* encoding any candidate. Evaluate each paper both *at-claim* (`--witness` set to the paper's quoted best fit) and *over-box* (the paper's quoted prior / 95% range).
- **Double encoding with steelman rule:** Two independent encoders (different agent instances or models) encode each paper blind to audit receipts, cite every literal's equation/table, resolve ambiguities in the paper's favour (`Contradicted` is conservative), commit hashes before running `plumb audit`, and report inter-encoder agreement and any post-audit revisions via `--parent`.

## Core user mental model ("must compile to be validated")

Plumb is **just the checker**—like Lean or a unit-test suite that physicists and AI agents bash their proposals against:
- The **burden of compilation is on the proposer** (human physicist or AI agent).
- Unless the candidate `.plumb` file compiles and clears the frozen observational backbone, the proposed resolution is **not formally validated**.
- Every dropped assumption, relaxed systematic, or extra mechanism required to compile is forced into the open in the receipt rather than hidden in prose.
- Agents bring their own iteration scaffolds around `plumb audit`; Plumb itself stays small, self-discoverable, and mess-free.
