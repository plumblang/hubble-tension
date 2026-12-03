# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-c6037ee54004cd51bdd9284ed34f850cd1d17d1d3b34ba59a50dd5dd803b40eb`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `52f30df126362c5fa4114e1ec930510174c874f9528e24c752d3ce2e20cd42cb`
- Inputs SHA-256: `eb9f55cca8d61a13e05c3929014ec4a80756bc03d810e684f30ea9aa977dc886`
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
