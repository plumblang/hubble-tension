# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-f1e23007750bc294870d63a777faec3cbf4c811116b2e1dc7af0e4fec3c058ec`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `e96d0a22a8ad5a3a68be37ef1548a044d396260f30558648b6bea11f8cd70fc4`
- Inputs SHA-256: `a1f90e741a6150d5ce5191ed5bc41ac09731586d4ea6c5bbd73edc9e6bc20f38`
- Body SHA-256: `b5f3fee1684e104936f6ee1966f8fe27bdd842793f0d540bf7a5305ff31846fd`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=13, ontology=2]
