# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-f50a26adb03718cc5914e431c6c5edab453232fbc0df9a8a4d049416b106aaac`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `a20758ad47c31ec733ffce6f61e3a533fd21c5a215dadc9760b967137c599f28`
- Inputs SHA-256: `9a76e6847e62f5df3e3a4152854160989cf1cdba5d5517fe0d7ed3fdf0a3135d`
- Body SHA-256: `6e61401b43e9d2efde1d7153a2db6fd78e8eabcf34a1efacc2c740a778e4cb5c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=9, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=8, ontology=1]
