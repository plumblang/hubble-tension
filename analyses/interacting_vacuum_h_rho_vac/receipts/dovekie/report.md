# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-6316b435b3e1e98b0ad0168784647600b0818a53d6640b97dd9cea726ce27161`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `15832483cceac634352ca5be45884636428934ec7ab74eaf548f369193a6adbb`
- Inputs SHA-256: `6ae8e73d49c148a244beafea27bc1c7264b688d00b5dd521af8a8c6d0aae7eca`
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
