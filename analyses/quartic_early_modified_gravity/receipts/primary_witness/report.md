# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-21979caf3f56fb0d508e60f40508a4b064ad6ecbdeb8163f1bd72e3248e49eb4`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `904996296e32766dfb1ee4249e991da9f5454c62e330d04ea711fda240abaf34`
- Inputs SHA-256: `e7d3f579d51c799182d0057304d0c2fcc0b092f9fec0e5de5ce12640344f1a42`
- Body SHA-256: `a5e41f29cce2cb1b6ce9808f61a44102f8a2193128e5b86694e325cd655b3627`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=13, candidate_assumptions=16, price=42
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

11 open: broken_premise=4  unproved_assumption=7

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | supply a reviewed bridge granting `calibration.primordial_deuterium_fit` for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | supply a reviewed bridge granting `calibration.primordial_helium_fit` for `aver_2021_yp` |
| `unproved_assumption` | `regime.cand.classig_output` |  | `regime.cand.classig_output` (regime_approximation) is not discharged: Fixed-point ClassIG outputs from the World Cup uncalibrated CMB+BAO+SN optimizer row. |
| `unproved_assumption` | `regime.cand.emg_distance` |  | `regime.cand.emg_distance` (regime_approximation) is not discharged: At the released optimizer point, use its total Omega_m and a flat matter-plus-Lambda distance law for the late SN and chronometer bins. Residual radiation, scalar energy and variation of the Planck mass are omitted. |
| `unproved_assumption` | `regime.cand.emg_stars` |  | `regime.cand.emg_stars` (regime_approximation) is not discharged: At this optimizer point the standard candle luminosities, calibrator responses and stellar clock calibrations carry over to the late Jordan-frame solution. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 3 postulates, 19 calibration floor, 7 burn-down targets, 81 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2=1237562041/625000000 dimensionless (~1.980099))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=16, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1107425139620413439514549925692012598217165/174224571863520493293247799005065324265472 dimensionless (~6.356309))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=66, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- ontology.cand.quartic_emg

- regime.cand.emg_distance

- regime.cand.emg_stars

- regime.gl8_quadrature

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2313829528201819/70368744177664, 2313829528202277/70368744177664] (~[32.881495, 32.881495]))  [assumptions=15, ontology=1]
