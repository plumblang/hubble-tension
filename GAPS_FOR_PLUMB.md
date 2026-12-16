# Hubble verification gaps

**2026-12-16** · [Study protocol](ROADMAP.md) · [Registered results](triage_report.md) · [How to reproduce them](README.md)

The largest gaps concern what a measurement would have returned under changed physics. A more precise evaluation of the published statistic cannot by itself recover that response. The priorities below distinguish missing source data, incomplete physical models and checks that the verifier could perform given adequate inputs.

## Primary box certification

The [flat control](baseline/README.md) requires the early CMB compression, the Pantheon+ calibrator and the retained supernova shape together. Conditional on the other two cuts, the shape χ² is at least 100.451 against 40. Each [proper pair](baseline/core_controls.plumb) admits a common point. This statement is conditional on the registered reductions, priors and budgets.

| Question | Registered evidence | Still missing |
|---|---|---|
| Do all 20 proposal boxes decide the tension? | One conflict (`ide_h_rho_dm`), one accommodation (`screened_fifth_force`), 18 incomplete. | Sixteen incomplete boxes lack both BAO and early CMB. The other two lack a ladder response for Cepheid crowding or a shape response for the SN host-mass step. |
| Why do 177 audits say `incomplete`? | Their receipts contain 378 `broken_premise` and four `missing_prediction` goals, alongside 698 `unproved_assumption` entries. | Trace the actual blocked observations and joint exclusions. A count of assumptions does not identify the decisive gap. |
| Does the screened force predict an independent observation? | The [primary](analyses/screened_fifth_force/receipts/primary_box/report.md) gives `accommodation`. The [same-host companion](analyses/screened_fifth_force/receipts/same_host/report.md) gives `consistent`. [H0DN](analyses/screened_fifth_force/receipts/h0dn/report.md) is incomplete and over the price limit. | A common physical response and an independent outcome that a calibration rival cannot reproduce. Companions can refit their parameters. |

No registered audit has an `unresolved` headline. The [interpretation](research/10-audit-interpretation.md) separates empirical agreement, coverage and price. Some experimental reductions outside the campaign still exhaust numerical limits.

## Empirical and numerical qualification

### 1. Recover the production distance fit

One [field assignment](research/stellar_population/central/README.md) changes 1,555 Cepheids across 28 hosts. The transferred Pantheon+ calibration moves by 0.04800 mag and the joint SH0ES fit by 0.04538 mag. A [crosswalk](research/stellar_population/CROSSWALK.md) finds that a common offset cannot reconcile all 37 centres. A [candidate covariance edit](research/stellar_population/distance_origin/README.md) does not recover the required centres.

In the [reconstruction](research/stellar_population/reconstruction/README.md#where-plumb-makes-the-decision), specifying the stellar law leaves the response of the distance fit open. Plumb refuses to compute a score from the published distances alone. Two explicit [linear reductions](research/stellar_population/transfer/README.md) reproduce all 37 released distances and agree on the design columns. They have the same constructed covariance, compatible with both full supernova matrices. The production distance covariance is unknown. At one fixed background the conditional scores are

| Linear response | Intercept shift (mag) | Calibration χ² against 9 |
|---|---:|---:|
| Lower | 0.04502016 | 9.01965 |
| Upper | 0.05098019 | 7.86972 |

Assigning the between-host statistical covariance to distances [still allows a reversal](research/stellar_population/transfer/STRUCTURE.md). Imposing the printed SH0ES error limits separately removes it and leaves a [2.838 mmag range](research/stellar_population/reconstruction/README.md#how-much-ambiguity-survives-tighter-errors). The two restrictions cannot simply be combined under the original design and noise. The [variance of a two-host sum](research/stellar_population/reconstruction/README.md#can-we-impose-both-restrictions) shows the conflict even if the order within equal redshifts is unknown.

The [background bound](research/stellar_population/background/README.md) requires more than 0.04511842 mag in positional order even after refitting. Both low constructions fall short. A [separate Lean proof and interval calculation](research/stellar_population/background_proof/README.md) verify the supporting argument for the finite eight-node distance model and affine acoustic relation. The Plumb receipts retain `math.supporting_plane`. Extending the result to a continuous integral or a different acoustic model requires additional error bounds.

**Required evidence.** For this perturbation with fixed membership, covariance and supernova weights, one signed change in the calibration from the original fit would decide the comparison. For other perturbations recover the keyed influence weights, reference fit and distance-only covariance. If membership changes, repeat selection, training, anchor and outlier fits on the parent data and propagate the new uncertainties.

### 2. Identify the rows and retain the contrasts

The [two stellar maps with both assignments](research/stellar_population/reconstruction/README.md#hold-the-stellar-maps-fixed-and-change-the-supernova-axes) are distinct from the registered cases below. Under the candidate assignment both pass the calibration cut and fail the shape cut at the original point. Both pass all eight at a second common point. The [direct comparison](research/stellar_population/reconstruction/README.md#test-the-same-maps-on-all-77-calibrators) with all 77 calibrators and 20 shape bins also checks the 76 conditional contrasts without introducing an extra cut.

- **Pantheon+.** The [row audit](research/pantheon_axes/README.md) reconstructs a candidate permutation of 80 of 1,701 rows within equal-redshift groups, including 15 of 77 calibrators. With both axes permuted before cuts, the [baseline shape floor](research/pantheon_impact/README.md) moves from 100.451758 to 86.847943. The 55 registered primary decisions and 27 additional fixed-point decisions survive the tested orders. A [separate environmental comparison](research/pantheon_screening/README.md) changes at 99%. Retain the [released positional convention](https://github.com/PantheonPlusSH0ES/DataRelease/blob/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2BSH0ES_cosmosis_likelihood.py#L33-L113) pending an original keyed matrix or verified final export. Residual fit quality cannot determine row identity.
- **Residual information.** Equal compressed scores hide [77-curve residual scores](research/stellar_residuals/README.md) of 57.135 and 205.796. After [conditioning on the scalar and 20 shape coordinates](research/stellar_joint/README.md), the 76 remaining contrasts give 55.733 and 203.596. In the [synthetic selection experiment](research/stellar_residuals/SELECTION.md), 357 of 100,000 null draws attained the gain for a fixed set of 17 hosts. Repeating the search on every draw raised this to 38,750. These are retrospective diagnostics. Fix the search and acceptance rule before applying them to new outcomes.
- **Shared supernovae.** The [R22 projection](scripts/r22_dependence.py) fits all 3,492 equations and the 3,215-row flow-excised system. The latter has zero weight on the 277 removed equations. The November FITS release lacks a per-object manifest. Of the [99,946 entries](research/pantheon_impact/README.md) linking 77 Pantheon+ calibrators to 1,298 retained light curves in `STAT+SYS`, 99,945 are nonzero. The pair at zero-based table rows 56 and 863 (1995al and 1303279) is zero in both directions under both assignments. Preserve all signed terms. This same-release covariance cannot supply the missing R22 cross-release covariance.

### 3. Can a stellar observation distinguish the explanations?

The [matched calibration](research/stellar_calibration/README.md) leaves only 0.01618 mag between the ten-host predictions at the primary witness. The [F115W reconstruction](research/stellar_reductions/README.md) retains dependence on HST training after intercept removal. A −0.17008 mag injection becomes −0.09763 or −0.09000 mag after refitting. Verify the original filter groups, training distances, weights, common exposures, zero points and covariance. R24 §2.2, F25 §8 and H0DN §2.1.1 do not supply that full model.

| Proposed check | What limits it | What could change the decision |
|---|---|---|
| [Ten fixed-colour hosts](research/pantheon_screening/NONLINEAR.md) and [environmental controls](research/stellar_environment/README.md) | At size 0.005 the best worst-case power is between 15.2467% and 15.4829% for the first design and between 50.1065% and 51.0800% for the second, under their respective models. | Constrain shared calibration, stellar evolution, filter response and field uncertainty independently. |
| [Geometric minus Cepheid distances](research/pantheon_screening/GEOMETRY.md) | The nine targets and two controls depend on screened anchors and marginal field intervals of unknown joint coverage. A width factor of 1.033 defeats one quantitative bound. [Reselection](research/stellar_population/SELECTION.md) can change even the sign in a constructed example. | Use a common field law and the actual population, period, crossing and selection response. Test calibration errors correlated with environment. Establish a gap over every surviving assignment. |
| [Individual stars](research/stellar_population/FULL_INFORMATION.md) | With the specified 3 mmag per-host bias, the weak example caps worst-case power at 0.574% at size 0.005, even with 2,662 fixed stars and exact geometry. | Measure the [abundance contrasts](research/stellar_population/SPECTROSCOPY.md) independently. Check shared [calibration](research/stellar_population/CALIBRATION.md), [sky geometry](research/stellar_population/sky/README.md) and [conversion range](research/stellar_population/nebula/README.md). A printed abundance tie cannot establish equal physical abundances. |
| [Recovery and time calibration](research/stellar_population/survey/README.md) | [746 WFC3 exposures](research/stellar_reductions/survey/README.md) establish detector coverage. The fitted rows contradict a literal 26.61 mag infrared trigger. A fraction of the modern sensitivity trend matches the scalar at fixed historical transfer. | Recover keyed optical candidates and rejections, frame masks and weights, artificial-star trials, and the joint photometry and selection refit. |
| [Within-host background errors](research/stellar_population/crowding/README.md) | The inferred background pattern is visible in residuals. A constant error within a host is invisible there. Allowing only 1.377 mmag of the 48 mmag transfer in that hidden direction can defeat 90% power in the free-gain track family. | Measure the weighted zero point independently, distinguish the field response from a background trend and constrain admissible crossing mixtures. |
| [NGC 5643 with NGC 4639 controls](research/stellar_population/crossing/README.md#what-if-the-slopes-are-fitted) | With individual crossings, one shared force strength and shared slopes, two contrasts retain at least 1.44398 mmag in one direction after the header drift. Separate slopes can reproduce both. The historical standard deviations exceed 570 mmag. | Check which calibration slopes actually transfer and which stars have independent crossing classifications. Demonstrate sufficient precision with the full covariance. |
| [Supernova minus red-giant tip](research/stellar_population/sn_tip/README.md) | Cancelling the Cepheid estimate still gives only 0.16341 standard deviations in this example with noiseless supernovae and independent tip errors. | Demonstrate a larger physical separation or a credible improvement in precision before selecting new outcomes. |

The [abundance covariance reconstruction](research/stellar_population/CALIBRATION.md) reproduces all 3,132,319 between-galaxy entries for the specified 2,593 stars. That does not establish independent stellar abundances. In [14 NGC 1365 regions](research/stellar_population/nebula/README.md), two specified conversions of the same line data still differ by at least 0.06526 dex somewhere after a common offset and one quoted error per input. The fifteenth conversion is out of range. These findings test reconstruction assumptions. They do not identify the original implementation.

## Literature-point reproductions

### 4. Separate early-universe physics from survey recovery

1. **Field history.** At fixed CLASS distances the [scalar and fluid rulers](research/ede_transfer/README.md) give conditional DESI χ² of 11.929 and 43.868 against 25. Retain the fixed-input [CAMB 1.6.5 control](research/ede_transfer/README.md#reproducing-the-camb-field-independently) alongside the intermittent automatic shooting failure. Check initialisation, resolution and independent evolution before relying on this path over a box.
2. **Estimator.** Linear mocks recover the isotropic dilation within 0.088% in six samples. Quadratic mode coupling moves six coordinates outside the linear range. In the [volume study](research/ede_reconstruction/VOLUMES.md), the transverse quasar estimate is −4.5270% in 12 pilot pairs, +0.0144% in 972 new pairs and −0.0297% in the expanded 1,080. The last two samples overlap. The halves disagree in sign. Six of 218 scenarios lack a post-reconstruction fit and retain blank scores. A [second fitter](research/ede_reconstruction/fit_control/README.md) changes the recovered response.
3. **Physical transfer.** The [0.5786803% allowance](research/ede_transfer/README.md#what-the-conditional-score-can-tolerate) is a sufficient remaining tolerance in one conditional model. The [matched control](research/desi_transfer/README.md) permits only 0.0518473% in its own test. Neither measures the true error. Require catalogue injections through actual selection, geometry, survey windows, reconstruction, estimator and covariance, including a separate Lyα response. Both registered EDE primary cases remain incomplete.
4. **Spectral coverage.** [CLASS and CLASS-EDE point receipts and the CAMB scan](research/09-spectral-points.md) are fixed-input diagnostics. Three Plik-lite scores leave their fixed-resolution intervals while still clearing their budgets. Bound lensed spectra, recombination, drag and numerical projection over each claimed box. Check low-ℓ polarisation and optical-depth information separately. A sampled acoustic-scale prior also needs a validated inverse to H₀. The mass and EDE boxes use the study's h window. The post-BBN mass branch leaves BBN-active weak rates and network physics untested.

### 5. Qualify nuclear rates

At the Poulin EDE + SH0ES point the [deuterium score](research/bbn_rates/README.md) changes from 9.72 with PArthENoPE central rates to 2.086 with its published rate uncertainty. PRIMAT gives 16.717 against the same cut of 9. The [interpolation certificate](research/bbn_rates/primat_interpolation.plumb) covers three cells and all four tested PRIMAT points stay above 9. The [joint lower bound](research/bbn_rates/joint_floor.plumb) exceeds 9.00394 across two standard-radiation cells under the stated independence and marginal assumptions. Obtain matched D/H–helium rate covariance across codes and reactions, plus physical network sensitivity between nodes. Table interpolation alone cannot supply either.

## Ranked proposal checks

| Mechanism or companion | Remaining requirement |
|---|---|
| [Cold NEDE](analyses/cold_nede/README.md#act-spectra-at-the-archived-point) | The archived ACT point exceeds the cut in two hydrogen treatments and can cross it in a simplified one. Qualify recombination, nonlinear accuracy, other cosmologies and BAO transfer. Keep [D/H rate sensitivity](research/bbn_rates/README.md#cold-nede-with-unknown-dh-error-correlation) separate. |
| [Sign-switching vacuum](analyses/sign_switching_vacuum/README.md#how-much-can-the-geometry-change-inside-the-lyα-window) | Radial and transverse background changes below 2.7086% and 0.2189% through redshift 3.75 at the published point leave Lyα continuum, selection, reconstruction and finite chronometer windows open. |
| [CPL and Dovekie](analyses/late_w0wa/README.md) | Both CPL rectangles lack uniform early transfer. Recompute the H0DN flow intercept. At the [Popovic sample](analyses/late_w0wa/receipts/dovekie_witness/report.md), Dovekie and BAO pass jointly. Adding R22 needs its flow transfer and covariance for the shared supernova. Validate full versus binned predictions for altered attenuation. |
| [Crowding](analyses/cepheid_crowding/README.md) and [host mass](analyses/sn_host_mass_step/README.md) | Require host-distance and contrast covariance, cross-program photometry, anchor calibration, release-specific row weights and corrections to both H0DN coordinates. A fixed ramp does not establish the physical response. |
| Non-FLRW geometry and modified gravity | Derive survey-specific BAO projections, tracer velocities and lensing predictions. Distinguish cold-plus-baryon from total-matter growth where necessary. Screened H0DN needs network-wide stellar transfer. |

## Additional compiler needs

- **Continuous errors.** Carry parameter-dependent deterministic response bounds through joint constraints where a constant half-width is inadequate. Retain canonical signs and cancellations. The existing fixed bounded shifts, ODE enclosures and Taylor-model exclusions solve narrower problems. [Numerical certificates and domains](research/09-surrogate-errors.md)
- **Review before promotion.** ACT DR6 (135 bandpowers), Planck Plik-lite (613), PR4 lensing (9) and DESI DR1 LRG2 rotated multipoles (72) are available separately. Qualify the window, prior lineage, independent budgets, tracer overlap and prediction error before any replacement in the primary or companion scopes. DR1 LRG2 alone cannot replace DR2.
- **Check the decisive calculation.** Where possible, verify a supplied response or inequality directly from the keyed inputs. State which optimiser, simulation or analytic step is external. An exact check of exported numbers alone cannot establish that the source reduction produced them.
- **Check admission separately.** Two [equivalent scalar gravity encodings](research/stellar_population/central/README.md) give the same scientific results with prices 15 and 12. The cap is 12. Keep both representations as controls for any future price rule and report its effect on the full campaign.

## Numerical integration and complexity

The [T1 targets](ROADMAP.md#6-per-candidate-latency-targets) distinguish fast witness checks from box certification. On 2026-12-12 Plumb `4c304336` ran 130 points and 134 boxes on an 11-core Apple M3 Pro. These wall times include output.

| Execution | Median point | Points over 1 s | Median box | Slowest box |
|---|---:|---:|---:|---:|
| Fresh CLI, four workers | 0.293 s | 9 | 0.284 s | 2.477 s |
| Warm `plumb serve`, three workers | 0.035 s | 1 | 0.035 s | 2.552 s |

The slowest fresh point was `sn_host_mass_step/dovekie_at_claim` at 3.086 s. The warm exception was `ide_h_rho_dm/dovekie_at_claim` at 2.549 s. The warm run reused prior results and shared the host with other verification. Keep Ubuntu regression budgets separate. Full adaptive quadrature across the CPL box remains too slow for routine scans. Retain the explicit GL8 surrogate and [error bounds](research/09-surrogate-errors.md) until there is a verified replacement.
