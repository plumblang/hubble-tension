# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-3e21a7a39edc0dd522aa187b91ac7edbcdbcd535fe855b2957033b01c77317c9`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `98d2dc93735820f8e0027abed0cbcd5ae92cffa8140de062d840633f53903163`
- Inputs SHA-256: `5bde02c249369e2e2185bdb39511893f6c2e71680e23a38b44220fb74d28e115`
- Body SHA-256: `f5ea552ff604793a1bdedb8d1e94143f9fa96c3230cebd989d5986d645b9fe41`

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
