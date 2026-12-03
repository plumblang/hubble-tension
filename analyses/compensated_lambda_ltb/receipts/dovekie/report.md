# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-58b9fbd6e2fa1b6ee86b5942afd32b5e9ac5d7a8655b7674c95548e40e23f20d`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `ddee8e41e312c9f757c6c0965af48af6c3a4683c92eab20cfcfd0be639781def`
- Inputs SHA-256: `adc0cdf8969085913ff39944be99dc5735e1f1f11fb33b2137964d26d9d79f37`
- Body SHA-256: `93fe045f2f92da225156a43685babb2c2deb44a8df341ed439ff6c8c536dec92`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=3, price=24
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
