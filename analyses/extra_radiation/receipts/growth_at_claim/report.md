# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-46a777c085efbb02c42d45d1719235816c5e9e1600cc014ec73b84499b497a8d`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e65e8e9bd48627e567e20622144334379f81f3cc7b79e14687bf039d39899c7e`
- Inputs SHA-256: `c4a2353fccef0ed431b1038369950bc9ee8918e48d3de0fd94df501f4464e957`
- Body SHA-256: `59016ece64f32edd245cca16d9237806777c45d0e7e512b597e6a3bee461ae5c`

## Experiment `growth_at_claim`

Theory `extra_radiation`.
Published fit `act_neff`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `extra_radiation  fixed_slice`
- fixed `b = 0.02235638308`
- fixed `cdm = 0.1146573917`
- fixed `little_h = 0.6686827166`
- fixed `neff = 2.833508707`
- unprobed `M_B, delay`
- unused `cdm, neff`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=13, price=12
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=12  met
  - std.cosmology.growth  free_parameters <= 4  actual=4  met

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
| `tested_domain` | 8 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
