# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-d0b291da8b652e85ceeaf9baa031e8aea60e91b71b5c98945a72ec88a2c32a00`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `612bdf86f11c2649d5b81d7c80a39884fcc59a0301af7362c38ce357cc739fc7`
- Inputs SHA-256: `d2ebb5127772129f339b0ed1e4063cac2d3a2aa6264cb872ea924f80930fd535`
- Body SHA-256: `99e48c9a36c2e8b623af63dfaa0197cc5d04eb492d718b8f3a4e5aad5e88be22`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=14, price=25
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548176600891709/281474976710656, 3774088300446805/140737488355328] (~[26.81651, 26.81651]))  [assumptions=11, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=16, ontology=1]
