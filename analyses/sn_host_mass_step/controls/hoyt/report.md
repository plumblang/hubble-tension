# Plumb Receipt: `analyses/sn_host_mass_step/hoyt_control.plumb`

- Attempt: `attempt-8e7babbdff45f234e3dccd5af896b3f1b2e0da57603285ffe93e4d4ed112a086`
- Target: `analyses/sn_host_mass_step/hoyt_control.plumb`
- IR SHA-256: `6fe81034b7e879fea8bbed64cac576bd808ee51b3fba7c7252ceec0345147cfe`
- Inputs SHA-256: `967e7cc5187521074686ebe2403e20b916eafd36233488c1fbf0bf2cf8c970e2`
- Body SHA-256: `4c9b708d00ac1a3578c3d04df2e570d58d5cbb356d8eb4b1ae254789e0a18c80`

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |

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
