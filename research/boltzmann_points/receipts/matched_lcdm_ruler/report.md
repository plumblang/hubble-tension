# Plumb Receipt: `baseline/matched_lcdm_ruler.plumb`

- Attempt: `attempt-96975e6ac426a19c78864e256806c8e83919bfd1e7a2044cd194e8d810fa9906`
- Target: `baseline/matched_lcdm_ruler.plumb`
- IR SHA-256: `6482409571ec9319ca71634ed16b90fcb4246ad52e56d8ee944059281953319d`
- Inputs SHA-256: `ee3c1da42541c1bb88638539d6015457c35f255fa098ca9f87f01754d3270156`
- Body SHA-256: `f478a1a3fd09db7c90565b7dbc31b745d0c06849b337bd838f295d23313cc576`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `matched_lcdm_ruler`.

- `ruler` (camb.drag_horizon): 14717/100 Mpc with declared discrepancy 1/1000 and print rounding 1/200 Mpc.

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

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[432707624138781731445/18446744073709551616, 436846240267942560505/18446744073709551616] (~[23.457127, 23.681482]))  [assumptions=17, ontology=1]
