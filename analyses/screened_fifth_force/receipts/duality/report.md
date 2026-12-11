# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-6a25326bd6db9cc76c158f35a4c2172d8931d4e84d93e11909d29bc80d7fe07e`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `1efd0e24683e4227895a09e517eadec2bf378d86b114bdfff077e1abe602ef7c`
- Inputs SHA-256: `5508febf2b9073e10913a9a8920725ddeb1833a390c320027c84a55d7724e95b`
- Body SHA-256: `7b23d4fdd113b6581e8be1757fd437586731d2ae33fd1d7f097d506fbe811192`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7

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
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=2]
