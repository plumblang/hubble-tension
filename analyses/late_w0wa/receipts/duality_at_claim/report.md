# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b86550c8f525d6220ac41b2c25903f3363e95e4a615c626c978911568507db5d`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `d3cfb84febf31da2b7da98595f8edab296d1c3423a6f77e4612c950cf1fcae91`
- Inputs SHA-256: `fb681719b94db336c254bebe6ad603906205cee04e5e229866a79907bef64ba0`
- Body SHA-256: `634404299ff429218258e7190be546aefa791121c956d63127d622aefed80b27`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=4, price=19
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=7, ontology=2]
