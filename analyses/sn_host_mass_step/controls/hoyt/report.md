# Plumb Receipt: `analyses/sn_host_mass_step/hoyt_control.plumb`

- Attempt: `attempt-73e9d5b862d2ef40cc46208a0f3f39d2a283fdad81ea6aa87559d2f1ac49edc8`
- Target: `analyses/sn_host_mass_step/hoyt_control.plumb`
- IR SHA-256: `d2d1783141a4a48d15dc865859ae0d59d402ea91d72dff8de3dc17ba875782e4`
- Inputs SHA-256: `203b3af1c4be0215efb3499fda5e3df1b7a99a4ae22829f050f5ab8b8006fba6`
- Body SHA-256: `783e854c6e58fc782df4f11ddf365c8555b2144e3f886dfdb70f9895e7ec87a7`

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
