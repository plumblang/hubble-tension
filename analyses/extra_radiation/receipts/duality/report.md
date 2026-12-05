# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-f1c92a5151c9a1ed6727fe76d2c020ea993746595ce9c11f173fb3a0c7edfc05`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `8742cad0bc576c509b2824c9389298ed7b59449f94ac046da3cff2eb311bb8e5`
- Inputs SHA-256: `2385cacb21adb4588173a1d4ff1da0e76f28563b46d217d2a371e9ed7cc4f1ca`
- Body SHA-256: `54eaf33e1819caf76f1188da4fc09d9bcd5d79cf9eeabc094cc9cdc71cccb104`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=2, candidate_assumptions=13, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
