# Hubble Paper & Project Direction (Maintainer Notes)

**Purpose of this note:** Clarifies the overarching scientific goal of `plumb-hubble` and Paper II (`../plumb-papers/hubble/main.tex`) before the next major revision. Do not treat the current baseline-ladder paper draft as the final scope of the paper.

## Why the current draft does not yet tell the whole story

Right now, `../plumb-papers/hubble/main.tex` reads primarily as a standalone re-verification of the standard Hubble tension and a handful of familiar alternatives. Cosmologists already know the Hubble tension is real and have already performed thorough statistical analyses of the baseline datasets; re-establishing the baseline clash is **only the starting point**, not the main contribution.

## The actual point of `plumb-hubble` and the paper

The real goal is to demonstrate a **Lean-style "compile-to-validate" framework for physics** at scale across the Hubble-tension literature:

1. **Stage 1 — Calibrated Observational Backbone (current state):**
   Build one reusable, locked observational framework containing all primary datasets, full covariances, shared nuisances, bounded systematic intervals, and explicit model assumptions (SH0ES R22, early CMB + DESI DR2 inverse ladder, CCHP same-host differentials, H0DN, DES-Dovekie, SH0ES-disjoint Pantheon+, Union3, chronometers, globular clusters, distance duality, DESI growth, Timescape, and local voids). This stage proves the referee backbone is scientifically accurate and reproduces standard results honestly.

2. **Stage 2 — Large-Scale arXiv Proposal Triage (next phase, not yet run):**
   Gather a broad corpus of proposed Hubble-tension solutions from arXiv. For **each** paper's proposal, we only write a single `.plumb` file describing the new physics being proposed and push it through the exact same frozen observational framework. The framework then mechanically triages the literature into:
   - **Fails to compile / Eliminated:** Proposals that do not establish what they claim because they lack a bridge to a direct observable, silently violate an assumption of a compressed dataset, rely on circular/overlapping data, or break counter-constraints elsewhere in the ladder.
   - **Surviving / Open:** Proposals that actually compile and clear the current observational backbone—alongside the exact additional assumptions they had to declare or the remaining tests (e.g., full CMB damping tail, non-FLRW BAO transfer, sky-masked velocity likelihoods) still required to settle them.

## Core user mental model ("must compile to be validated")

Just as Lean will not compile a mathematical proof until every lemma and type checks out:
- The **burden of compilation is on the author** (human physicist or AI agent) proposing a new-physics solution.
- Unless the candidate `.plumb` file compiles and passes against the shared observational backbone, the proposed resolution is **not formally validated**.
- If getting a proposal to compile requires dropping an assumption, relaxing a systematic, or combining it with another mechanism, the compiler forces every such dependency to be stated explicitly rather than hidden in prose.
