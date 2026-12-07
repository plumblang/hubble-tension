# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-1f02f4e175eea377580845d0b900543f61e936d979609d906a7e948517615c48`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `a89acd8ffe7bfaf1179c9221ca3c86ac042c3cc13886d7935524e93be63ca876`
- Inputs SHA-256: `f3059dd3ede40ad74e9352be95e26eb200d43a1f25cdfaea1398eaf28a72c814`
- Body SHA-256: `5d662c1cb9f133e2e8b312c3a09d985ea1adc4928d38b76f60d9d3f15585ffb8`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=12, candidate_assumptions=11, price=29
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | supply a reviewed bridge granting `ontology.cold_dark_matter`, `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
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

- Assumptions: 0 discharged, 3 postulates, 18 calibration floor, 5 burn-down targets, 54 tested domain

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=38743463220941602258073350706350006161/10633823966279326983230456482242756608 dimensionless (~3.643418))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=74164582878915729117487302652125890242228033/11150372599265311570767859136324180752990208 dimensionless (~6.65131))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=430900631423800393348641103721133582315/680564733841876926926749214863536422912 dimensionless (~0.633152))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[497599409131391894097/9223372036854775808, 248799704565695947049/4611686018427387904] (~[53.949836, 53.949836]))  [assumptions=63, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=7342808950643704985030935737254927813325046357249/26398373324289433960054057290937862042535281557504 dimensionless (~0.278154))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[2259406652511447/281474976710656, 564851663127913/70368744177664] (~[8.027025, 8.027025]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2508542267816435/70368744177664, 2508542267816911/70368744177664] (~[35.64853, 35.64853]))  [assumptions=10, ontology=1]
