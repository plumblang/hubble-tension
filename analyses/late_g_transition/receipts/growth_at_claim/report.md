# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-9bdd139a7ebc9a72612a97370b03b7cddc358a00c4c4f3035e1d4fcca4d3f525`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `f76338dfb6a2f2b80cc0bff6d6d200c5ce8e2013268f45e29b58b477fdea7f80`
- Inputs SHA-256: `4cef07c850c7f32a4af990ca6ed4a0c53809a188440e5643ae192ee180b339e4`
- Body SHA-256: `ef4f889ba111de994c6179d8db32d6d858de05780128c7cfccc1c4062ffdf5a2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
