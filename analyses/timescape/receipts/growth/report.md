# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-2f9c050990a26f332d16328cd672baaf11d75044042236deb68042dbbcc62f5e`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `9c37518bd71adc024f483c4e16132bd101e86c190f90d7cda674e0003ab2c4dc`
- Inputs SHA-256: `099e00f581c07d74d990b35df76f741ee5ee584a796d423857e01294d60da6a5`
- Body SHA-256: `f9945ee00c785f74417055047b20ad00b9f841fa303af7749f87b88789026116`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=6, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
