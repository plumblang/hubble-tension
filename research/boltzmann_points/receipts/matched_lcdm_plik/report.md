# Plumb Receipt: `baseline/matched_lcdm_plik.plumb`

- Attempt: `attempt-0b8c9c1091976316fc9e443847b99415657d61db71acf4297c2113376799cf7b`
- Target: `baseline/matched_lcdm_plik.plumb`
- IR SHA-256: `b8bfbe4fb5b4c9bb91611c9a5066f3a4c7e866bcdcca225e060170d409470bdc`
- Inputs SHA-256: `81bac019886a0223aa717e15b39d068851818946694729fca4706bb0e3a4d831`
- Body SHA-256: `fa7e1650cd1751be5d9ad739dd9bd8bf8d25f86c8e694171217d45706782564a`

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

  - std.cosmology.cmb.plik_lite_floor::early COMPARED(chi2=[2586851323532109/4398046511104, 5174721285150569/8796093022208] (~[588.181893, 588.297699]))  [assumptions=6430, ontology=0]
