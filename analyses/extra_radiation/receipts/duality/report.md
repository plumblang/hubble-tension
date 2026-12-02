# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-985db1c3cc4566a02dfd99940781837166c283fb3a287a9f6d3abb0d3815c1bd`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `ab87be43ef844674fae570e138d30b30f37dc5d3092f9a939ad85c9728db4201`
- Inputs SHA-256: `c1e5ca43c7b21a79aa01ae4bd72adc8d8a0e638507ea6f89016d0387dd9a8335`
- Body SHA-256: `3030da441639b71bca04d2b370171f222e7a71c090f9087f9ecf4da834e85a8a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
