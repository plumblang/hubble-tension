# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-e6b7afe197ed90070dff3e4532b1b64a8cf71cf7afe602fa68d71c0d2e92a659`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `d6bc35d9556ee9238a9233e7d6f66318ea16995dc08a8ae9e17e08cacc722800`
- Inputs SHA-256: `05ab2edd24b692dd0a6498fe464141985966f15c95f6824bf30406c0a5906447`
- Body SHA-256: `b0971649e256de7c33891ce42e00d45fb35c875317829b05cea9cf63691f7949`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=98, dropped_assumptions=8, candidate_assumptions=11, price=114
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split, regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
