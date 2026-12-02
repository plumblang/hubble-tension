# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-034b2923d790f48eac6c3487a565f3802b7407f8f60d2e29c25a5da6280a8375`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `e43aff4d294f93874d423b7e3e1c05d21759c1bea6e18bda35644738a508492d`
- Inputs SHA-256: `655e11a055ed4faedd3a59cc94262f401bcfff694510bdfce0411b2ec0c26a00`
- Body SHA-256: `4692acac3ad6d839ea3723c75884c590111a2a96aef88ae2598f345738d08ec7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=0, candidate_assumptions=1, price=20
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
