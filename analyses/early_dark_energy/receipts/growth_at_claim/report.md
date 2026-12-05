# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-9c21bf25ff89d51c96ea928804550da8a801862b9492288340b2df510d8b3141`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5aebe63ffd3ac3f7f7a37915a1e4a45e3aff9ba03e31d83a4ccb980a2f8951ae`
- Inputs SHA-256: `b348cfcc82fa004cee83d7f8fb473081d54e7fb40c4ef798383455f472b340e9`
- Body SHA-256: `e6aa31659b8036e6c3fa6cd2fa52e676fb0b1780f657a770fc1ef553e0ecec53`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=12, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=9, ontology=1]
