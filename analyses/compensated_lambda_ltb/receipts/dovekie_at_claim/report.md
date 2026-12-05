# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-938443c79d30905d82813229325fbeee637251bd1f94f898efdd4f04ff8660f1`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `50d4dfe6113d47f9c0c95305c7fb8f758a65c5d9d0ab07cc8b8cf3ff43f60ac7`
- Inputs SHA-256: `dc1ff48e90ee3c632d244991e4e40ac22cf01893ab3a0a16e1e86513336b8deb`
- Body SHA-256: `49961fda622f591ea48d80e4fce797c92401c51aceca6a764641bb7a04799966`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=10, candidate_assumptions=14, price=36
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
