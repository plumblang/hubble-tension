# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-eb1b2e9c7a721b1a2a330418e39f187935e921bf809a0ec3fc5ea79611e67c52`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `04b9fb99e83d752a257b16557a287171f416a9afc263298937940c4c9f0c4460`
- Inputs SHA-256: `a5c4f62525add2a0eecdf25f18e1d52e0c5f37f986aa58052ec75e89707550f8`
- Body SHA-256: `37865a323bdeb2b0e525b8a9a1d2dd412812532ae43e44788f2605b0c29c75d5`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=14, price=13
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
