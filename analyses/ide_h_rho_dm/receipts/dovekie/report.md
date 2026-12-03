# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-e307f51cefc8a4abf35d3560bece5fe6c3b87389c7d87ef4c2cee1edf744eb97`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `37785eea3408ec8009585853b8187296c5ddaa3c39ce89420760dd83100d12d8`
- Inputs SHA-256: `2cf1c214126fff2be2d4636f98af42471e20623d71a613ba7ee070cc65bbd867`
- Body SHA-256: `a73f5ef23fcb5d6a0d431438e76724e8b8a10725adccbcb0387982033212cf41`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=82, dropped_assumptions=9, candidate_assumptions=6, price=98
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[909153520840851/35184372088832, 3636614083364339/140737488355328] (~[25.839697, 25.839697]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=12, ontology=1]
