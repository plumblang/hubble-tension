# Plumb Receipt: `analyses/extra_radiation/signed_ruler.plumb`

- Attempt: `attempt-a496a8c4079572c351297ed5bf9e05ffb9a5fe9d18ab878d6d104defcb53b13a`
- Target: `analyses/extra_radiation/signed_ruler.plumb`
- IR SHA-256: `70b1adc585b9d5252c551d860fa7b1b218b041bec020f468b7b74aef4e7d098a`
- Inputs SHA-256: `d3593e8598bbd9b5b9ddd60e47c95fdcc87d95e6d6e77f986aeec1be10e05992`
- Body SHA-256: `053bba67c7a4d9dc7dcc8b447c22cb0ea1dd21ff109e04039c2c96f59602e861`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `signed_ruler`.

- `ruler` (camb.drag_horizon): 2993/20 Mpc with declared discrepancy 1/1000 and print rounding 1/200 Mpc.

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
| `tested_domain` | 11 |

Open premises: `numeric.gl8_quadrature`, `regime.low_redshift_flat_matter_lambda`, `regime.template_near_fiducial`

## Findings

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[321178917790160424701/18446744073709551616, 20283096021360364011/1152921504606846976] (~[17.411144, 17.592781]))  by bounded_gaussian  [assumptions=17, ontology=1]
