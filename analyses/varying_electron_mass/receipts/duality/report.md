# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-7c2500a87c4480af7896e5748ee4485516d1a63e8a2bfaa4f6db84a64a1b13aa`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `cd9493902d80554e1e8ceee7df0ade5efdc4872bdde321d8ed1a1ab8c8625b69`
- Inputs SHA-256: `5e69e223d5f2fd375aaad64a8c586e212ded68532f18a14a75abce80565287bb`
- Body SHA-256: `79a93aeaff71201bb6c52747d1d2322ce2487b3e60d40a6da4ab54389c9ba5e6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=8
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
