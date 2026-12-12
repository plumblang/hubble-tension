# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-e92be5364bf34d0adc6e5fd8324f443d29c4dfbed10ca8246bf9b90cd8e1d2d9`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `994eee373908cccfa63a9841fcd2d8ac7d1a78ce1a2075c2783a84ea7bdada38`
- Inputs SHA-256: `4bc60030bfdd9e71b58a32e94c56f49fecf2a9cb03c8172d6b64d9558c2b3d6f`
- Body SHA-256: `fe7be88957fa4a645032e0e4f2bb880f8122d016f9d29f624fc7f7306d7142eb`

## Experiment `primary_box`

Theory `self_interacting_dark_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `fluid_neff`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `self_interacting_dark_radiation  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.017, 0.027]`
- profiled `cdm in [0.09, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `fluid_neff in [0, 6]`
- profiled `little_h in [0.6, 0.8]`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=7`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=14, price=20
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=20  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=3  met

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.late_geometry` | `RegimeApproximation` | — |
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
| `tested_domain` | 30 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.cand.late_geometry`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=295632194059450945318520679068099067701/170141183460469231731687303715884105728 dimensionless (~1.73757))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2245740607483019191149825987532468439091305/348449143727040986586495598010130648530944 dimensionless (~6.444959))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[529639991010071603265/9223372036854775808, 264819995505035801633/4611686018427387904] (~[57.423683, 57.423683]))  by consistency_graph  [assumptions=45, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  by consistency_graph  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4093258284251197/140737488355328, 8186516568502535/281474976710656] (~[29.084349, 29.084349]))  by consistency_graph  [assumptions=9, ontology=1]
