# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-fc8ce75ac10fe01ee85c72b38c446892c8e8d2708dae5cfd3cfa0f903012c0e0`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `bcb3a84f86621f16ed133264b945802dab6af617872c1a90c7dc464810d13931`
- Inputs SHA-256: `e20b7a7e0effbb1d8e93e46ccded26e270924b617ceeddd202a9632209a9275d`
- Body SHA-256: `3eb43a8543e243b25a428073bfaebd2b08fe162c638370b91394947a26723223`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=14, ontology=2]
