# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-efe56272b665fb5f307b7a578a75f40b6307fba87c92b9fa4b7264c7d59c79ee`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `dc0185f5b0887d92c6672ad638dfea13a6cc71ce403328877ffc7ecbc870e564`
- Inputs SHA-256: `3f283a60b4e342022adb25ef12c45789399782b34981db6cc0565891fc025bb8`
- Body SHA-256: `a836d1165b4c21e1ffa85b79c9459fe09e8b72cca084f6b6e9e8da0cfabec52e`

## Experiment `growth`

Theory `local_void_kbc`.
Unfixed coordinates `external`, `radius`, `strength`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc  declared_domain`
- unprobed `radius, strength, external`
- unused `external, radius, strength`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=11
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=11  met
  - std.cosmology.growth  free_parameters <= 4  actual=3  met

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.shapefit_response` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.velocity_index` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 1 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
