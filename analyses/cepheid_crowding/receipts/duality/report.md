# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-9471a2c6961e2c8a71bd4aa0233e2705ec95ce218b08ce84415dc7ea3ab8bed3`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `444513831649054a09c0f1e69443b10667fdd18832fc4a3532071476b000e66f`
- Inputs SHA-256: `fbcb0d15b78957f5b2db128d44c972877e9b338e41e3748a6dbe5688ba8949bd`
- Body SHA-256: `6e6caaba7602dd32c1b0ccbe9e99aa21e89718d20fb155fe47757ac78ab969d4`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=5, ontology=1]
