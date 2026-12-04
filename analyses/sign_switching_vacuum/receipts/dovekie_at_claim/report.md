# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-f6a1c11f5d3e011da15bdab312dcff9f17a5e0525ee833bce56f1e34cbfe049b`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `cfd8af52835691c0a8f1cde9666f1fb468f1984163deacb4b8ee09b1cceedcf4`
- Inputs SHA-256: `d8c0f9b26d27b8273a3f7b493b1cdcb30206dfdc7bef8c43415f70bd69298b8e`
- Body SHA-256: `816d30566d94aac9ca6ee652db2af7868efecb9fb7ff2b20122b491584c20e08`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=100, dropped_assumptions=8, candidate_assumptions=24, price=111
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
