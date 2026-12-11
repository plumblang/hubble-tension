# Plumb Receipt: `analyses/varying_electron_mass/drag_point.plumb`

- Attempt: `attempt-797d1b4aa561265c5df9c1052d6b125bf496973444406791f4b5af80204df74a`
- Target: `analyses/varying_electron_mass/drag_point.plumb`
- IR SHA-256: `2ea2b8a88110ecdad18fa9ebcc8403edb64735c01520a3b632bbd1663577ef87`
- Inputs SHA-256: `f67053e00b1e2d99c55d9f129b868c37f90c95416d6ce95d7f47c5089d445492`
- Body SHA-256: `21b2d8d6a7405bc7d61786e260fc2984ebd69abf542785795ef0596a49806bc4`

## External backend point

class v3.4.4, T3 backend_evaluated, theory `act_mass_ruler`.

- `ruler` (class.drag_horizon): 146058847/1000000 Mpc with declared discrepancy 1/500 and print rounding 1/2000000 Mpc.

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
| `tested_domain` | 4 |

Open premises: `numeric.gl8_quadrature`, `regime.low_redshift_flat_matter_lambda`, `regime.template_near_fiducial`

## Findings

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[47901749006657254507/4611686018427387904, 192456367234233113041/18446744073709551616] (~[10.387036, 10.433081]))  [assumptions=10, ontology=1]
