# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-7501b966b4986724e81210ae840220a9ff63d7bb3833ed3e1d8f4f8922dd47f1`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `c34b551ee777616cb5b2a5b706e9996ee9018cbc31f794df167c238d84d8afed`
- Inputs SHA-256: `eee19142f1926342bc3a8e288dab5876a0663efe1f40f8de94fed02056960b49`
- Body SHA-256: `231f4846fea1f10ea3f1cb05364027d4222433bbea5c0ca7a05c46272907b2a5`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=98, dropped_assumptions=15, candidate_assumptions=11, price=120
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.pantheon_disjoint, calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

11 open: broken_premise=6  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::clocks / moresco_2020_cc15` | `calibration.cc_bc03` | supply a reviewed bridge granting `calibration.cc_bc03` for `moresco_2020_cc15` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | supply a reviewed bridge granting `calibration.primordial_deuterium_fit` for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | supply a reviewed bridge granting `calibration.primordial_helium_fit` for `aver_2021_yp` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | supply a reviewed bridge granting `calibration.pantheon_disjoint` for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` |  | `regime.cand.thermal_neutrinos` (regime_approximation) is not discharged: Three equal-temperature, equal-mass neutrinos with single-momentum interpolation between their relativistic and rest-mass limits. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 6 |
| `compared` | 3 |

- Assumptions: 0 discharged, 3 postulates, 18 calibration floor, 5 burn-down targets, 35 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=337892549537201381433572303423103373751/170141183460469231731687303715884105728 dimensionless (~1.985954))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[98093325212003214305/18446744073709551616, 49046662606001607153/9223372036854775808] (~[5.31765, 5.31765]))  [assumptions=29, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=12, ontology=2]
