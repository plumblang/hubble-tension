# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-fa2b32b3fd7b2a731654b6f51711a2002ce1969c50a1f97a6ecb4b479a43b5b1`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `dcacf8117f8e689268e75ea0b860b283ee6ae958330fb5f1f1f4aa723f5d67c7`
- Inputs SHA-256: `b2ccd4e45e8645e8b8eac3f8acca9edb158c55cd9a505d67b1bf91eeb2a90c8f`
- Body SHA-256: `b6ddba165895ba840ec31ee612541dde2b27e0edddd193df2c7726e12a9f7221`

## Experiment `growth`

Theory `timescape`.
Unfixed coordinates `F`, `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape  declared_domain`
- unprobed `F, M_B, H_bare, delay`
- unused `F, H_bare, M_B, delay`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=6, price=28
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=28  exceeded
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
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
