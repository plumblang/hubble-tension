# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-40d9f720ebf2646898050146e0598f23434ff674fe47cb593e9c8d8c0f153c95`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `c042d77edc135f8ad3a0839bb3f60072feddd4bbdfe7432068282294cda019ca`
- Inputs SHA-256: `79e7aa1f0fd5bb1bc780d1ca578b657a006b32ce95c7cf9b044b9d543707cded`
- Body SHA-256: `dbf52dd97f7a633543b3a29dd5062fcf7ed2238e52771d0e4b8e1cfac2b52235`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=6, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `F = 0.675`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=2]
