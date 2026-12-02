# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-9717073c7f3faf53384d02133481eb5a7860fcad64f21e785516092caef106ec`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `62c11c9dedb3ef9a5330624dd861ef7e12f9c032e1bd5666d9e54833fa01495c`
- Inputs SHA-256: `2107bf79a277d428c37b8fe6d09d202179c272666b2a7cb0ba0c557aac2f2359`
- Body SHA-256: `0898b8dc81a2eb288f2232d6f31b28721ea1541a6268b33a1ed4c15d64fcd829`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
