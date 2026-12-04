# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-002e1e3d4931ce763ea67e8e629558b0f4d2401f6cd441f648637ff820bb7f0f`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `133bbd041556a7c53b5fa4c3f44b9150aa03e03da93d52467a49c48d09d148a7`
- Inputs SHA-256: `1a6c74867a41f74f3f4388d414105f1bfd79d735ca3a012b772772077fa5771e`
- Body SHA-256: `c40561daec02a5da36e34e9f3b2b7bebe05fa9aca573bd37534f95c6a135dc27`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=3, candidate_assumptions=2, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
