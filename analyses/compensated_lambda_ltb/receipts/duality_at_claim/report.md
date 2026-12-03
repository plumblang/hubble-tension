# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-2d88efdf92c06d43fd9c78116dd61bafd1377febb76ae725b16a1669e74c59d6`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `52f30df126362c5fa4114e1ec930510174c874f9528e24c752d3ce2e20cd42cb`
- Inputs SHA-256: `737df440de6ef13953934940f29ce79ea7d602bf39bbb5623127dc286b1038a2`
- Body SHA-256: `5277aca479704183bdcd6a4f4afbccfcd0987bcd1e94eaec68e981d0f38a9edd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=21, dropped_assumptions=0, candidate_assumptions=1, price=24
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, b, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
