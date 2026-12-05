# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-dfb308d51cf7a88a65d8e3301cfa8931ab0e0d0a9bbbb5da67b872e6bcded1f2`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `0f0ba641341f188c83f4497a1e3cb80d34ab9f3087c5c0b6ddf5a450f51e0ad5`
- Inputs SHA-256: `19ba69e9551d2822c1569ab77c2859192ad4b6f9735393a78def593fcc1b6ae3`
- Body SHA-256: `6d6c67d05e48d686a380dd9adc84dd37b53a2f2c6a99beabe6d792fb0da08d09`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
