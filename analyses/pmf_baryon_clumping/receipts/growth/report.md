# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-cbfc194e6e47b1890dbdd814925a464e9ea05a2a16a875eeaac862b609fd2c71`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `3c66ffd38b4cf7a6adfb99eb7c7a5b9bb71cfa02776b9166d4e8ee5785de269d`
- Inputs SHA-256: `5230f9ce67d4ca47491771484173783c647cc90806e5adc92e8835ff6669fcff`
- Body SHA-256: `27c8f40b19d8c11d3964707bde401fb02375d79fc6d938da10b2565c82d9de07`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=3, candidate_assumptions=1, price=35
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
