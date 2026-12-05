# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-1d69b835aa5a3d4797b0e1204334caa3d9f75ea93743302899c27edc96349ced`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `c195fcf1188a358061fc4c1073cf4aadc03a1934048d9fbd04bf42bf47671e20`
- Inputs SHA-256: `cb8c13b3c93cf32ef68c474bfd02c9616b5c45d4edcec25ef5ec0f31a61a0e58`
- Body SHA-256: `78741c8fbe093a6698c3d6725baa1c87e206693fdc8e1762bf2cd0d4e0d8206b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=13, price=21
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
