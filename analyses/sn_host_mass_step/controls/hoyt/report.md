# Plumb Receipt: `analyses/sn_host_mass_step/hoyt_control.plumb`

- Attempt: `attempt-8bcd8f3e0784e4ab978d7187c6fd2e84f679db11f0e353e9299a73a4d4dd2676`
- Target: `analyses/sn_host_mass_step/hoyt_control.plumb`
- IR SHA-256: `2428d4ee02fc534a342094e9c46347e89784cec3e678af6b7bd8c3eedac67a9a`
- Inputs SHA-256: `9c7e3be570852bc144dbd24339d15ff387e7f11db6b286c64a187bd14a652ae8`
- Body SHA-256: `7c86f5a56c45462e531f762a2f2427d2ae79ddfc894de8d42d40fde31978217e`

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

  - hoyt_calibration_at_point        COMPARED(chi2=[3938041934208755/1152921504606846976, 7876083868417551/2305843009213693952] (~[0.003416, 0.003416]))  [assumptions=7, ontology=0]
  - hoyt_joint_at_point              CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=11, ontology=0]
  - hoyt_shape_at_point              CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=4, ontology=0]
