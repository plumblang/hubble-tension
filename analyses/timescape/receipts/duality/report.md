# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-bed48c6b43973e518fb311e602646f7f73f716e83ba7802d6fb4eff3b06bbed8`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `85c905d4a2279992bc72343616dd99f403e504239398d56c4f95a1208ace5f5e`
- Inputs SHA-256: `4b413c2a5bd4651b6d04d79b242c504e3987ff16f9e437dcedf8ef807c42a918`
- Body SHA-256: `c0fefb67285dea9821aa7cabbcd6c570d811beb1ead12506396e63432abbc7ee`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=6, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
