# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-68825d8b59de731682406e7549d6b4b7aa30b1867f4d8e1a6b5bba302c9a73b4`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e279ccbf13dac580890c198085abb7a24d9bb5086567910ac9c5c52dcd1ee55d`
- Inputs SHA-256: `5161ceff3e5479e33274c64382dbb9e482d8f7ae33b34803e1fe797e9215df8c`
- Body SHA-256: `7fc277cdec34433369d48d4c60fdc7bf62ddb41300216f251027995c8eecd725`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=12, dropped_assumptions=0, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
