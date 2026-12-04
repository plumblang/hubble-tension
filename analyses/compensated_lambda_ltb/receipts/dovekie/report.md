# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-dced99fecb867a45deee8fb98bedef65f9b862036e9ac659d2e5814a8751ec76`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `6db6ec43104dc304dd4b2f3c5617de6e88d1c2a2551d4e6777b2ac65ec8f568e`
- Inputs SHA-256: `74b1399ac529306a5ac3146ec315c75fe360466dd81b52dc01d235c45a1c4399`
- Body SHA-256: `1b9076f7264d5ec3193462fbcb4718b6330115d22a669ad4aeb70afd2711fd76`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=11, candidate_assumptions=8, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
