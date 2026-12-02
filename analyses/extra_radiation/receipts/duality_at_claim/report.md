# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-04cc2160f29c643cedcfa1251d35d22fd27b382ec410513b5bef81bc246785a3`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `bcfa3cf67a601d99f9cc98df293c660430e9e21d9beec078c7afb3e7665df671`
- Inputs SHA-256: `be90529f9888be5fd0f2c5cbdbd135c7feba7e2ae8054af19af56cf6e5a3f490`
- Body SHA-256: `7c0a83bd7e963c6c83037fe82f191a905de21ba63d8818a8c0a60f8b324a3f78`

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

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
