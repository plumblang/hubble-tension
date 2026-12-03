# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-cecc0dc4c3aace908c5b44a44acb0d2e853843d1729b709f1b97c9fe81be14b2`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `399796a4af209df031f7c4018d0dd15a3ca21ca0dac3c8d4959e072ebb9d4f6e`
- Inputs SHA-256: `310db517aaedf604f3ad2a5b344d5bb564a0bb74fe0b59e7019e0ebfbe4c608a`
- Body SHA-256: `80f83d271cdc35c8e1d651503f1881f5b8370a3adc6473afe872c450f1bf1cab`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=5, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(DomainViolation): prediction `timescape_dovekie.split`: certified_root: residual is not defined throughout the bracket  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
