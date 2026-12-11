# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-d79083932ea49146173398520c3bee8aadb0d962fa3075c25fd5bf2a3141814d`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `277e6a962ad7b6539c45ebabc9158a63ae8a6618fa8d88531cdce1b1865fb452`
- Inputs SHA-256: `3aa58243de723430a7a37ffa3b3555bf5d36afe8c8a677b582d9fbb11d25597d`
- Body SHA-256: `0f2903985cd33b506b2e41625419c5f4622918c016022e0d2246bbaca152d6b9`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Fixed Parameters: `fraction = 1`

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
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
