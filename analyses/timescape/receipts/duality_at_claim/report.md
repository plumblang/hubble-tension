# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5bb1385a491d86434d5da4afc1632f60a9e91b594b97a228b484d39a9349cd61`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `006518ebe4110168672b4fad51f2473574cb2a1a73ec400c3e9891e54ef775f9`
- Inputs SHA-256: `cfc25cd2924490f591294a91387373a0b5bb47c83628c99487a9deca5655fd8e`
- Body SHA-256: `5b8cfd80aada11b329b31f5356e376fb8a7e6242151003bfc4ba5b32a7ad8dca`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=0, candidate_assumptions=1, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
