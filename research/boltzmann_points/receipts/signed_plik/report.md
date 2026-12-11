# Plumb Receipt: `analyses/extra_radiation/signed_plik.plumb`

- Attempt: `attempt-b8081a7c3766e320e39accc12e71eaf2b92634c82581fb4e20dfef03203737d0`
- Target: `analyses/extra_radiation/signed_plik.plumb`
- IR SHA-256: `89eefa5cde1cba32888e2dcbf3f710818c3fb3074fed023948b530faba2614db`
- Inputs SHA-256: `7020e65f6f781921b3424772d9f870c2f844d1e3169117d0b4c63cba3fdc8090`
- Body SHA-256: `ff0582704629558327a760d6815d31c4823ebf8c05f30af42fe28e19f4ec8626`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `signed_plik`.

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

  - std.cosmology.cmb.plik_lite_floor::early COMPARED(chi2=[2587512744138157/4398046511104, 5176055193941029/8796093022208] (~[588.332283, 588.449347]))  [assumptions=6430, ontology=0]
