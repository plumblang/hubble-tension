# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-62ea8456b64d7e800f43780b725cbd2132879d45fc85472971e639498c8d6de9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `1b8bc4159a1b5e29290c7ab1c33bc0dfeee135d5e596384425a36a790eb33994`
- Inputs SHA-256: `bc2b2316e43004dd6649c1eca70b8681af6ed94f6160d5cd87cb7972dd56c0b9`
- Body SHA-256: `ecd3a07342cfbd60ec8091a67e86e67aeab3d0219154c46127720827590a5512`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=9, dropped_assumptions=6, candidate_assumptions=5, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
