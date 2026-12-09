# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-e35d3dd723db2f614dafebf6a41a06ec6c57add664ea0c2c995c6642481eab59`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `444513831649054a09c0f1e69443b10667fdd18832fc4a3532071476b000e66f`
- Inputs SHA-256: `18940f6652fa804309281514587f1d8685eded60b7a32bde0a7d27696fab58d5`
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
