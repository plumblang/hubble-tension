# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-dfe4d07ba5c4e77c22918cea590225767804f9082f0feb42f4ccc17b2492bb79`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `6aef79ed2d4331e600d589552d0f5ab6047521e85920b1b028d1159cf1f2787b`
- Inputs SHA-256: `7ae434e39ac5f7f1103789e0ea88f25f23aae76035597acac922a16972a82d90`
- Body SHA-256: `1eae96550c1ed91f7514f81ec1b91186072bb11ad34c0095d25c46dd44732340`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=3, candidate_assumptions=1, price=17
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
