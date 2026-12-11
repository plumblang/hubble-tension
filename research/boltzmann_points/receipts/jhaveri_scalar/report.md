# Plumb Receipt: `analyses/early_dark_energy/scalar_point.plumb`

- Attempt: `attempt-51090c8b38881108b65956c89e286836f6660351d17827db82eb25cf4c4b17a8`
- Target: `analyses/early_dark_energy/scalar_point.plumb`
- IR SHA-256: `c7194d94c182720de1ef523a3abdce4d0183fbbc638a89852f891212b28ddebb`
- Inputs SHA-256: `d8497422c2fdd04d3d8cf1d3c16c9e3f3648212f07edcc39a4aa30069c578e74`
- Body SHA-256: `513f7d68cdae9deac8dc171216f033ec1b852fd772e681221223802164c3db6f`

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

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[108633016762249533763/9223372036854775808, 226357139094935300669/18446744073709551616] (~[11.778015, 12.270845]))  [assumptions=13, ontology=1]
