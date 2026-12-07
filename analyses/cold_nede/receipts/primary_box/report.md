# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-0f95ed473302596c9db45f7ee12e808caf56fe69eb64e9304a5466129d91e1f6`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `daaefea4d564c23ebefcf347d8e5ff4699cc3440f6b712d5a58753fd45ea324e`
- Inputs SHA-256: `d3973e20d74ebc944b324d200eccd34ae9588c9b8989380ca627520316745293`
- Body SHA-256: `cc601bd9a7139ea9eeb964ba681d9b9ab124b76f7235ebb21997aa0cdb73ef80`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=13, price=27
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

10 open: broken_premise=2  unproved_assumption=8

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` |  | `regime.bbn_equivalent_radiation` (regime_approximation) is not discharged: Constant equivalent radiation at weak freezeout |
| `unproved_assumption` | `regime.cand.nede_acoustics` |  | `regime.cand.nede_acoustics` (regime_approximation) is not discharged: Geometrical diagnostics use standard drag and last-scattering epoch fits. Matching the trigger perturbations, computing recombination and transferring the CMB and BAO likelihoods require separate checks. |
| `unproved_assumption` | `regime.cand.nede_late` |  | `regime.cand.nede_late` (regime_approximation) is not discharged: Matter-plus-Lambda late distances, stellar age and local expansion omit the residual decayed fluid and radiation; comparison to TriggerCLASS is available at the source point. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.fields_central_rates` |  | `regime.fields_central_rates` (regime_approximation) is not discharged: Fields et al., arXiv:1912.01132v1, Eqs. 16–17 and A24, central rates, neutron lifetime 879.4 s and T_CMB = 2.7255 K. Off-pivot sensitivity has no uniform residual certificate. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

- Assumptions: 0 discharged, 3 postulates, 19 calibration floor, 8 burn-down targets, 26 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=453403325656999562930592823889775210341/170141183460469231731687303715884105728 dimensionless (~2.664865))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1117838039098422512406222549010555335758877/174224571863520493293247799005065324265472 dimensionless (~6.416076))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[125260853082528737213/2305843009213693952, 1002086824660229897707/18446744073709551616] (~[54.323236, 54.323236]))  [assumptions=40, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4146533783908897/140737488355328, 8293067567819565/281474976710656] (~[29.462895, 29.462895]))  [assumptions=8, ontology=1]
