# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-164d6a0a07eb780cd569291309414308da4478ed87e5e11fa3085ca2682397e7`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `14b6c8297dc7eaa008011b65436dee8ae0c3a0f5d9c27fa341a92b420e6a9347`
- Inputs SHA-256: `2055b8f7ace5d0b2ea67ed6eae41b8aa4974d95762e691f1909f06d7e56cad2e`
- Body SHA-256: `3784b777bf43123a63aea8c5034b8e178262ccf07fac144c187722b306d5aeab`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=9, price=3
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
