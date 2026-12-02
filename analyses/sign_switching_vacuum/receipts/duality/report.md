# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-2daf3962969076967bb37a3c34038f64235a0e87321b1916b6ceeaa8a6a75049`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `a3168a334475926ef2b3ea9cf675a92353aede8821ffe9dce8cb6e8730939ac5`
- Inputs SHA-256: `d131425efde80e8e4d6e2856e540579d40a22b76bff9865df84fbe9616d69f14`
- Body SHA-256: `d1a752674486677d3d32be4d539d040eb1a21b3eecf8db4dc5397fbe91e61aad`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=0, candidate_assumptions=3, price=104
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=6, ontology=2]
