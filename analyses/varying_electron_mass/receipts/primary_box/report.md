# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-0eef3e2addc20696c97975b9f950de3ae4f31970de1d6999ebd33c816458ba4e`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `82841ed8a422b74073903f30e3dbf8b91afdf723c35c0f3f5786b2efffc6b6e5`
- Inputs SHA-256: `f93989a4c0ea907a8a4dee5356ea31f589126ee34d336acee9c2c6c731d2deb2`
- Body SHA-256: `e5cbc6b252fa2c8e7dd220434c68fdce0e883bfed53db996cae313b648b25daa`

## Experiment `primary_box`

Theory `varying_electron_mass`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_ratio`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.01, 0.034]`
- profiled `cdm in [0.04, 0.2]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- unprobed `mass_ratio`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=6`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=13, price=23
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=23  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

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
| `tested_domain` | 27 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=295632194059450945318520679068099067701/170141183460469231731687303715884105728 dimensionless (~1.73757))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149825987532468439091305/348449143727040986586495598010130648530944 dimensionless (~6.444959))  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=403098268359363100747582473956183311679/340282366920938463463374607431768211456 dimensionless (~1.184599))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[238950357332833974689/4611686018427387904, 955801429331335898759/18446744073709551616] (~[51.814099, 51.814099]))  by consistency_graph  [assumptions=41, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=32741042474329637484878586960277605983/170141183460469231731687303715884105728 dimensionless (~0.192435))  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4094065199425139/140737488355328, 8188130398850419/281474976710656] (~[29.090083, 29.090083]))  by consistency_graph  [assumptions=8, ontology=1]
