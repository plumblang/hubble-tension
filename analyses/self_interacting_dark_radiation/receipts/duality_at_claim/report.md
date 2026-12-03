# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-aa1280ba74ce2587dfd0a575b9e65b59743aa1b982b27b1f3fa89b522a054a62`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `f11485e267603893ae5e8c340b6a5b3a80550c87852dc8eab2aaba976f4e64c8`
- Inputs SHA-256: `161b178e5cc6df629103fd80f902c9fc71e291ce483400ef0012c23f084137f8`
- Body SHA-256: `c86ce055df9d4640ac72e2097e53a4e5e3dee3fb61c4390f5187837105c3e486`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=11, dropped_assumptions=0, candidate_assumptions=1, price=11
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
