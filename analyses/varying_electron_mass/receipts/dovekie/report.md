# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-6c5e7c588cc79c51ad1018793a9bf654558eca6b99c11eeeb6e125b216b2cde0`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `5e59130de1a757277f526110411b5dadc1e58b60b2b1b1ab053cc0d748bf3d7e`
- Inputs SHA-256: `36772f4f9dd16f6c098cdc23009045448421ae92334576bb7998f90d51d58510`
- Body SHA-256: `2ba2d0667ab681ebc734e89e02d0578c5325eff21614c8773504171260f67c6b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=19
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6542332078357881/281474976710656, 6542332078359693/281474976710656] (~[23.243033, 23.243033]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
