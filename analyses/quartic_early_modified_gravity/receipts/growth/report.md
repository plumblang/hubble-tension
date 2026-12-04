# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-c1be2c1f440075d9faa790ccc0370c79182f837464304ae695e921cbb7719f3e`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `57836f8c9442b117cf6316b6355c691c8690022def7111e3682086209233ab36`
- Inputs SHA-256: `c28792d3ffb00b2b827432deadd7a4a9dd373adf655ff8895054fff16352957e`
- Body SHA-256: `55af1458ce8b20e1890a7676b546e81fd3fbf0d90ad9b5b38654f476109d1c1e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=3, candidate_assumptions=1, price=23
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
