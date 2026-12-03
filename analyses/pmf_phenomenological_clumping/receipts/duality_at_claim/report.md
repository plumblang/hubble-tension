# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-7ff258fc3966c6a0f1477a302b378e9f36ba7db7969309d44b19dc8050422e40`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `2814a2eff90542181086673cbfda8cbf5e069b020126e29ba91e54661d43403d`
- Inputs SHA-256: `544295a2ba0f4596cec34526837e2ef8e70cef6554575a3de68f3704573ceefb`
- Body SHA-256: `8fc68b74c307f4d5ace3571e9abf183d60ba1cb0a68a690ee32105e64246d38a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
