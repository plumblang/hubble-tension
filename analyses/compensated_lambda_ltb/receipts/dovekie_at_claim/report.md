# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-e6e7f35e0cf34ad70dea73742938698949ff2786d60092e654f91246ac49686c`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `138da0b89c09355f6fe659b23b682981307ed1b64e58e168a7b34a05cf4c1558`
- Inputs SHA-256: `79ec84e02100932bb03f994758aa3be31f0be3084399bb7607c9174d1b308a3d`
- Body SHA-256: `d14468014a5b048a473132bc840dd6644874a0be01434903f9051b24527c3729`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=21, dropped_assumptions=9, candidate_assumptions=7, price=34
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
