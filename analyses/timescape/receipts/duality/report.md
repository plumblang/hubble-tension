# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-0f7e38bce8dd8a7cd0a0949b817118c49fa71e16a48bd483ff6f81226123a2f9`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `3cc35f38b71420811a90c6808560b9f79d88daf53bebd34d81121693cf476075`
- Inputs SHA-256: `5684ac4008dd98826eb712d9101ccab3c09baaea3b3471b009f24fb6757b80de`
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
