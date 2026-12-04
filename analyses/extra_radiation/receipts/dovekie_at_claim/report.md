# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-46bcf89a573e18ca49009050df868e8d08d18c2c306abb5f10ef7145c8902839`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `30f4a80f8d1190eda7cdfe75c288b24f77a72cb83b07ad861b0ec6f434e3970e`
- Inputs SHA-256: `8bbff7080fa7675cda0d406d4f432bae757ec09a3f611a5dd59eef42376e5d03`
- Body SHA-256: `2db9089bc8c15b962c272559420cff49f9f61b2343e21f718992cc4e7f581806`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=6, dropped_assumptions=7, candidate_assumptions=14, price=18
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
