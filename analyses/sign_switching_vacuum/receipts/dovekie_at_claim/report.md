# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-d707ad717356a6f72ab4bb03bfa69f03096775b91a33c6106d834143540d6934`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `b672d66197047441abdd9e718dfe315752524d8e7ff502b69dc526b4abcd4529`
- Inputs SHA-256: `eea24c69255b8006b67d443e388f94ddf6f361fe6b96f0bae649934dd5acb008`
- Body SHA-256: `0f75aef976a7359e9d97aafc31681bccfa9db9913d7e02128b22b29d620f5544`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=99, dropped_assumptions=7, candidate_assumptions=8, price=109
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unassessed` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
