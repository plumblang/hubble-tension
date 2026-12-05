# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-8a76b8c4d38560aa018b443ac81576502e238e5d0ea56c31ea166ca9ed819bbb`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `760ae72e28c86b4d37fe0c1c1334c197c833e7b877783b313be7ed32544a2d7b`
- Inputs SHA-256: `c3728f65e4d6a9f3152cd24a7daf15a6701edcecb0458f68667bd9bc78b166ad`
- Body SHA-256: `ce63072b0ff96aaabdc7c1d255ac508a7197f66b5c24d2a051599acb086a3f4d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=82, dropped_assumptions=10, candidate_assumptions=10, price=99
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
