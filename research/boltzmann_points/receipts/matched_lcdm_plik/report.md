# Plumb Receipt: `baseline/matched_lcdm_plik.plumb`

- Attempt: `attempt-53434673e404be64e3883bc651bfeff11098a9255ebaa57d1dbf3fffb29998e4`
- Target: `baseline/matched_lcdm_plik.plumb`
- IR SHA-256: `99513cc330f7359d0361912c751e95ef047434dcc8600b3177b52c00dee10c06`
- Inputs SHA-256: `a1ca3bdda10c45b6462adef74e9a8fb499dd7d373fe683901ed34faa7f5c43c2`
- Body SHA-256: `c40167e582910d3df2e9e952e19d18ba159b93a8c0832aba177c4a213c54db55`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `matched_lcdm_plik`.

- `ee[30…1996]` (`camb.lensed_ee`, 1967 multipoles) with declared discrepancy 1/10000000000000000000 and maximum print rounding 1/200000000000000000 Dimensionless.
- `te[30…1996]` (`camb.lensed_te`, 1967 multipoles) with declared discrepancy 1/5000000000000000000 and maximum print rounding 1/20000000000000000 Dimensionless.
- `tt[30…2508]` (`camb.lensed_tt`, 2479 multipoles) with declared discrepancy 1/500000000000000000 and maximum print rounding 1/2000000000000000 Dimensionless.

`receipt.json` records each multipole's value and both error allowances.

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.plik_lite_foreground_model` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.plik_lite_lensed_spectra` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 0 |
| `empirical_floor` | 4 |
| `open_premises` | 2 |
| `tested_domain` | 6424 |

Open premises: `regime.plik_lite_foreground_model`, `regime.plik_lite_lensed_spectra`

## Findings

  - std.cosmology.cmb.plik_lite_floor::early COMPARED(chi2=[2586851323532109/4398046511104, 5174721285150569/8796093022208] (~[588.181893, 588.297699]))  by bounded_gaussian  [assumptions=6430, ontology=0]
