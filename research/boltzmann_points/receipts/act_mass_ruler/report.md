# Plumb Receipt: `analyses/varying_electron_mass/drag_point.plumb`

- Attempt: `attempt-dbec2f061070401744d1dbd43a3c0600a892301c9aab10458d13d4641e4253a4`
- Target: `analyses/varying_electron_mass/drag_point.plumb`
- IR SHA-256: `f1f88b454f915f0c95b7844557e54ca52d8be5da61777e7bb503456680edf202`
- Inputs SHA-256: `d5eb7ca52e097e8129b98f19684873fbc614de1440b339b1fd9a2c31c16b11cb`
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
