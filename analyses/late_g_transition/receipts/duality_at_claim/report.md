# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-9d88c9df2472ece397b421ba7ae1492fe76f110d4d612d88b7fd570833e675c9`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `9bc1ad3c7bb1c05ee042f58a1cc08a5b952d4bae901ae98ffea6bccc064e10b2`
- Inputs SHA-256: `92ec92e06b3728265ae4f2a588470d7a061af57a6ad31a115a089fe954ff1b72`
- Body SHA-256: `305ff5381fae8c81cc3adfa4807d50e039e56f3dd1244e7331cccbd111a19dd8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=2, price=6
- Unused Parameters: M_B
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
