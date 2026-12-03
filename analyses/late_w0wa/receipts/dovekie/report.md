# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-da912de96ef8794859d7d592390b539b0180ef6c294a01abf3986b7480c05132`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6bef106565d53af8680eb51e0b8f3c124fe5a1e86568d8733da4dfcda27567c9`
- Inputs SHA-256: `ef21fb6ca3c42c591918a94ea58b6a23ef7c2ab215076e83b8109219120f18c9`
- Body SHA-256: `104043114145903c47e1fb2811dff01d8521dd1abdc0d66ffd305f656603ecc4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=8, numeric_literals=10, dropped_assumptions=7, candidate_assumptions=9, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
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
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
