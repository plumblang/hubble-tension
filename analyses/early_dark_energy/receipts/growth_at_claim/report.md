# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-43518d662db603bea61bb1bcdd770cbb5bcfcfc5abd06ede2ba5d45fe7f9ec66`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5bf9d37dfdd155954a765187c9772055ec169ac6e2bfc9a576558169b672c4dd`
- Inputs SHA-256: `91172354212e3b12c0927fb706ca71b5fad9203e83aedfbc3f8cd18b53939f3b`
- Body SHA-256: `192196620969e6c730f55b335acfd5be74d15972b2fdcb9c47b72c9dd92c2a37`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=3, candidate_assumptions=1, price=19
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
