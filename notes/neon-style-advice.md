# Style & Framing Advice for `plumb-hubble`

## 1. Framing the Headline Claim

### Which single headline claim lands hardest?
Lead with **data-to-hitting-set certification of the $M_B$-vs-$r_d$ structure** (Golden Claim 1, backed by the raw SH0ES R22 `y = Lq` re-derivation in M1 and certified-quadrature $r_d$ + DESI DR2 in M2), with **H0DN multi-indicator cores** (Claim 2) and **bounded-box robustness** (Claim 3) as the two follow-on punchlines.

Why this one over the others:
- Working cosmologists already know "$M_B$ vs $r_d$" analytically (Bernal+16, Aylor+19, Efstathiou 21). What makes them say *"wow, that's real"* is **not** restating that fact, nor typing `73.04 ± 1.04` vs `67.36 ± 0.54` into a checker—it is **re-deriving both ends from the byte-pinned public FITS/CSV matrices with zero hand-copied $H_0$ values**, then mechanically certifying the minimal assumption hitting sets under one explicit ledger.
- Claim 2 (H0DN network cores) is the sharpest *novel* scientific framing ("no single indicator hits every conflict core"), but it relies on newer cross-team covariances that CCHP/Freedman partisans will contest. Anchoring the headline on the undisputed public R22 + Pantheon+ + DESI DR2 + BBN releases first, then layering H0DN and bounded boxes on top, keeps the flagship unassailable.
- **Honesty boundary (state up front):** Plumb certifies inconsistency and minimal hitting sets *relative to the declared assumption graph and frozen scope*; it cannot identify which assumption nature violates, rank physical plausibility, or rule out undeclared systematics.

### Critique of the current "The target result" block (`README.md:11–22`)
1. **Tool-speak first, physics second.** Opening with *"Under an explicit, machine-checked assumption ledger…"* reads like a PL paper before establishing that real cosmological data is being verified.
2. **Placeholder `{…}`.** Ending the marquee blockquote with *"are exactly {…}"* reads as vaporware. Either state the structural theorem without placeholders, or show a clearly labelled illustrative target output.
3. **Unqualified "exactly".** *"The smallest sets of assumptions … are exactly {…}"* invites an instant referee slapback: *"Only over the assumptions you wrote down!"* Qualify explicitly: *within the declared assumption graph / relaxation basis*.
4. **Buried differentiator.** It never mentions that SH0ES R22 (3492 rows × 47 params) and early-$r_d$ are *re-derived from raw pinned data releases*, nor that deterministic model choices are kept out of Gaussian covariance.
5. **Inline tactic jargon.** ``(`exact_scaling` can prove both statements)`` interrupts a clean physics sentence with an unexplained Plumb keyword.

### Three candidate rewrites

**Option A — Cosmologist-first & understated (recommended for README top):**
> Re-derived directly from byte-pinned public releases—without copying a single published $H_0$—the local distance ladder (SH0ES R22 3492-row GLS) and the early-Universe inverse ladder (BBN D/H + CMB $\theta_*$ + DESI DR2 BAO, with $r_d$ by certified quadrature) are jointly inconsistent at the frozen audit threshold. Symbolically, neither SNe Ia nor BAO determine $H_0$ alone; the conflict is between the calibration of $M_B$ and the calibration of $r_d$. Over the declared assumption graph, Plumb enumerates every minimal inconsistent subset and every smallest set of assumptions whose removal restores consistency—showing, for instance, that late-time $H(z)$ changes alone cannot dissolve the tension unless SN survey cross-calibration is also dropped, and that the conflict survives every corner of the declared bounded-systematics box. Plumb cannot tell you which assumption is false; it certifies the exact logical bill for each proposed fix.

**Option B — Executable referee-report / audit framing:**
> The Hubble tension is not "73 vs 67"; it is an over-constrained network of calibrations linking $M_B$ and $r_d$. `plumb-hubble` turns the literature's informal debate into an executable, SHA-256-pinned audit from raw FITS/CSV data products: every model choice is declared as a typed assumption or deterministic bound (never folded into Gaussian variance), hidden shared nodes across "independent" probes are caught mechanically, and every resolution is certified by the exact minimal assumptions it must break.

**Option C — Formal-verification / Mathlib crossover (good for blog / announcement):**
> Just as formal math tracks every axiom beneath a theorem, `plumb-hubble` tracks every physical, calibration, and statistical assumption beneath the Hubble tension—from raw parallax, Cepheid, SN Ia, BBN, and BAO data bytes to a machine-checked receipt. Instead of another whisker plot of $H_0$, it outputs certified conflict cores and minimal hitting sets over the declared assumption ledger, making explicit what any resolution must give up.

---

## 2. Presentation

### Hero visual: "Provenance & Cut-Set Audit" (not a whisker plot)
Replace the usual $H_0$ whisker plot with a **two-panel static SVG** generated directly from the receipt:

```text
PANEL A: CERTIFIED PROVENANCE DAG & MINIMUM CUTS (what has to break)
  [FITS/CSV sha256]                          [CSV/TXT sha256]
  N4258 · LMC · Gaia                         BBN D/H · CMB θ*
         │                                          │
   ──────┼─── Cut 2a: shared local base ────        ├── Cut 1: early r_d (~4%)
         ▼     (all anchors / flow / stat)          ▼
  Cepheids · TRGB · JAGB                     r_d (certified quadrature)
         │                                          │
         ▼                                          ▼
  SN Ia calibrators ──► M_B ──► [  SN shape  ] ◄── DESI DR2 BAO (H0·r_d)
                                 (uncalibrated)     ▲
                                       │            │ Cut 3 (size 2):
                        - - - - - - - -┴- - - - - - ┴── late H(z) + SN x-cal
                        (dashed red = hidden shared nodes: FRB↔ω_b, TDCOSMO↔SN)

PANEL B: AUDIT VERDICT MATRIX (frozen scope, threshold = 4σ / 5σ)
  Obligation / Relaxation            | Min-cut | χ² over bounded box | Verdict
  -----------------------------------+---------+---------------------+-----------------------
  Baseline (R22 + DESI + BBN + CMB)  |    —    | [24.1, 31.8] > 16   | CONFLICT (all vertices)
  Drop Cepheids (H0DN V08)           |  size 1 | [15.2, 22.9]        | CONFLICT (survives)
  Relax late H(z) only (w0wa/cosmo)  |  size 1 | [18.4, 25.0]        | CONFLICT (survives)
  Relax late H(z) + SN cross-cal     |  size 2 | [ 6.1, 11.3] <= 16  | COMPARED (dissolved)
  SH0ES vs CCHP (same-host bounded)  |    —    | [ 8.2, 14.7] <= 26  | COMPARED (all vertices)
  FRB + DESI+BBN "independent" test  |    —    |         —           | BLOCKED (shared ω_b)
```
*(Numbers in Panel B are illustrative placeholders until M1–M3 receipts exist; render real values directly from `receipt.json`.)*

### Short README narrative arc
1. **One-line pitch + Status badge/line** (explicitly say: *"Status: survey & spec complete; M0 toy demo runnable, M1–M3 in progress"*).
2. **The target result** (Option A) + **Hero figure** (even a clean ASCII version now, upgraded to receipt-generated SVG at M1/M3).
3. **Why Plumb instead of a Python notebook?** (3 bullets: raw byte-pinned re-derivation, deterministic bounds kept out of Gaussian covariance, mechanical shared-node & hitting-set checks).
4. **15-line `.plumb` snippet** showing one concrete trap caught (e.g., `w0waCDM` blocked by `shoes_ladder`'s baked-in `q0 = -0.55`, or `desi_bao` blocking a CDM-free model).
5. **Data traps already caught** (keep this prominent—it is your strongest immediate credibility proof).
6. **Milestones** (plain-English capability blockers, no internal ticket codes).
7. **What this cannot establish** (6 concise bullets lifted from `research/04 §6`).
8. **Repo layout & relationship to Plumb** (moved to bottom).

### What skeptical SH0ES and Planck practitioners will poke at (and how to preempt)
- **SH0ES skeptic:**
  1. *"You didn't re-run HST/JWST crowding photometry or BBC simulations—you just ingested `y, L, C`."* → State plainly that Plumb certifies the inference *from* the released matrices and records photometry/BBC/flow models as named upstream assumptions, not verified pixels.
  2. *"Our `C` already contains systematic blocks; adding `bounded` terms double-counts them!"* → Show `Matrix ... includes` + `P0315` double-counting refusal, and explicitly tag R22's bundled covariance with `stat.r22_sys_folded_in_cov`.
  3. *"SH0ES vs CCHP isn't a zero-point disagreement; it's host sample selection."* → Encode the CCHP-24 vs SH0ES-35 cut as an explicit `select` stage so sample choice is visible, not hidden in a residual.
  4. *"Pick a wide enough bounded box and any tension disappears."* → Every `bounded` width must cite a specific published table/paper (never author judgment), and report both center and worst-case-vertex $\chi^2$.
- **Planck / DESI skeptic:**
  1. *"Compressed $(\theta_*, \omega_b, \omega_{bc})$ misses the damping tail, lensing $A_L$, and $S_8$!"* → State upfront that full Boltzmann/MCMC likelihoods stay outside the kernel; compressed priors certify $\Lambda$CDM/$r_d$ bookkeeping and refuse (rather than fake) full EDE adjudication (`NonIdentifiable` when profile vs Bayesian summaries disagree).
  2. *"Shortcuts in $r_d$ or dropping massive neutrinos shift $\theta_*$ by $\sim 1\sigma$."* → Explicitly pin `z_drag` to a versioned HyRec-2/CAMB backend with a bounded code-discrepancy term and include $\omega_\nu$.
  3. *"Your conflict cores depend on your $\sigma$ threshold and Gaussian metric."* → Pre-register threshold and metric in a frozen `scope`, and report cores at both $3\sigma$ and $5\sigma$.
  4. *"Hitting sets over 7 hand-picked relaxations aren't a proof over all physics."* → Always say *"minimal hitting sets over the declared relaxation basis"*.

---

## 3. `.plumb` Module Style for the Ladder

Base conventions on `examples/cosmology/*.plumb` and fix the naming drift already visible across `research/01–03`:

1. **Assumption IDs — always `<kind>.<rung>_<concept>`.**
   - In `examples/cosmology/*.plumb` and `research/01, 03`, prefixes mirror the `AssumptionKind`: `ontology.*`, `regime.*`, `calibration.*`, `stat.*`, `math.*`.
   - `research/02 §6A` drifted to `cosmography.r22_kinematic`, `flow.carrick15_2mpp`, `sn.pplus_standardization`. Standardize back to `regime.r22_kinematic_q0j0`, `ontology.carrick15_2mpp_flows`, `calibration.pplus_salt2_fragilistic`, `regime.sn_calibrator_hf_universal`.
   - Give every assumption a one-line physics statement in quotes citing the paper/equation (`"Reid+19 warped thin Keplerian disk, Eq. 2"`).

2. **Nuisances & bounded systematics — physics-canonical for shared, release-prefixed for raw.**
   - Symbols that *must pool/cancel across modules* use paper-free canonical names: `mu_anchor_n4258`, `deb_sbcr_zp`, `gaia_zp_bright`, `hst_zp_f160w`, `zp_fragilistic_found_g`, `sn_mass_step`. Never name a shared nuisance `r22_n4258`, or CCHP won't pool against it.
   - Raw artifacts and release-specific vectors *do* carry release prefixes so superseding releases (e.g., Gaia DR3 → DR4) never collide: `r22_y`, `r22_C`, `pplus_dat`, `desi_dr2_cov`, `cchp25_trgb`.
   - Name `bounded` terms after the physical/methodological choice (`host_dust_rv`, `trgb_edge_detector`, `bbn_nuclear_rates`, `recomb_code_hyrec_cosmorec`) and never suffix them with `_sigma`.

3. **Observable roles — encode photometric system and convention.**
   - Don't let `mag` or `Mpc` hide incompatible conventions. Use structured roles: `phot.wesenheit.mHW_r0386`, `phot.salt2.mB_corr`, `phot.f090w.vega_sirius`, `cosmo.r_d.camb`, `cosmo.r_d.eh98`, `anchor.mu`.

4. **File granularity & module boundaries (~60–120 lines per file, matching `examples/cosmology/`).**
   - **One physical rung or dataset per `.plumb` file:** `anchors/n4258_maser.plumb`, `anchors/lmc_smc_deb.plumb`, `anchors/gaia_mw.plumb`, `cepheids/r22_plz.plumb`, `sn/pantheon_plus.plumb`, `early/bbn_dh.plumb`, `early/desi_dr2_bao.plumb`, `early/sound_horizon.plumb`.
   - **Don't build a monolithic `assumptions.plumb` dumping ground.** Centralize *only* cross-rung symbols (`ladder/shared.plumb` for `ontology.*` and pooling `nuisance`s like `mu_anchor_n4258`, `hst_zp_f160w`). Keep rung-local assumptions at the top of their own rung file so a cosmologist reading `n4258_maser.plumb` sees Reid+19's exact premises in one screen.
   - **Separate data modules from audit modules:** datasets/rungs export `measurement`/`inference` + structural `claim`s; `ladder/tension.plumb` and `ladder/scopes/*.plumb` import them to run compares and hitting-set audits.

5. **Readability for a cosmologist who has never seen Plumb:**
   - **Top 2-line header:** paper + arXiv ID + table/equation + upstream release tag/commit.
   - **Fixed top-to-bottom section rhythm:** `import` → `audit` (in candidates) → `roles` / `assumptions` → `artifact` → `nuisance` → `measurement`/`inference` → `theory { ... predict ... }` → `rule` → `claim` + `compare` → `scope`.
   - **Use standard physics symbols:** `H0`, `M_B`, `r_d`, `Omega_m`, `omega_b`, `theta_star`, `q0`, `j0`, `gamma_Z` (never `hubble_param` or `obs_1`).
   - **Comment the physics traps, not the syntax:** e.g. `-- cancels between N4258 and SN hosts` or `-- q0=-0.55 baked into R22 y; blocks w0waCDM`.
   - **Showcase `measurement` vs `inference` visibly:** every compressed BAO/CMB/anchor input should clearly be `inference ... conditioned on`, while raw photometry/parallaxes/D/H are `measurement`. That single visual cue teaches Plumb's core idea in 5 seconds.

---

## 4. Jargon, Padding, and Confusing Spots in `plumb-hubble/README.md`

- **Lines 7–9 (`AGENTS.md rules 3 and 7`):** Internal contributor jargon in paragraph 2, pointing to a file in another repo. Move the `plumb/std` promotion policy to the bottom and drop the rule numbers.
- **Line 13–21 (jargon stack + `{…}`):** *"assumption ledger"*, *"minimal conflict core"*, *"hitting-set"*, and `` `exact_scaling` `` appear without plain-English glosses, and `{…}` looks unfinished. Gloss *"minimal conflict core"* once as *(smallest inconsistent subset)* and *"hitting set"* as *(smallest set of assumptions whose removal restores consistency)*, and remove `{…}`.
- **Lines 25–36 (unexpanded acronyms & tone):**
  - Gloss niche/recent acronyms on first use: **H0DN** (Hubble Constant Distance Network), **CMB-SPA** (SPT+Planck+ACT), **P-ACT-LB** (Planck+ACT+lensing+BAO), **PV** (peculiar velocity), **CCHP**, **TDCOSMO**, **EDE**, **w0wa**.
  - Line 31: *"which is exactly what published budgets fail to do"* reads combative. Soften to *"which published quadrature error budgets conflate"*.
- **Lines 23 vs 54–63 (status ambiguity):** Listing 5 "Candidate golden claims" before the Milestones table makes it unclear whether any of them exist yet. Add a crisp 1-line **Status** banner at the top distinguishing M0 (works today) from M1–M3 (in progress).
- **Lines 40–52 (Ladder DAG):** Putting `H0_ladder` and `H0_early` feeding into `TENSION` visually contradicts line 18 (*"The tension is not '73 vs 67'"*). Also `ΛCDM late-time H(z)` enters CMB $\theta_*$ via $D_A(z_*)$, not only BAO. Re-route the DAG so $M_B$ and $r_d$ meet at the uncalibrated SN+BAO bridge.
- **Lines 54–63 (Milestones table):** Column 3 leaks 14 opaque internal roadmap codes (`A1–A3`, `B1–B4`, `C0–C3`, `D1–D3`). Replace with plain-English capabilities and a single link to `research/05 §3`. Also add the uncertainty on `147.09` (`± 0.26 Mpc`) and a citation for `138.8 ± 1.9 Mpc`, and briefly gloss `y = Lq` as the SH0ES linear GLS system.
- **Lines 64–77 (Data traps):** Strongest section in the README—keep it prominent, just replace `(rule 6)` on line 70 with plain English, briefly explain *why* `lstsq_results.txt` gives `73.32` vs `73.04` (so SH0ES readers know you didn't misread their repo), and rephrase the `2026-12-02` Gaia DR4 date as a version-supersession test case so it doesn't go stale immediately.
- **Missing section:** Add a short **"What Plumb cannot establish"** block (from `research/04 §6`: no truth ranking, no unknown unknowns, summary-level compression limits). That single paragraph will earn more trust from cosmologists than any marketing sentence.
