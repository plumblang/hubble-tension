# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-2285c37410f919179591468b3bd89633ad823e9109508669386b4bf3c762b812`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `ffe7d0e04dd779afb55edd28af2e80548ab9ad39aa0aba651a3c0912ab723bf5`
- Inputs SHA-256: `a56223297b9fdf74d9def6159a3a749825276da5bf2286717da8c58061ffec91`
- Body SHA-256: `e31c09dd3bde521e61e60f2cb3fb76937a611f88a84f9e84c2f5bb711a3b520a`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=9, price=3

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
| `empirical_floor` | 3 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
