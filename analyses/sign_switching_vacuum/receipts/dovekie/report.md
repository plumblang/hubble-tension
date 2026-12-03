# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-a01424cb17e95631e5bd81124f2f5dac52e6e9af92dc4afd8ff945322a95078f`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `15f67c9643a8e699585512d4ea8c9363ff5772b6834926f3728115f20898c9c0`
- Inputs SHA-256: `e0b7f6114bf37c00e7de76c2ba88ef69a8c2d2ce3dbf9b15a65730fd76d566e8`
- Body SHA-256: `65412858705c915f7dee9528464e0ce95a5a677c6e839e287fdc6b04b7efa9c8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=97, dropped_assumptions=7, candidate_assumptions=7, price=112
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
