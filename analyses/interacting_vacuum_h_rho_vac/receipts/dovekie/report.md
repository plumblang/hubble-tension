# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-d684e7509202a8a91d85dddb196422f979648141bb5b63f0c4777f0eb08384ae`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `15832483cceac634352ca5be45884636428934ec7ab74eaf548f369193a6adbb`
- Inputs SHA-256: `5560ec5eee0b1005c2cb832727171fd8bdf1d2e278c4c414a28348b3695dbccd`
- Body SHA-256: `7d4944a04741e33e0c8918b0a0e1bdb0b1a444e0831b1668ed13918a480776a5`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1733322039072527/70368744177664, 6933288156292003/281474976710656] (~[24.631988, 24.631988]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=16, ontology=2]
