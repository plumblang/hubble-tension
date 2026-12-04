# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-2bd0c303dd1c825564d5a8569b7a27a6c82da2d599b65a5b8e031786e968678b`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `760a10be91faf78dae626f429c2b53030e13865c2da7dfb81c5e9dfd0b25ce4a`
- Inputs SHA-256: `f099c0d994653ead64d12ffae540b35d324ebc2fd6caffe6d3ce4b53f4471c39`
- Body SHA-256: `2c952bf573050674cf401cd714c5ac85c5da4390fd786904e65cde942e1d289d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=3, candidate_assumptions=3, price=104
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
