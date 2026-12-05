# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-61ca8dee6b95ee519d26f6a3fe368147d8ef77c34ecbe35fa5ba3abb52241183`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `fe4675ff74d39eaf1380e9920cd97d789012e22f144d1f2331df7aabeb9c951b`
- Inputs SHA-256: `83b2c6cf902edbc34112a5f6e31a5c9573017fb24fc23fb1327c2e8612a3dda3`
- Body SHA-256: `7200828424946996b0aedf746f235e80909aced9b27e66eef0a23d42837ab158`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=14, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
