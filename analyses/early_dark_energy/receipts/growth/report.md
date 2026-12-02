# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-796cf11f911919bf19914493acb4fcb01ede1a499b856113adb89605a917893e`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5c7dc1a9022888c39b4b7427d01f259380178e6e9e49ae0cb6ebdb089604ade5`
- Inputs SHA-256: `285d64cac8430073a6bd91d0b95b60f165afe8c262f80b7750102b96e1806e35`
- Body SHA-256: `9d8a207e352c242ed7d622fceb618cc6ba54b845835759907bf1186830062a31`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
