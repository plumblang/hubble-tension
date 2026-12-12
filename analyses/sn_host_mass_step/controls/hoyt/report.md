# Plumb Receipt: `analyses/sn_host_mass_step/hoyt_control.plumb`

- Attempt: `attempt-4cb5e2401a1bd3462d295c8898c155c83228c461663b43ad8b6e7afd40938da2`
- Target: `analyses/sn_host_mass_step/hoyt_control.plumb`
- IR SHA-256: `6fe81034b7e879fea8bbed64cac576bd808ee51b3fba7c7252ceec0345147cfe`
- Inputs SHA-256: `6f00b5c9091e05c2101c41f34796c67a87e910f09ce7d2556a92e447fef0ac48`
- Body SHA-256: `4c9b708d00ac1a3578c3d04df2e570d58d5cbb356d8eb4b1ae254789e0a18c80`

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 1 |
| `conflict` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 10 |
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `numeric.gl8_quadrature`

## Findings

  - hoyt_calibration_at_point        COMPARED(chi2=[3938041934208755/1152921504606846976, 7876083868417551/2305843009213693952] (~[0.003416, 0.003416]))  by consistency_graph  [assumptions=7, ontology=0]
  - hoyt_joint_at_point              CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=11, ontology=0]
  - hoyt_shape_at_point              CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=4, ontology=0]
