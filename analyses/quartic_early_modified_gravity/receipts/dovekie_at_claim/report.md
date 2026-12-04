# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-8aa8a35af2c94f0fe6bab6660dd39741a77dab80d8dfcbd275032170ae640dd4`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `465b7d656328b049d36a9d6d890b615a421d30ad8a4cb100511953acbd7ac644`
- Inputs SHA-256: `cf937c98a6e7e00ee5f41e1726e2a5ca2de4cad5df0728be673e2d3a55ce6f70`
- Body SHA-256: `e12a322e4caf3293a372ddb4e390824b938d532b00734ace89443e716c583bd3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=27, dropped_assumptions=7, candidate_assumptions=10, price=37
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
