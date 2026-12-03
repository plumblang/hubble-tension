# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-adf2812032c7584222b625b3293f216dd70800c5b65fa3cbd3651be275043f93`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `ff6fb8a9786b8883f3327a62dafe078b4e6b19f162a33dabc475763177458c92`
- Inputs SHA-256: `eb830a10fa00496b28fbdf5ad783ee12edae5f7c0a8ba49d7c9505ca0d1afa92`
- Body SHA-256: `51befcf258c974727c233f9f9c74f29b2337600c56f093ff59464c9c82cffc5b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=0, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
