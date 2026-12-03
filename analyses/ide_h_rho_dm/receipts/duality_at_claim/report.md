# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-2a40f8be2941f3672bed1c68ae6aff234d4200bfb6e5e99c5f901d2ea1aa0bac`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `df30af6e95a6dd445bb9f74d5b3312187dba9c8f0ea6fe20d12a4bca435bce13`
- Inputs SHA-256: `fbcb5c553ab65f6ae4db129d6da8a4512a75b09645f16350d2b7d67ee89ca29b`
- Body SHA-256: `0ce8ec637ae57c330c26bc527a390db6cdc7e535d5dd56a95412e6518de208f7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=86, dropped_assumptions=0, candidate_assumptions=2, price=88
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

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
