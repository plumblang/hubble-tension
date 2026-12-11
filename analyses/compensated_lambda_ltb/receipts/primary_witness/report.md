# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-63928abb1f2f66b9a462c47c0eaa1670989abf5a9650dbfd2d948e0f17e99776`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `c39055f7fcd5e0478bd1b1b7e6821ddb4b561c16b184b4a89b6763e2f5871cea`
- Inputs SHA-256: `d67bc32ea466130d27914edd6b171908ebedb506aae448761526781c56264193`
- Body SHA-256: `dbd7e9807e60878b96f02e0627791aaf6994e5cbca67539f21c65e55052ca7be`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=21, dropped_assumptions=12, candidate_assumptions=14, price=36
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.pantheon_disjoint, regime.early_cmb_compression, regime.template_near_fiducial

## Open Goals

11 open: broken_premise=3  unproved_assumption=8

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::sn_shape / pantheon_plus_disjoint_sn` | `calibration.pantheon_disjoint` | grant `calibration.pantheon_disjoint` through a reviewed prediction or rule for `pantheon_plus_disjoint_sn` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.drag_transport` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.exterior_ray` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.shallow_distances` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 3 |
| `compared` | 6 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 17 |
| `open_premises` | 8 |
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.drag_transport`, `regime.cand.exterior_ray`, `regime.cand.shallow_distances`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=128466203852488796531685707983840645555/340282366920938463463374607431768211456 dimensionless (~0.377528))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2183105090504766015467036273791309194207355/348449143727040986586495598010130648530944 dimensionless (~6.265204))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=986236508183151292653129457979144657733154296875/274031556999544297163190906134303066185487351808 dimensionless (~3.598989))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[121247107479675817511/18446744073709551616, 15155888434959477189/2305843009213693952] (~[6.572819, 6.572819]))  [assumptions=56, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=151010502545902225707319159021655290837/680564733841876926926749214863536422912 dimensionless (~0.22189))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=10, ontology=1]
