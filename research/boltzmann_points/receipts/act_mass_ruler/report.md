# Plumb Receipt: `analyses/varying_electron_mass/drag_point.plumb`

- Attempt: `attempt-74248a0c49efcc6491a7aa6f1ad736896a070b983fd4687a193c8cead63de765`
- Target: `analyses/varying_electron_mass/drag_point.plumb`
- IR SHA-256: `f1f88b454f915f0c95b7844557e54ca52d8be5da61777e7bb503456680edf202`
- Inputs SHA-256: `765960e18c40eb69460e343f64cbe56e5560343ed50677c97fc5ac1eec67b59c`
- Body SHA-256: `fec62629ff5930a990d8a934392ec093017bcffc043ad755f6c4fe671d87a1e1`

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
