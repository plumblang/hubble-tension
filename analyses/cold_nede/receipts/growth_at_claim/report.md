# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-166611c8b6aa2d98db5e50db9b94c762eea1fcbe05efea4f3925625ebcf56b44`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `b45a5cee04b3ffd5257207d01c6b09d5d08d12a12dbf7337f60a1ac6e4e8746d`
- Inputs SHA-256: `8f493b101767265f5c5bd1721f396c8b8669c0d61821c4baa6a701efcd26bc44`
- Body SHA-256: `9f50535c133944f9a5ff6b9251fe05c698d76a2810551783b1553da03b68c83b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=3, candidate_assumptions=1, price=23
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
