# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-9d4717c20b00f862126e45465ef853242f3aa65907ee94f91a8f21b6f6a68374`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `dd1a7771c2a5bf490d97d252bded91fd56d7518980e21ad2e72b900570245661`
- Inputs SHA-256: `81def5b8201e573233523ae211c5904f898a2543089149e9e2c2060ccf2029fd`
- Body SHA-256: `52cf5ee1f80fa82970e96463ccc5562a3f53897a86fb56f708c0e2a8701ddf57`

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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
