# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-0930d61ce71e974d1618ff0068eb1979dc6e99858a4127bbe60bb4e36cd7715e`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `2814a2eff90542181086673cbfda8cbf5e069b020126e29ba91e54661d43403d`
- Inputs SHA-256: `bf59872bec78a197caa6d43fd611f402a3f554528b5593ae87280e5b65dfdb40`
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
