# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-66c675c16384bb7313886701ed8d5adb5b9212b6aa1e71f6e84096671400a0dc`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `3cfb9743dd045a369cfd4053efc34bceb7dc5fd910d3f177ed9dcf64487f8d0a`
- Inputs SHA-256: `ea3d57d1b3c7a087bd99a91af8f92e4738ab27c77daccf512e6b300cc1400860`
- Body SHA-256: `cd42b497d38c15854a471d88470618a29ac58ee980d920a7649bdf01da2d43fa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=2, candidate_assumptions=15, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=3]
