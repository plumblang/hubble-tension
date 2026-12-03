# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-8e2a1251f67a670b5c07d73e91088e5e25fc2a287edbf3192dc3a507b71117f4`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `ed8b6bc6b05b089997d0d57e4d7b68b9ef9c605a5302a66d337bd319f66ec303`
- Inputs SHA-256: `5dd2faa30db8fb0d0078be49657792083498b82dd69c817eebea8c575a101c92`
- Body SHA-256: `9e89fa33db9b2ebba8e8a6233306c7ec78e657efaf526843d0e5698d8c36dca0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=28, dropped_assumptions=3, candidate_assumptions=2, price=31
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=2]
