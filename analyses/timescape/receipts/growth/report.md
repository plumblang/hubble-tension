# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-db49349d14b9e5733e33398d88f7258ce3671ecbdea7a10f55392306b8cbf56f`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `c136e6e632e7c7d524b7d38e9780e8ef459907b1f6586db59c9765f1e3cbbfa8`
- Inputs SHA-256: `d57d540b02b6de4f37ab656793b4324f3d2120eeb3603d078a24043d15329955`
- Body SHA-256: `c12e034bd4f8afc5e9ebfd0c18157876c300618de2c6ab1c886a06e34a94b8e0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
