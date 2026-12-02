# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-9896143649cda2e22a7b739b592ce896094b6f486b65c98dcd786f4a6af026ab`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `117fb188bbf474c890746e457491f275cdd9d0b3c137cc04a4c5db441fbdc4b4`
- Inputs SHA-256: `7beef58914e792aa1a9826d007418aa014e43512621093610219461d2985333c`
- Body SHA-256: `69932de79a1d3e832bf6a9ce61e2d9604a1eeef6babe61fb72cb1f2fbae48542`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=190, dropped_assumptions=0, candidate_assumptions=1, price=197
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h, w0, wa
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
