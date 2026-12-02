# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-3f5e20d411156f9f8753c3fbbbe4d2585d4e563303c680763357677f07a8a76f`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `d4318e268b9c90063056b95f3bfced94cfbf258f0b31c0a66dc7892634c4d6a8`
- Inputs SHA-256: `3acff1d37aa8c8d1f5c24a0913d5ec3b3234f73a368383e0603f5c1d83b7ca6d`
- Body SHA-256: `28216a216d9ed2cd4e919e84cf8d4282405eb252c6169644016f1b8edc39a22b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=8, dropped_assumptions=0, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
