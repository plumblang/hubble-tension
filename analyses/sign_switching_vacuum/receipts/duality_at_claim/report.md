# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-66f622a67e9b9b0bd4eb2c18ed96f52e1377968a62d20e9682154026bc3d55bf`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `d5a0e1a31ec05820638191d8d45f63f2805be4c1f0c34245660af7932ec9cd34`
- Inputs SHA-256: `e4986e86e2a3d9f1a68c5d249784fafaf985c83c07df88654e5ff7743f04b6cf`
- Body SHA-256: `31f34058672083be8186970e3c8142f3d46caf52dd3e3ebb694b0dc26e6db5ca`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=100, dropped_assumptions=2, candidate_assumptions=23, price=104
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
