# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-d2e71c2b4ad5a7441c6ff25e1d88fe02cebd23721c76b166024006b7ed669dd9`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `34374eca487775ecd1add486627ffc75558c89df49741c986c29d99df2b2b232`
- Inputs SHA-256: `991446fbf098d90cccbf4ebdca62fbd7bae02ac1b949d6f9444dd024facbe218`
- Body SHA-256: `239c06c72ee7430aab079f13cf4560f395eddfa8631d9896d8ab2e3794f932c5`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=9, price=2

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
