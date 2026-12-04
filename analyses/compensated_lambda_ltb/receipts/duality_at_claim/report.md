# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-c979a739494a01ff7f12ebae520f1dee575ff03dec7da8970f6e5298ba97087e`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `887283f8a6a9c0cef6aafce1b515e9633540738c6680fc3027b4f1674188aa07`
- Inputs SHA-256: `13853b550dd875041868db717d39567b0628570d0c9a3b69f757adc7d93b5204`
- Body SHA-256: `0a2e9e2addbc7c36e8c9a4c82aa9080c0e06926b311fbf689d1d85c96683052e`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
