# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-66b388d735fcc641fbfd81b3a1406f4e7bf404461ea23f5dffb14bbfd32b738c`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `936fa7af470a721d4733dde2ba8f895753a296fc45511c17c1dbc62364892fbb`
- Inputs SHA-256: `d146adac5c7f73e10ec3418097d10edf8f35d69e681c10545afc4ca521fdbe0d`
- Body SHA-256: `3e08183a4c4ab0f962a66f33e7b79192bb26dfa14b67d3fbc00de25de9c3c68b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
