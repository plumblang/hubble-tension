# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-b8b58a727f991e0886c83e2289da85d38f37cc72f422e1cd0d12d5d5c77a014c`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `e9289a070285cfa5ee439b14345f33ce9c25dd479763e04b6754f85d442961f7`
- Inputs SHA-256: `cddaddf0b1a5f1d85b460ea109871959291363d2c5236bae9482caea3bcb126c`
- Body SHA-256: `5281fe3ad45195d385fae18d347aaa0a08e3c0600a465fc7357ec087927b49d9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=2, candidate_assumptions=14, price=27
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
