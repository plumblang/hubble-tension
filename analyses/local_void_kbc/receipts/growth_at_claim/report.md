# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-dd8a5f384793090320e1cad0c08f0536339cb0f7eea4d8a2f014ef4734dd09b4`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `cdb31b9bbd1510ad4afe6f6e6c493bd03b6104d2728a3aff6bdd464e832bb33c`
- Inputs SHA-256: `e82dbc7c2affa6622e3eb829b25a69f020400ea89f848237361a650df7be6163`
- Body SHA-256: `e0695e332e23ebd9c4df801f517f768e6de3c4599942553ce74ac39e396c5567`

## Experiment `growth_at_claim`

Theory `local_void_kbc`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc  fixed_point`
- fixed `external = 0.055`
- fixed `radius = 228.2 Mpc`
- fixed `strength = 0.0000376`
- unused `external, radius, strength`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this point only.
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
| `tested_domain` | 6 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=1]
