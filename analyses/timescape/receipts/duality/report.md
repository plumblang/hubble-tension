# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-412fda3c199e1dd506049df7dd8f7d722fde8329ffa1a26d68796d42b8b7c694`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `3cc35f38b71420811a90c6808560b9f79d88daf53bebd34d81121693cf476075`
- Inputs SHA-256: `1721dbad1a2d7bf45a3f74149d17b3558c7fb352dc037fe17b65e4dc90c64c52`
- Body SHA-256: `d72130ec853d93e3fe690c892601d3559985a1bb17e2f31c5911918a9c0e3390`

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
