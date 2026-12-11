# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-96ce0c69a4a8fa1940dda4c047e35a619955d380a8f38231b591dd07d3198767`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `f29754d862f34e1ee90fb35c31168557806aa50e2273c26ca3726039da3ea193`
- Inputs SHA-256: `279564e6cd3e6b39de30603b56b318b149703402d6aa96287d92da4307a96a44`
- Body SHA-256: `bc6d96e51fd8bef14fc9359cd241439022f3b1f49f2124dd98a8248856c1f033`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=6, price=2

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
