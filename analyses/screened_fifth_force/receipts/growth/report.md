# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-5f86abb5a4b8e4ec7b58f9d4b816b2cdce19241dd46a2d2f968a0f54f2ba0254`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `77f5af223f4999d2f8df914ede696cd3a97cdd41b5e63e746c6dc43581e59f3f`
- Inputs SHA-256: `5f6a7f3b3bcbf51758004f812c29ec5a83d98158630c349d933c08a3b8e2be29`
- Body SHA-256: `688f60c99295136af21fc69457a1ceae37ca7f094bca7002a243c3552aa6d5ed`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
