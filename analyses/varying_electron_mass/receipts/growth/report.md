# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-c356b96388c7ddd6b2329284e1a01771512f45edfb0681ac98e7072e3382286a`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `1bf5ae69e21836525f6f9b2a70f9eb261eb997d577fa1b2c41299160f76fafb6`
- Inputs SHA-256: `f5a5f89e223afba82a6390c95180e22224f934a7c280ead14a78c1dac82585dc`
- Body SHA-256: `9631fdb1198bf5e6d17058d2b95577f49eccc892c05592142c6d58f0af644cbf`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=11
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
