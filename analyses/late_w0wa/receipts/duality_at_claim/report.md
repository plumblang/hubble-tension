# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-1e55d42520b1e8d606dde268ed6aa9f8034952f8cef5c02d56f30f51f0d0bf42`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5707beb414c0417137da25eb5db4b38e97d9d1a1baf516010ec658967afcb8a7`
- Inputs SHA-256: `86d766ffb435803cea843b999b82f8ed0da6a33e6c9eeb7f848dd32788ccdb99`
- Body SHA-256: `80b807259d7a981c9acbfe7f196497a2619985c223d856b1e46527d1d0c634c1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=23, price=20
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
