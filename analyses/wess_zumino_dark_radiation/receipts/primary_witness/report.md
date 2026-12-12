# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-6ff8c07740b4b719acfde683d1239eb3ebe19a2e6584ee3f81313a306e58dbdc`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `5eadd9234c428107eb0c6fde1d9f6298faf1dd4b940f308d29a604ce6cea9d23`
- Inputs SHA-256: `a9f61f26795e6fabc9f7f0c715f372019bb64802a15f48956e13d7dc26a2c4ac`
- Body SHA-256: `76ded24f707ab3cd5f6bb3ecda5dccc549125cc668a3ff4b640f2d29856cd1bb`

## Experiment `primary_witness`

Theory `wess_zumino_dark_radiation`.
Published fit `aloni_wzdr_d_plus`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `06a440277a20eea0a8c5ee742ba9b2a356859b65e784595188127a0cc6f493a1`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation  fixed_slice`
- fixed `b = 0.022718`
- fixed `bc = 0.151518`
- fixed `little_h = 0.714`
- fixed `log_zt = 4.27`
- fixed `n_ir = 0.59`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.318731 mag`
- proposed `delay = 0.3 Gyr`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=7`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=36  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_acoustic` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.wz_late` | `RegimeApproximation` | — |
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
| `postulates` | 4 |
| `empirical_floor` | 19 |
| `open_premises` | 7 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.wz_acoustic`, `regime.cand.wz_late`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=20150310523511830748821827176602686399/2658455991569831745807614120560689152 dimensionless (~7.579704))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=15, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1180958717363334895724846504976927920916429/174224571863520493293247799005065324265472 dimensionless (~6.778371))  by consistency_graph  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=276405607921164368768533512251398380509/340282366920938463463374607431768211456 dimensionless (~0.812283))  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[490507077508353415919/9223372036854775808, 30656692344272088495/576460752303423488] (~[53.180884, 53.180884]))  by consistency_graph  [assumptions=73, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=190918000998928744198292679024542561821/680564733841876926926749214863536422912 dimensionless (~0.280529))  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6060261474316473/1125899906842624, 3030130737158253/562949953421312] (~[5.382593, 5.382593]))  by consistency_graph  [assumptions=17, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2320665428098303/70368744177664, 4641330856196687/140737488355328] (~[32.978639, 32.978639]))  by consistency_graph  [assumptions=13, ontology=2]
