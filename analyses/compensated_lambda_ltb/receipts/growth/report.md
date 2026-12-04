# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-adaf0152c1578991ef9be32cdd7d3ca3abbb83b0c54354e461b5f408ef1afbeb`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `815a3a5377d06b7a37d2cc4d1e3621f606aa1ed3d66de124f4d0cd71777aa5e9`
- Inputs SHA-256: `e4b2428abc36c711d3ba7b281bfea5085ed4d3b3c22c0a4884e7f8d6423786c3`
- Body SHA-256: `c6954b21b3e5d77f6b5ed251d1098c62edce63fafe2cd9ec44790fb53d68842e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
