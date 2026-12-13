# Does one drag radius transfer the BAO pattern?

## Fixed recovery experiment

This is a test of template fitting on synthetic correlation functions. The
protocol below was fixed before fitting the injections. The published points,
CMB scores, DESI ratios and study cut were already known. There is no blind
observation in this experiment.

* Use the [Jhaveri et al. Tables II–III EDE point](https://arxiv.org/html/2604.08530v1)
  and the [P-ACT-lite flat ΛCDM control](../09-spectral-points.md#solver-matched-flat-λcdm-controls)
  with the same CLASS_EDE, HyRec, massive neutrino and BBN conventions. Also
  remove the scalar at **fixed Jhaveri base parameters** to distinguish the
  change of physics from the change of fit. The template and grid instead use
  the [DESI fiducial coordinates](https://arxiv.org/html/2503.14742v3#S2.SS4).
* At the six DR2 galaxy and quasar effective redshifts, generate mean
  redshift-space multipoles from the full linear cold-matter-plus-baryon
  spectra. Map the entire signal from true to fiducial coordinates including
  the volume Jacobian. Compare to a fit which dilates only the oscillatory
  term. Model post-reconstruction damping using Table 3 central values. Also
  vary the damping response and isolate the oscillatory shape from changes of
  broadband and geometry. No catalogue reconstruction is assumed verified.
* Fit the monopole for BGS and monopole plus quadrupole elsewhere. Use 4 Mpc/h
  shells centred at 62 through 150 Mpc/h, deterministic mean vectors and
  a fixed ideal Gaussian covariance with shot noise. Profile smooth terms,
  bias, RSD and damping using the [DESI validation paper, Eqs. 14–20 and
  Tables 2–4](https://arxiv.org/html/2503.14742v3#S4.SS3) as the reference.
  Use the [DR2 counts and angular areas, Tables 2–3](https://arxiv.org/html/2503.14738v1#S2)
  with uniform shells. Replace the mixed footprint by the LRG area.
* Compare the fitted dilations with the known ratios in Eqs. 6–7. Flag
  absolute fractional errors above **0.10% in isotropic dilation** or
  **0.20% in AP** at any applicable tracer. These are diagnostic scales from
  Table 5's theory column, not additional variance or a new study cut.
  Require a fiducial self-fit within 0.001% and a deliberately mislabelled
  1% ruler to fail. Refuse missing or duplicated axes, exhausted fits and
  use of these six tracers as a complete survey transfer.
* Repeat with finer numerical settings. Compare independent scalar calculations
  where possible. Retain discrepancies. Apply the signed shifts to the
  predictions in the original DR2 order using the released covariance and
  a common ruler. Leave the two Lyα shifts **unknown**. Report the explicit
  zero-Lyα-shift counterfactual and the remaining room before χ² reaches 25.
  This exercise cannot validate the covariance, infer a confidence region,
  or change the [frozen primary](../../analyses/early_dark_energy/receipts/primary_witness/report.md).

### Additional sensitivity checks

After the first mean fits, two checks challenge the assumptions behind them.
An independent sine-transform split omits the drag radius from the smoothing
algorithm. For an exploratory noise test, use 32 pairs of opposite Gaussian
draws per tracer with NumPy PCG64 seed 260408530 plus tracer index. Fit an
exact-template injection at the EDE dilations and the full EDE injection
using identical white normals. Give the latter its own Gaussian covariance
and repeat with the fixed template covariance. Keep the estimator weights
fixed. Report differences, sampling variation and failed or boundary fits
separately. These draws test local recovery under an idealized noise law.
They supply no survey calibration or acceptance rule.

### Additional mode coupling test

After the linear and noise results, challenge their Gaussian damping
assumption by injecting the oscillatory part of the quadratic redshift-space
power (the 22 term). Use the same linear spectra with the scalar and the
fiducial background, with the reconstruction shift computed in fiducial
coordinates. Compare each tracer with its own mean injection before this
term and report the difference between the two shifts. Repeat with finer
quadrature and vary the short-distance cutoff and quadratic galaxy bias.
This isolates one omitted physical effect. It excludes other terms of the
same perturbative order. Keep it separate from the fixed shift box.
See [Chen et al. §§3–4 and Appendix D](https://arxiv.org/html/2402.14070v2).
