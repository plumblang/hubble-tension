# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-a67f48a571b1ce99c1037adfd56021f980512ba4ddba8290f1581cc49521c47c`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `4182d165a8a58c66ad57cb46f7f6fb2e743e932e9aa159d4527913678d3221a2`
- Inputs SHA-256: `69d463d9d36212c5d5c07d1e51ee2f6b2f58f56e8c4a1b0515cc1284a9d28c30`
- Body SHA-256: `bb39f87c6581deb4d815bdcde59645449a3900d9e69863d8402ad671a23a22f7`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=9, price=2
- Fixed Parameters: `little_h = 0.73264`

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
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=7, ontology=1]
