# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-186fe06a23757d7be1f2388a1cd80e1e3f5271cd0e2a9cdef021cce6da7666ae`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `cb6ed6922bccf013dd02ece3bd53c538311ff0c3902b308931ee13ecfde5de9f`
- Inputs SHA-256: `c0a02760853bf3b9d71d57adfcb1b377a8580a431209afe9e037a4c5fb0cb9b9`
- Body SHA-256: `5b4eb1105642a9bc8c2447dbfe5e8467294f063b7c4a929765272059567c00c5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=0, candidate_assumptions=3, price=101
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
