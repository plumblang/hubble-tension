# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-00b7824f384b737f5a65ac522e285815034b9f7c8451a110cdcd8c99c74e303e`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `847696d729fa10007ec1c34c85a2b09595f48c4b4850f09352c6a3d1122823e4`
- Inputs SHA-256: `6f6a0eeac4870b12a04981d246353d8a612118dd1a19d85055cae36d8a703606`
- Body SHA-256: `c498750f416ec02fcb80e5494c0fd2e93a2528b429ae204b18a2bba66f5af46e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=0, candidate_assumptions=1, price=26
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
