# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-ee5ff4be611f61729f63c2b8c19d421a06df2d54fe6ea4a414fff5c4e14f56b9`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `e89bd79050407dde7f168c893705e7af8b059a8936dd04dfba5d98654aad4dd4`
- Inputs SHA-256: `811a0186e8da0467b65bd6d6cfa9f75cea36695cc0e29477547106ff600c7687`
- Body SHA-256: `b56406356edb54e97df214afea294a0a4f158007f925b674eac4591d2db6609f`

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
