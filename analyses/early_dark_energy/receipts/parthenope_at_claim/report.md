# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-ab09f586cb85b1699392259afaac8333dc349828465d9f17befb088dc76dbde0`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `153c2ca623fda2d026860e010cd1c25eda137defa2359d3586385dbe7930ee61`
- Inputs SHA-256: `17b1754773a1ec08dfa3a59d77612aad4a3a744a6d722d9c0651ea97b4ce348b`
- Body SHA-256: `a6008869e274b8f5c2df13bfade8be3bfb6126ea8969ddc715e1569cd5030b70`

## Experiment `parthenope_at_claim`

Theory `early_dark_energy_parthenope`.
Published fit `jhaveri`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `d0ed481e2604e73186caf3d63888c10e8fe871c6b5639ec2d3eb9bed987e91d5`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy_parthenope  fixed_slice`
- fixed `b = 0.022606`
- fixed `bc = 0.149966`
- fixed `f_c = 0.09`
- fixed `little_h = 0.7087`
- fixed `log_zc = 3.54`
- fixed `theta_i = 2.76`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.33439471 mag`
- proposed `delay = 0.3 Gyr`
- unused `theta_i`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=8`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=8, dropped_assumptions=9, candidate_assumptions=12, price=20
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=20  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

## Open Goals

10 open: broken_premise=2  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` | `RegimeApproximation` | — |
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
| `open_premises` | 8 |
| `tested_domain` | 72 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.pisanti_2021_standard_fit`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125253796157443814869498193232814607965/21267647932558653966460912964485513216 dimensionless (~5.889405))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4609868523207564389591885023222521743874121/696898287454081973172991196020261297061888 dimensionless (~6.614837))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=17173911056309579224481628273761981030562935688796111952506614649/6103515625000000000000000000000000000000000000000000000000000000 dimensionless (~2.813774))  by consistency_graph  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[512809385553219900547/9223372036854775808, 128202346388304975137/2305843009213693952] (~[55.598905, 55.598905]))  by consistency_graph  [assumptions=80, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=361906088321436637277535141518474168159/1361129467683753853853498429727072845824 dimensionless (~0.265887))  by consistency_graph  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661361/562949953421312] (~[8.067488, 8.067488]))  by consistency_graph  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390545/140737488355328, 2300900519695313/70368744177664] (~[32.697763, 32.697763]))  by consistency_graph  [assumptions=12, ontology=1]
