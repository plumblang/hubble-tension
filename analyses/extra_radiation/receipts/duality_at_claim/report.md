# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-57cf4702b1f8251527233d24faefe8ffeaddfb7055dc6ad529d2ba1f1e95d82c`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `32f8f7ccf43a3af56464483a7cbdd560bac3509319e36d4b401ac1fff7a1bff8`
- Inputs SHA-256: `2d5ae7dd3949d93283a021303b867845f5206205ef11cc527bccb8711b465e3c`
- Body SHA-256: `fee592ce13c857a1e4669577682e3a3f413d64839d7ae5b018b776f77a619612`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
