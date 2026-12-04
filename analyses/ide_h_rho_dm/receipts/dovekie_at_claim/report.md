# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-67dedf784fa10c8f414e5b49449feec7996feac960709fd3ab389a3d8123b10b`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `144e976ca1ec6c9457505a751f06ed929850e3e344372168975e0ec02861e242`
- Inputs SHA-256: `ee104ae1c9a45fd5f1fc08115d80e0d5c9c9d95e20310974eaf46fa1136c7856`
- Body SHA-256: `7902b599609150c081926259a734c3446d6e3e31ae0d1b9d384bafd801316e21`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=82, dropped_assumptions=9, candidate_assumptions=6, price=98
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=16, ontology=1]
