# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-bb08b00f11dce7550935d21516365a675e3d5493f10403fa7a7031f47ed4ff9c`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `c225df4fd5616ea5f222910b5bad1cf61babdbb15931e9264dc29a2c5160e055`
- Inputs SHA-256: `f56d96bbea095b48793a9eb685022573e91ae9b21c40ae5623f8d243e72e811a`
- Body SHA-256: `1248a8d81f24c204340bddf5f07c102c49630a7ff479bc8d29c42ea5216213e5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=3, candidate_assumptions=1, price=35
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
