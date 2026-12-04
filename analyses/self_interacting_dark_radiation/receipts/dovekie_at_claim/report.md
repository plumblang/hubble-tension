# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-3991bc60b6d3c385d19f1b6edfcf9f268f5d034f8fc097ad416199531eb5fe98`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `4e6cba2e71f9cfe5c80eac423a73a5e86f91525c716e057c93bf7bb46ea1abd2`
- Inputs SHA-256: `a5b4dc6a76e39a39c8176a922db2badcb44f0689dc736589f519e89be661019a`
- Body SHA-256: `e0772e76d500b81b5b4945de7f107cf61644d9dae130e0f483fb0caeaa0034d9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=6, candidate_assumptions=6, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548421124512963/281474976710656, 7548421124514867/281474976710656] (~[26.817379, 26.817379]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
