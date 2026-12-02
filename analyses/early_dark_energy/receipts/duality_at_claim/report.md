# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-345c8c0d7707c64a433219908c93e932d37d9c261b03f692e1d4d11a15bb375a`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `3f5fc82306650731885b557340ecaa8caf6ab8ad8582cf517bf18ddac52cb3d9`
- Inputs SHA-256: `7954b7baaa7f0053d439eda17afb61df4591d9ecc6629fceed69614dd2fe09f1`
- Body SHA-256: `40d0b375864aa92ff033b5d6c2b940698d3e5b8441c4542b941255f33297d99c`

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

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
