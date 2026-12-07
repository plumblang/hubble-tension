# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-906e3ce6e4f1536a7bc8ef6ef32d051423149403518fbd1eae0f3bf2b0a2f49a`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `b3908bea504af58a61d99f546e12e00182eb8f7e4fd698b222e66e341d9338b5`
- Inputs SHA-256: `b46e923a73bc9c22ab631888361b6321dd52ff09c3c2defd2c734b072e7b7337`
- Body SHA-256: `d7482249a297c8f88a53f992675e1bbfad9fcecf436ea5af66f9bb219d9b1bb1`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `regime.cand.wz_acoustic` |  | `regime.cand.wz_acoustic` (regime_approximation) is not discharged: Geometric acoustic diagnostic with the paper's Maxwell-Boltzmann moments, the post-production background extrapolated to the sound-integral origin, and standard fitted epochs. CMB phase, damping and BAO template transfer require separate likelihoods. |
| `unproved_assumption` | `regime.cand.wz_late` |  | `regime.cand.wz_late` (regime_approximation) is not discharged: Distances, clocks and age use the flat matter-plus-Lambda late expansion. The small residual radiation contribution is omitted. |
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

- Assumptions: 0 discharged, 4 postulates, 19 calibration floor, 7 burn-down targets, 26 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=453403325656999562930592823889775210341/170141183460469231731687303715884105728 dimensionless (~2.664865))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1117838039098422512406222549010555335758877/174224571863520493293247799005065324265472 dimensionless (~6.416076))  [assumptions=9, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[125260853082528737213/2305843009213693952, 1002086824660229897707/18446744073709551616] (~[54.323236, 54.323236]))  [assumptions=40, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4146533783908897/140737488355328, 8293067567819565/281474976710656] (~[29.462895, 29.462895]))  [assumptions=9, ontology=2]
