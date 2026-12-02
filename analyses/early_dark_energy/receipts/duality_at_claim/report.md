# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-e45f603acffbc5dc2cf60e3045f891a2c15082abd0f495f472f125b6bc9f7450`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7df365a62618b42371a3043812c04c9075e7502c8782c6af949abc84fafce832`
- Inputs SHA-256: `f211b1f35df95f5737c5625f25846a44999f29fb357498d03f3fe542ca92b244`
- Body SHA-256: `58dc33624e10d2fe8f121fb1b93b72a5fee686b376722dff448e69492f00e3e3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=0, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
