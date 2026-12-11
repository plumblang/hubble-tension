# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-6ae415db7606f4bcad21ce5babbb80e300953f7af32be019bc6bd33098e1f267`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a16127af17aab4d82014713ee07718845b5741eeb29be3cc9f0ce4df49ae6149`
- Inputs SHA-256: `25c7c88b631863f8a9329f7ac36b28efc194add30e9e91efb299178142447e3c`
- Body SHA-256: `7df216f2196f0cb89d69444ed8c88233b3070136cc1f817500eca28dabb365aa`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=9, candidate_assumptions=12, price=22
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 7 |
| `tested_domain` | 72 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125253796157443814869498193232814607965/21267647932558653966460912964485513216 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4609868523207564389591885023222521743874121/696898287454081973172991196020261297061888 dimensionless (~6.614837))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=19748284738069751583637149531405437077/340282366920938463463374607431768211456 dimensionless (~0.058035))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[487392183258944589485/9223372036854775808, 974784366517889178973/18446744073709551616] (~[52.843166, 52.843166]))  [assumptions=79, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=361906088321436637277535141518474168159/1361129467683753853853498429727072845824 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661361/562949953421312] (~[8.067488, 8.067488]))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390545/140737488355328, 2300900519695313/70368744177664] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
