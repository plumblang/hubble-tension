# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-d50ca556d2220589ab15f758a7b3b2bd9adbed43550c4b968cd77d3a0588d0e4`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `6710b8f4487b650909ed8df2835a93204b9f3dacbee2e4f6df9fb3591ff8dc77`
- Inputs SHA-256: `5c1272ad72f0701abe2d6fc0d7c02a7e7dacf9b4bdfe4c4b6a33385b713f6781`
- Body SHA-256: `e033d9630ba6196d87814d03ea74c625d53a0a965d8d90ea48dc94e8eeb13218`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
