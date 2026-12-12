# Plumb Receipt: `baseline/matched_lcdm_ruler.plumb`

- Attempt: `attempt-15811828c7d81c2edd1a2b7692de65e159aa018ae82cd837b7491b0ee382025e`
- Target: `baseline/matched_lcdm_ruler.plumb`
- IR SHA-256: `f33d8710e72b70ad1f2c805a84d03308c063334be20159d274d0a6196fed5189`
- Inputs SHA-256: `1a18d783fe8e97807abf30d9e4feb5d4f0aec5ef8443fa24c3abff42e9ccd39e`
- Body SHA-256: `3df87ca5072d33f28870cca10a447f326c2a070824f1631571d069468670f222`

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

  - baseline.conditional_desi::bao_desi_dr2 COMPARED(chi2=[432707624138781731445/18446744073709551616, 436846240267942560505/18446744073709551616] (~[23.457127, 23.681482]))  by bounded_gaussian  [assumptions=17, ontology=1]
