# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-6a810f97fba6d01c4e64f1d21138b2e1884643b68a73e663657007388ca23f7e`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7464b661f7d31954633d6748c89a531684ce82a6f32030c66fef083dd49a54ab`
- Inputs SHA-256: `1ebb5a6e8f81c6063823ea4de92a875fe404ebd46510269841725be3eca0cd19`
- Body SHA-256: `a9d31377d61ca78b7a85fce28c941ac2ef26585c349521eac1e150f5788de170`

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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
