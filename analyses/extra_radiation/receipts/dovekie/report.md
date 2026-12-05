# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-40563b1438fd76d43c57aae0e8934c6a523e0c3b9ec303e59b4219465420bc57`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `62d6bc18a143299f8f39a0f4a7db0d13cced1ead7425d5ccadeb34e3ad3584de`
- Inputs SHA-256: `0bbf835274b23e844e07375d34c65f307bdfd51bbea77d1183558b66e184c4e5`
- Body SHA-256: `a83e2d1987872901b309f6e6ea1a3d325a2a90d1a1806b7464327dd91f1de076`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=6, dropped_assumptions=7, candidate_assumptions=14, price=18
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6529559205537521/281474976710656, 1632389801384833/70368744177664] (~[23.197654, 23.197654]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
