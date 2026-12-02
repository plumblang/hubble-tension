# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-5758088f129eef1573a62d8a61719a88df26008c39c630a4bdedaba988eae44c`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `4434c3affbd562476c6cfa86a9d0830a73518318a107e73a075be42c57c2507a`
- Inputs SHA-256: `a69ff06ff7d915ef09ffcf399cd0a94e3e4d8e780594771dcab442fd3e91768e`
- Body SHA-256: `1d7b34804e6156ed8ac3b7db6c2f5c988f3503530acf8977d0d4e6ed2b59a98f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=3, candidate_assumptions=1, price=23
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
