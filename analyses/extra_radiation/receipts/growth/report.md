# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-2069b5dfb31d9c8fcd839ec4f86954898b6ac4867c905bc08f0f7378a5b3ec7d`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `cc2f620d4d61ddc1ba2ba4c07d7b199c731f02fadbafa04a6b1bc1355ef3043f`
- Inputs SHA-256: `1523c0d0d93d4e95f2b1382debf2ccba667d0e63ceb07e4d62fb1b246e0e0208`
- Body SHA-256: `f71af534772c5691b723045fadad066b7b9d3e5dd1f0b8a8bd8ccb80c61ab667`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=8, dropped_assumptions=3, candidate_assumptions=1, price=13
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
