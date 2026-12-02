# Open Hubble verification gaps

## Dense joint search across primary block budgets

Reproduce with the pinned build from the repository root.

```sh
plumb audit baseline/candidate.plumb --theory baseline_lcdm --scope std.cosmology.hubble_backbone
```

The six individual blocks can find different acceptable points. The global finding reports `BoundTooLoose` after 64 boxes. A complete box certificate would require a common witness or a lower-bound proof covering the full parameter domain. The dense validated path splits by absolute coordinate width and stops at 64 boxes. The exact path has a separate 4,096-node limit. Raising a limit alone gives no guarantee of either a certificate or the 10-second latency target. Implement dimensionless, constraint-informed branching or a verified conflict-core projection, then measure both successful and inconclusive cases.

The local-factor design trial used `mb_projection` in place of `r22_projection` with every other block unchanged. The 20 Pantheon+ magnitudes use the same $M_B$ parameter and depend on $H_0$ through luminosity distance. A floating-point profile over the five stated boxes, profiling the symmetric Valcin bound separately, gave total χ² ≈88.80. An independent SN intercept diagnostic gave ≈57.78. Minimizing the largest per-observation budget fraction gave ≈1.554. These numerical fits indicate tension but supply no universal lower bound. The trial's dense joint audit was unresolved. The shipped fallback retains the full correlated R22 projection and its fixed cosmography. The separate early and ladder blocks still require a global certificate.

The shipped R22 fallback has an independently certified two-observation core. Save this check in a separate temporary directory and run `plumb check local_early.plumb` using the same binary.

```plumb
import std.cosmology.hubble_backbone

compare local_early: early_cmb_gaussian, r22_projection ~ backbone_lcdm_baseline
  accept early_cmb_gaussian.chi2 <= 9
  accept r22_projection.chi2 <= 9
  expect conflict certified_enclosure
  by consistency_graph
```

The exact evaluator reports both observations in a proved minimal core. Each has its own χ² budget of 9. No common point can therefore satisfy the six-block primary under the same assumptions. The primary audit itself reports unresolved and emits no core. A dense-scope implementation that reuses this type of certificate must preserve the per-observation budgets, data-dependence and shared-nuisance gates.

## Additional compiler needs

- A bounded nuclear-rate response can admit a point that the dense covariance path cannot certify because it encloses worst-case offsets. Preserve signed shared loadings and search existential deterministic offsets separately from Gaussian variances. The primary currently uses Cooke Eq. 11 at fixed rates. The bounded Cooke inversion remains available in the library.
- Distinguish optional catalogue notes from obligations in a scope. An executable `open` produces an unassessed obligation. Preserve structured static refusal information for batch analysis; the CLI currently exits before it can write a receipt. Check witness completeness for parameters introduced by conditional supersession.
- Parameterized sensitivity envelopes and rounding-aware covariance projection remain work for appropriate analyses. The published H0DN 255-by-255 decimal covariance leaves a nonzero null contrast of about 5×10⁻¹⁸. The current companion uses its compact projected factor.

## Empirical and numerical qualification

- The R22 $M_B$ marginal comes from the 3,492-row full fit. A calibrator-only refit with source row identities and a verified propagated factor is required for that interpretation. The Pantheon+ CID cut removes shared events. Its remaining calibration cross-covariance with R22 is unverified.
- The sampled epoch convention offsets, linearized acoustic angle and fixed-order quadrature lack a uniform error certificate over the study boxes. Their regimes enter the predictions explicitly.
- Common-exposure photometry in the same-host contrast needs a source-supported cross-method covariance. The shared geometric zero point cancels algebraically.
- Full early spectra, non-FLRW BAO transfer, and a velocity/lensing response for modified gravity require additional physics. Treat uncovered observations as open obligations.

## Complexity price of numerical integration

Run `plumb audit analyses/late_w0wa/candidate.plumb --theory late_w0wa --scope std.cosmology.hubble_backbone`. The candidate imports the physical baseline and owns the CPL-specific GL8 implementation. The audit charges 190 numeric literals, including fixed quadrature nodes and weights, alongside two free parameters and two dropped assumptions. Its price is 194 against a limit of 12. Moving the same numerical implementation outside the trusted referee changes the complexity classification. This is a live limitation of interpreting literal count as fitted freedom. Any future treatment of fixed numerical algorithms must preserve detection of fitted constants disguised as helpers.

At the supplied CPL point, `plumb parity analyses/late_w0wa/candidate.plumb --theory late_w0wa --scope std.cosmology.hubble_backbone --points analyses/late_w0wa/witness.json --json` reports early-block χ² ≈327.531. Fixed-point parity labels this multi-observation budget `unassessed` and excludes it from its joint total. By contrast, the primary box audit can satisfy the early block at a different point. The parity joint value describes only its listed blocks.
