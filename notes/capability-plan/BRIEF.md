# Capability sweep brief: what must Plumb be able to do for the Hubble-tension flagship and a theory swarm?

You are one of five independent planners (Astra, Sol, Fable, Opus, Neon). Each answers the same question with a
different emphasis. A judge then compares the five plans, so answer every required decision explicitly, even
outside your emphasis.

## The question (from the project owner, a cosmologist with a PhD in SN Ia cosmology)
Plumb (/home/szymon/Projects/plumb) is a Lean/Mathlib-inspired verification language for physics. The flagship
study (/home/szymon/Projects/plumb-hubble) is formalizing the full distance ladder and the Hubble tension. It has to
be genuinely capable, because the end goal is this: **once built, a swarm of AI subagents proposes candidate theories
or systematics explanations, and each is automatically verified against all the observations. The search continues
until we find candidates that no existing observation contradicts, or that explain existing data better.**

The owner is unsure about:
- **What Plumb must be capable of:** what has to be sped up; what kind of fitting, parameter passing between modules,
  simultaneous fitting, and fixing/freezing parameters it needs.
- **Fitting:** whether doing fitting at all is overextending Plumb, and whether it should instead stay closer to
  theoretical limitations (consistency, bounds, structure).
- **A progressive strategy:** first rely on published summaries plus explicit assumptions. Once candidates stop
  breaking at that level, fit progressively more fully to everything.

Make a judgment.

## Read first (all local)
- /home/szymon/Projects/plumb: AGENTS.md (non-negotiable rules: pure core, .plumb all the way up, triad fixtures,
  bounded ≠ covariance, reuse external ecosystems), docs/, std/, examples/, src/ (especially src/evaluate/*,
  src/syntax/*, src/loader, src/runner), and `git log` (it is moving fast: commits 45d6b20, cc59863, 23f3ec7 and
  f34b552 landed today: lockfile, real std, consistency graph + minimal conflict cores, unified dependency graph,
  affine observable stacking). Build and run it: `cargo build`, `cargo run --bin plumb -- --help`, and
  `plumb check <file>` on throwaway files in YOUR OWN temp dir.
- /home/szymon/Projects/plumb-hubble: README.md; research/01–05 (physics, data, systematics; 05 is a Plumb gap
  analysis written against an OLDER commit, so re-verify it); notes/prior-design-sweep-2026-11-30.md (an earlier
  multi-agent design: PremiseGraph, fix/pin/free/variant, untrusted fitters + trusted kernel with dual certificates
  and branch-and-bound, interfaces/reductions, agent audit loop; also partly superseded by today's commits);
  notes/neon-style-advice.md.

## Constraints
- **READ-ONLY on both repos**, except your single output file. Other agents are committing to plumb right now.
  Don't edit, commit, create branches or touch worktrees. Scratch experiments go in your own temp dir.
- Today is 2026-11-30. Physics/data facts are in research/; don't redo that research.

## Required output
Write ONE file: /home/szymon/Projects/plumb-hubble/notes/capability-plan/<your-name-lowercase>.md, at most ~450
lines, with these sections in this order:

1. **Decisions.** A table: decision | your position | confidence (low/med/high) | one-line rationale. Cover at least:
   - D1 Scope of inference: (a) checker over published summaries only; (b) certify external fits (untrusted proposer,
     trusted kernel); (c) native fitting/profiling inside the kernel; (d) full-likelihood hierarchical inference
     inside Plumb. Which tier(s), and is fitting overextension?
   - D2 Theoretical/structural results (scaling degeneracies, identifiability, bounds, dual infeasibility
     certificates) vs numerical fits: how much weight each gets.
   - D3 Parameter passing between modules: what a stacked result carries (point + covariance? Gaussian compression?
     Fisher? full posterior samples? likelihood handle?). How fix/free/pin/profile/marginalise work across modules.
   - D4 Simultaneous (joint) fitting across rungs/probes vs sequential stacking: when each is legitimate, and how
     Plumb detects when sequential stacking is invalid.
   - D5 Progressive-fidelity tiers: define the tiers concretely for the Hubble case (e.g., T0 published H0/M_B/r_d
     summaries; T1 compressed likelihoods (h·r_d, θ*, ω_b); T2 public data vectors (R22 y,L,C; Pantheon+; DESI);
     T3 pixel/photometry level, out of scope?). Also the promotion rule for a candidate moving from tier to tier.
   - D6 Performance: what must be sped up, with concrete latency targets for one candidate audit at each tier, and
     how (validated float LA, caching by content hash, incremental re-evaluation, parallelism).
   - D7 Swarm interface and verdict semantics: what a swarm agent submits, what comes back, and how "not
     contradicted" and "explains data better" are defined rigorously (model comparison with honest DoF; look-elsewhere
     / multiple-testing across thousands of swarm candidates; held-out validation; anti-gaming).
   - D8 What NOT to build (an explicit do-not-build list).
2. **Current state.** What on today's `main` already supports this, with file:line references and anything you
   verified by running it. Correct research/05 where it is stale.
3. **Your design** for your emphasis area, in depth (syntax sketches in .plumb welcome).
4. **Roadmap.** Ordered milestones tied to the Hubble flagship (each a few one-claim PRs), with the first real
   scientific result as early as possible, and the point at which the swarm becomes useful.
5. **Risks and open questions.**

Final reply: a 10-bullet summary of your positions.
