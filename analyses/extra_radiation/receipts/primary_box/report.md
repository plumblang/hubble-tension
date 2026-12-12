# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-280f2fc4cf0b6af062b21d66bca8c781e250cc43b51326400fa6b576b5a58c5e`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f4fb75b409858972acf7ad7ab01a6653f3944776daef40515978b4f75ab83d11`
- Inputs SHA-256: `560c58b983fec17c7406410f659383bb79c40e9ab070ffdf435fad2bcc8bb7ab`
- Body SHA-256: `ab79433378a0b6402390fd757405787c574ab0ce6206eb4754bea3fc58878fb5`

## Experiment `primary_box`

Theory `extra_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `neff`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `extra_radiation  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.017, 0.027]`
- profiled `cdm in [0.09, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.1, 1]`
- profiled `neff in [1, 5]`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=6`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=13, price=19
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=19  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=4  met

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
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
| `open_premises` | 6 |
| `tested_domain` | 30 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=343127422943218343786390265801540848561/2722258935367507707706996859454145691648 dimensionless (~0.126045))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=15132031684686076451408787768030250088907/1361129467683753853853498429727072845824 dimensionless (~11.117261))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=94407152510941198926519155036274890599/10633823966279326983230456482242756608 dimensionless (~8.878006))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[478722036188562301707/9223372036854775808, 119680509047140575427/2305843009213693952] (~[51.903147, 51.903147]))  by consistency_graph  [assumptions=44, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=28546104325828503273549331934262853783984375/402807210148459380493988911299711029701771264 dimensionless (~0.070868))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2046172123297951/70368744177664, 8184688493191945/281474976710656] (~[29.077855, 29.077855]))  by consistency_graph  [assumptions=8, ontology=1]
