# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-07e740fd86efd8ec264def37d04ba1d0f4af718c7031894d77b2fb0c21742ce6`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `108556be0f96f0bff244e967b27faafb52a2b34ca4c7111458b77e2090549c02`
- Inputs SHA-256: `f3c22714a182e69b0733542734acca7440d3eb79d5b1c72bdc3946ee12fc8158`
- Body SHA-256: `440b9b45dc95a6b1adb415156d51f10e84c1ccce51a8f16f41f3c92bb3aef73f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
