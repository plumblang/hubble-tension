# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-a0acac01d551a817c5953876d3d455009e3a96cf728d0525857480116307781f`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `0788e0dd85170e93662b456b4508b202d9975e8e42333360445a04b1242ba523`
- Inputs SHA-256: `e6233fda291b211cf13cdfac26fb68837f02b390e50a0d5205c04b83bcc08210`
- Body SHA-256: `26cac98991f61555f56230b1f803cddb6d1d0c703b9dc6a72864a2224b330eba`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
