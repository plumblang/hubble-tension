# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-f088b843304bff4db5e50a072e8ecba125c9b10d915898d2193855bd709f4009`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `316ecab1ce10495faa8697aeb044c14bb4d3857db192f164af58edb64db13882`
- Inputs SHA-256: `f34cfae743a9eee63019f714218fc556a4294152fb9a9514f965480b3a38cca1`
- Body SHA-256: `cb19d0b50670332ec318fc4447e64a3c2cfda13a3e55c1f5b95420b07dc52848`

## Experiment `historical_box`

Theory `late_w0wa`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `w0`, `wa`.

## Audit Summary

- Status: `incomplete`
- Next Action: `provide_bridge`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- profiled `w0 in [-1.5, -0.5]`
- profiled `wa in [-2, 1]`
- unprobed `b`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- premises `open=5`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=8, dropped_assumptions=11, candidate_assumptions=15, price=26
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=26  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=7  exceeded

## Open Goals

9 open: missing_prediction=2  broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `missing_prediction` | `std.cosmology.expansion::deuterium / bbn.deuterium_ratio` | `bbn.deuterium_ratio` | predict `bbn.deuterium_ratio` from `late_w0wa` |
| `missing_prediction` | `std.cosmology.expansion::helium / bbn.helium_mass_fraction` | `bbn.helium_mass_fraction` | predict `bbn.helium_mass_fraction` from `late_w0wa` |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 5 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 5 |
| `tested_domain` | 31 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=141467464170609916829424830385812477471/2722258935367507707706996859454145691648 dimensionless (~0.051967))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4761692516779908845608328170429691156733389/696898287454081973172991196020261297061888 dimensionless (~6.832694))  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[212502112379744837299/4611686018427387904, 425004224759489674599/9223372036854775808] (~[46.07905, 46.07905]))  by consistency_graph  [assumptions=42, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2022197701471563/70368744177664, 8088790805886391/281474976710656] (~[28.737158, 28.737158]))  by consistency_graph  [assumptions=12, ontology=2]
