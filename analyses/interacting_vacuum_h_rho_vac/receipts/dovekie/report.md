# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-9bac14298b2afdd2ce4f3de37783da804d06b6820c654b27163c8631db4b38e6`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `083644320066b1d72c57938e3255f0287b156f9019e3560e13ee03907130ecba`
- Inputs SHA-256: `2b5122f8b8fccaf74e5c5e5e062db093c0a08362e18f9b4cdca23ed4ac4612a1`
- Body SHA-256: `f4d091a9f064c68581b9f008ebb161807af93b9e265b3985a22b7b5b58ee33a9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=193, dropped_assumptions=7, candidate_assumptions=11, price=207
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1733322039072527/70368744177664, 6933288156292003/281474976710656] (~[24.631988, 24.631988]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=16, ontology=2]
