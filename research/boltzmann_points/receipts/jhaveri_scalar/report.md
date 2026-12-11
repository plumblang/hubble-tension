# Plumb Receipt: `analyses/early_dark_energy/scalar_point.plumb`

- Attempt: `attempt-12cd24454bd113f7d709eb45760bec1f41afed8e222322431ec926bb580dd566`
- Target: `analyses/early_dark_energy/scalar_point.plumb`
- IR SHA-256: `5b2b158f0d7aa9e36760f5aef5c43c6273a9d893c43a80f0a68c06bc7a3d1b9f`
- Inputs SHA-256: `c88154db4fb00786bb5f79302c9931c2aa4997b116c44d3e099304b0ad8501cc`
- Body SHA-256: `dfaa34d00c18775bcda88bf2b74cccdcbd278f32f3c2c03dc5230710400dbac2`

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
