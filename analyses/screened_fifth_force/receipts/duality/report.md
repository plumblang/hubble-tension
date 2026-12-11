# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-79984c7f639025ff5d6e4f1bd8ab7773f47645c37a9c47a2a74166617dffeea8`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `8cbc007c572785917e96416e318d640a28f8ae7836c67d7e2e0cf452140768ea`
- Inputs SHA-256: `4f9edb687ba0a1c434704dd5866eaa61b82c337a78158732b94306702b40312a`
- Body SHA-256: `556a7944e4aaee6d43a85157f80f3b94e7e1cc368e0e52301bcc56399167cb9f`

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
