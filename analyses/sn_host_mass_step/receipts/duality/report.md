# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-5dfc111c6286d346f694b4ef7b0e4cb61f91fa9dd832067b4f5b36b05eb04097`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `9500f5df58ef9b9351050e4b72600c8ef9e4a5254ff35e7d0d2c97002e7f1018`
- Inputs SHA-256: `63d5b57c815d0d4a9301f073305a2dc084df22fec56a85edb71bd70a69d8b12a`
- Body SHA-256: `808ecf19c095c0e57e32d65cf62018f1a08af6d296ce93c80621ce21b10f6674`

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
