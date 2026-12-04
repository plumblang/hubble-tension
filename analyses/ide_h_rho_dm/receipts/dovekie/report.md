# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-001536e39859d0b121462727fe0cc9fcae2eb23868329ec746b3825e8d605ab2`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `9dfc3f83289dac38e8b6d4d6146a4e93dcbc5f99c214f7be1a035371f1a3a78a`
- Inputs SHA-256: `f48ab5526772222c9ec2f3a0f256d5856446f0b2a2f2fb528f9ceaa5705f1066`
- Body SHA-256: `f07a7cddaac3830e240429e79e15e5991ad6df9c49afa66fce777a49101a4ffe`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[909153520840851/35184372088832, 3636614083364339/140737488355328] (~[25.839697, 25.839697]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=12, ontology=1]
