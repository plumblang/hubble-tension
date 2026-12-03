# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-6c15b518ef904515a99d02633b9c49a8eba212d4d6222d82bd8367c332fa070f`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `8ef0e29956362a0c40154e60dd988413c6f7de1c8c6c9ae2af8b8d2a80905f22`
- Inputs SHA-256: `99fa8f574ae94c0b70fb53c31e1f601936e8f3a1299f55fa0b2b9c651be7fe4c`
- Body SHA-256: `ea4e3c29f2be24161e3a94f2f7b867ca64a6ed807f2a4519da5707ff08aa1f57`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=27, dropped_assumptions=7, candidate_assumptions=10, price=37
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
