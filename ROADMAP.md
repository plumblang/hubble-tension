# Hubble study protocol and research priorities

**2026-12-16** · [Pinned build and reproduction](README.md) · [Campaign index](triage_report.md) · [Evidence still required](GAPS_FOR_PLUMB.md)

Can one physical model satisfy the same observations at one common setting, and does it predict anything that an ordinary calibration change cannot reproduce?

The control and 20 mechanisms share a frozen observational test. Of the 20 primary boxes, 18 are incomplete, [one conflicts](analyses/ide_h_rho_dm/receipts/primary_box/report.md) and [screened gravity accommodates the tension](analyses/screened_fifth_force/receipts/primary_box/report.md). Of the 18 incomplete boxes, 16 lack both BAO and early CMB coverage. The [baseline](baseline/README.md) fails jointly even though [each proper pair](baseline/core_controls.plumb) of its three-observation core admits a witness.

## 1. Which evidence would change the result?

| Order | Scientific question | Evidence required to advance |
|---|---|---|
| 1 | How would the actual distance fit respond to a changed star? | Test the [reconstructed range](research/stellar_population/reconstruction/README.md) with a signed repeat fit or original keyed response weights. Reproduce the null fit and its distance covariance. Repeat selection and calibration when the input sample can change. |
| 2 | Which observations and errors are shared? | Verify both [Pantheon+ covariance axes](research/pantheon_axes/README.md) using an original keyed matrix or the final export. Compare with the [two assignments](research/pantheon_impact/README.md), retaining the [77-curve residuals conditional on shape](research/stellar_joint/README.md). Establish the [same-host training and exposure covariance](research/stellar_reductions/README.md). |
| 3 | Can a fresh measurement distinguish stellar gravity from calibration? | Apply the same physical field rule to both samples. Require separation from the [matched rival](research/stellar_calibration/README.md) across allowed populations, field errors and [selection changes](research/stellar_population/SELECTION.md), with achievable precision. |
| 4 | Can altered early physics predict what a survey would recover? | Start with [axion-like early dark energy](research/ede_transfer/README.md). Recover known injections through the actual survey estimator and bound the response of the CMB and BAO likelihoods over the claimed domain. |
| 5 | Which other proposals survive independent checks? | Qualify the [remaining transfers](GAPS_FOR_PLUMB.md), calibrate the controls and register independent encodings before increasing the sample or estimating rates. |

The [research calculations](research/) use existing observations or simulations. They inform future tests. Changing a reduction, prior, acceptance cut or membership requires a separately identified analysis, matched controls and review. Keep the original positional likelihood, registered cases and receipts available for comparison.

## 2. Verdict vocabulary

Read `body.audit_summary` together with the block findings, coverage, excluded observations, open goals, tested domain and study admission. [Interpretation and worked examples](research/10-audit-interpretation.md)

| Summary | What it establishes |
|---|---|
| `contradicted` | A required check fails. Identify whether the conflict belongs to the candidate or to a required control. State the domain covered by the certificate. |
| `incomplete` | A required observation or joint check lacks admissible evidence. |
| `consistent` | All required checks have coverage and compatible parameter assignments under the stated premises and budgets. |
| `systematics_limited` | Allowed bounded systematic shifts can change the decision. |
| `unaffected` | Added freedom is unused or degenerate for this test. Inspect which predictions read it. |
| `unresolved` | The available numerical or search procedure cannot certify a decision. |
| `accommodation` | Added freedom responds only to observations in the certified baseline conflict core. A separate predictive test is needed. |

A witness establishes existence. A failing point alone cannot exclude the whole box. A fixed slice can still profile nuisances. A certified conflict can coexist with gaps elsewhere. Keep secondary labels. Static refusal exits with code 2 before an audit receipt and must remain visible in the study record.

Of 264 registered audits, 52 show empirical agreement, 35 conflict and 177 remain undetermined. Coverage is incomplete in 29 of the conflicts. Of the agreements, 28 exceed the study limits. The same observations recur across audits. The three [outside-fit conflict groups](triage_report.md#conflicts-outside-the-fitted-data-and-the-control-conflict) still require checks of shared calibration and rate dependence.

## 3. Fidelity tiers and conditioning-driven promotion

| Tier | Example inputs | Permitted use |
|---|---|---|
| T0 | Published H₀, absolute magnitude, flow intercept, ruler or baryon-density summaries | Check dimensions, scale and degeneracies under the named conditioning. |
| T1 | Correlated distance ratios, the early CMB compression, BBN responses, projected calibrator and shape, clocks and age | Compare a common prediction to the registered budgets below. |
| T2 | R22 FITS equations and covariance, 1,701 Pantheon+ light curves, Dovekie and H0DN data, bandpowers and survey windows | Recompute a reduction or compare nearer to the recorded observable. Retain every selection and calibration assumption. |
| T3 | External CLASS, CLASS-EDE or CAMB calculations and applicable likelihoods | Record backend identity, settings, controls and discrepancy bounds. Mark results as backend-evaluated. A checked projection does not certify the solver. |

When the candidate changes a premise behind an inference, trace the reduction back to the first observation the theory can predict. Follow applicable referee-declared `supersedes` routes and report missing predictions, data, broken premises or unproved assumptions. An available data vector alone cannot establish the physical transfer. Retain the gap until the deeper observation has matching axes, uncertainty, domain and conditioning.

## 4. Cross-module factor form and stacking gates

A `fit ... emit` result in `body.emitted` supplies an affine-Gaussian-plus-box factor to `pin`. It carries values and statistical covariance on typed axes, signed loadings on canonical Gaussian nuisances, separate deterministic bounds, data leaves, assumptions, conditioning and validity. For `projected by B`, retain the range certificate, null dimension and discarded contrasts.

Compare against a joint fit. Sequential use requires all five checks.

1. Certify the affine coordinate transfer over the claimed domain.
2. Retain the full shared-parameter covariance.
3. Establish disjoint primitive rows, objects and releases for independent factors.
4. Pool common nuisance and bounded responses by canonical symbol with signs intact. Check which uncertainties the covariance already includes. Never add a deterministic limit as statistical variance.
5. Satisfy `conditioned on` and `valid when` for every link.

If a check fails, withhold the sequential score. A joint model must account for the actual dependence. Record fixed values and the finite limits of free parameters for any exclusion. Only declared Gaussian nuisances admit analytic Gaussian marginalisation. Compare perturbation responses as well as fitted centres when transferring to a changed physical law.

## 5. Frozen study scopes

[Plumb's standard library](https://github.com/plumblang/plumb/blob/4c304336812c815550d33ce10b65d553af3e6c2b/std/cosmology/expansion.plumb) owns `std.cosmology.expansion`. Each of the eight observations has its own χ² limit. One shared witness must clear each applicable cut. A sum of scores has no additional acceptance limit. Companion scopes can choose different witnesses.

| Primary observation | Input | Limit |
|---|---|---:|
| Ladder | Pantheon+ calibrator absolute magnitude, 77 light curves | 9 |
| Supernova shape | 20 bins from 1,298 retained curves, with the signed cross-covariance to the calibrator | 40 |
| BAO | DESI DR2, 13 ratios | 25 |
| Early CMB | Compressed three-coordinate Gaussian | 9 |
| Deuterium | Cooke D/H with Fields central rates in the baseline | 9 |
| Helium | Aver abundance | 9 |
| Clocks | 15 correlated Moresco BC03 chronometers | 25 |
| Age | Valcin cluster age with shared stellar-scale bound | 9 |

| Companion under `std.cosmology` | Observations and χ² limits |
|---|---|
| `growth` | DESI DR1 LRG2 and DES Y6, 9 each. Only the growth reference has a free fluctuation amplitude. DR1 growth and DR2 BAO share tracers. |
| `expansion.dovekie` | 22-bin Dovekie magnitudes 27, DR2 BAO 25, R22 magnitude marginal 9 |
| `expansion.h0dn` | V00 joint magnitude and Hubble factor 9, early CMB 9, DR2 BAO 25 |
| `same_host` | Ten paired moduli, 18 |
| `duality` | Artola flat-background tilt, 9 |

Dovekie uses one additive magnitude offset for the released DES and legacy moduli. Its common range is [−1, 1] mag. At the lowest bin, $z=0.02757962$, the study boxes give $0.79<E(z')<1.25$ for $0\le z'\le z$. The modulus lies between 34.64 and 36.27 mag before the offset. The observed 35.41521 mag and the marginal bound $|r_1|\le\sqrt{27 C_{11}}<0.115$ mag already restrict a feasible offset to the declared range. The R22 marginal constrains its own magnitude coordinate individually. SN 2001ah also enters Dovekie, so the joint witness covers Dovekie and BAO and excludes R22. [DES release definition of MU](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT/README.md)

As a numerical cross-check, adaptive integration of the late-time distances at the three stored joint witnesses gives Dovekie supernova χ² of 25.38600 (ΛCDM), 23.17564 (CPL) and 25.15458 (screened gravity), each below 27. The common offsets are −0.00860, +0.02259 and −0.01202 mag respectively. Each χ² agrees with the compressed GL8 evaluation within $2\times 10^{-9}$ at that point.

The H0DN compressed fit fixes $q_0=-0.55$ and $j_0=1$ in its flow intercept. The control grants that approximation, while CPL requires a new flow reduction. The screened proposal also needs a network-wide mapping from the stellar response to the released coordinates. [H0DN intercept implementation](https://github.com/StefCas789/H0DN/blob/cc0a4b9f36e65470d514f254a3c5cffa463fbd94/h0_constrainer/h0_constrainer/intercept.py)

Admission permits 12 price units and four additional free parameters relative to the common reference. Report both separately from numerical agreement. The [equivalent expressions](research/stellar_population/central/README.md) with prices 15 and 12 illustrate why this policy cannot rank physical plausibility. Record changes in scope-specific readers and in literal charges when comparing encodings.

## 6. Per-candidate latency targets

| Tier | Target | Measurement |
|---|---|---|
| T0 | ≤50 ms | Warm structural and scalar checks |
| T1 | ≤1 s for a witness, ≤10 s median for boxes | Include loading, all blocks, fallback search and output. Report individual exceptions. |
| T2 | ≤60 s with a cached SPD certificate | Cold SPD proof ≤120 s on eight cores with ≤2 GiB RSS |
| T3 | ≤1 s in the kernel to identify a missing deeper check | Report external solver time separately |

Use [the measured protocols](GAPS_FOR_PLUMB.md#numerical-integration-and-complexity). A fresh CLI and persistent `serve` workers have different cache behaviour. The [campaign regression checks](scripts/triage.py) compare medians and individual timings to the committed record. Never trade away a row, tolerance, refusal or box proof to meet a timing target.

## 7. Study and publication gates

- **Reproduction.** Use the [pinned compiler](README.md), verified data and workspace lock. Run the reference and every registered case. Retain failed fits and distinguish supplied witnesses from reported paper points. List every difference in inputs, score bounds, decisions and admission for a revised analysis.
- **Independent prediction.** Evidence used to choose the hypothesis, target, weights or calibration is development evidence. Before accessing any unused outcome, record rivals, shared inputs, decision rule, target power, systematic allowances, multiplicity and stopping conditions. If a rival can reproduce the proposed signal, leave the outcome unused.
- **External conflict.** Compare each minimal conflict core to both the baseline and the fitted paper data. A conflict requiring the tension-defining calibration is a tension test. Require a surviving exclusion with qualified independent lineage before counting an external counter-constraint. Report point versus domain, nuclear-rate dependence and missing checks.
- **Population inference.** The [corpus protocol](research/corpus/README.md#proposed-preregistration) is proposed. Register sample, strata, exclusions and seed before selection. Independently encode and hash both submissions before seeing verdicts. Preserve disagreements and unavailable physics in the denominator. Calibrate thresholds by dimension, baseline, omission and predictive-surplus controls. Working cuts establish no discovery significance. Campaign-level `Explains` and prequential multiplicity scoring remain deferred.

## 8. Do-not-build list

The study owns hypotheses, experiments and scheduling. The verifier checks declared claims. Keep optimisation, sampling, evidence integration, Boltzmann and recombination solvers, photometry, SALT/BBC, hierarchical models and emulator training outside its trusted kernel. External programs may propose witnesses or certificates. Perform structural checks of scaling, conditioning, identifiability, cycles and shared data before relying on numerical results. Keep certified enclosures and pinned input bytes with each exclusion.

Exclude opaque likelihood handles, posterior samples and KDEs as stacked results. Exclude free-function expansion histories, candidate-authored scopes, data or thresholds, silent covariance repair and brute-force assumption searches. Retain the study design limit of four nonlinear parameters for interval branch-and-bound. Keep this computational constraint separate from the admission limit on additional free parameters. Do not add semantic JSON formats, automatic reduction discovery without a demonstrated study need, plausibility rankings, percentage-verified scores, agent orchestration, databases or leaderboards.
