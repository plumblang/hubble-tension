# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-0a4823e38718eaa871674d54f0b5b26e53b9c4ca1e0c8f89c17c627165c41d5e`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `d885f79fa09d5b107422db7166afeb34134f6d4a9c9ba8d9f4a6d78dc91efaeb`
- Inputs SHA-256: `ee858811b5d00c41b7d88b9350894bbd15c6ba8ec7324f5662d39382f5f7df0e`
- Body SHA-256: `40a066bc57f0880b9e075de225a88aa54d597e3be5a74f99b3959fb4c83cc2ea`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=97, dropped_assumptions=7, candidate_assumptions=7, price=112
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split, regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
