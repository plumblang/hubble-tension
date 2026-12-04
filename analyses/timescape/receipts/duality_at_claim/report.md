# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-e9bfdbb539cca300260dbe06797e3eaa037dd8eebd91b3176b21118323522fcc`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `dc492464899cc54f78db28ba9b16e962e5aacdd2ba41c304dd14eda6609393fe`
- Inputs SHA-256: `2c9eace68eec8a7db61f59267f176510de179694fda5e46288b3fbbeff40f036`
- Body SHA-256: `aba9b5430627da60f2da7b8db9927e2496bb7756fc0b7842d82712a158f349c6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=0, candidate_assumptions=1, price=26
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
