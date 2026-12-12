# Plumb Receipt: `analyses/early_dark_energy/scalar_point.plumb`

- Attempt: `attempt-8b38b6c8dbde41a0ec9a52cc917c1197304028db9979d0698fd128a825e66fc2`
- Target: `analyses/early_dark_energy/scalar_point.plumb`
- IR SHA-256: `e72f8e8225551c5924bdfd486813488307760f7a31b0aea6fd69ece3187204fb`
- Inputs SHA-256: `487c030fd65686fd7d8f5445a8e2891140405c089cbe8265ec0c1f8124392c9f`
- Body SHA-256: `70af1a07db11471fa60c64d4b621fa62621168bf123a9ac2ce14c9a4bd27b91b`

## External backend point

class_ede v3.2.2, T3 backend_evaluated, theory `jhaveri_scalar`.

- `ruler` (class_ede.drag_horizon): 71249377/500000 Mpc with declared discrepancy 1/50 and print rounding 1/2000000 Mpc.

## Open Goals

3 open: unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.low_redshift_flat_matter_lambda` | `RegimeApproximation` | — |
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
| `empirical_floor` | 2 |
| `open_premises` | 3 |
| `tested_domain` | 7 |

Open premises: `numeric.gl8_quadrature`, `regime.low_redshift_flat_matter_lambda`, `regime.template_near_fiducial`

## Findings

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[108633016762249533763/9223372036854775808, 226357139094935300669/18446744073709551616] (~[11.778015, 12.270845]))  by bounded_gaussian  [assumptions=13, ontology=1]
