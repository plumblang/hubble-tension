# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-1f351c82817b3e502a7b65052dcb3b442b903207b786274430d51ebe2fff3ad3`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `24b8f856934fee1f41d06479439032d70a923f69a84709a68b029b7bd776961c`
- Inputs SHA-256: `58fccac5177d2f9d576a210c45795084e03a83aa93e91fdc2b396077d646ee02`
- Body SHA-256: `a703933c91485225782b5918879eb53553673c5ac54b529bed1e49d5103bb78a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
