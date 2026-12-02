# Plumb Receipt: `analyses/sn_host_mass_step/hoyt_control.plumb`

- Attempt: `attempt-ec09d4d6b64bcd290d8adcef074bcd1c01fa7cbcb0fdf7309545fe16c74d630f`
- Target: `analyses/sn_host_mass_step/hoyt_control.plumb`
- IR SHA-256: `e88637ffd198d6ec530e9ae95cd84c9fbd0c73a7d7d1fa31ea592190c0ca44d9`
- Inputs SHA-256: `9291f1259da7834b324eefeeec1901c29a862100515266d9de54a098a34a46a8`
- Body SHA-256: `51e712e7126a04d7e933d4cf60741ab720b8209655f54a9596ede3d3b048d505`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 1 |
| `conflict` | 2 |

## Findings

  - hoyt_calibration_at_point        COMPARED(chi2=[3938041934208755/1152921504606846976, 3938041934209073/1152921504606846976] (~[0.003416, 0.003416]))  [assumptions=7, ontology=0]
  - hoyt_joint_at_point              CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=11, ontology=0]
  - hoyt_shape_at_point              CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=4, ontology=0]
