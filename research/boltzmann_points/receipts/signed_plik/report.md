# Plumb Receipt: `analyses/extra_radiation/signed_plik.plumb`

- Attempt: `attempt-ce6ca31aa6e11f842970c22cce1dbb2062b92293ed230be04833bb726b4217a1`
- Target: `analyses/extra_radiation/signed_plik.plumb`
- IR SHA-256: `d6de77fd8c6d550be39bea887caeca85bfacd2affd9dcc06fbe17f30635b415b`
- Inputs SHA-256: `40a80078f9fec727aa279f06154ab71c874ce9da065e401b1995cb99479a193f`
- Body SHA-256: `92d1e89dc5b4ceef7b475a3c21396f214e214593cfc16297f11349006133cf11`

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
| `unproved_assumption` | `regime.plik_lite_foreground_model` | `regime` | — |
| `unproved_assumption` | `regime.plik_lite_lensed_spectra` | `regime` | — |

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

  - std.cosmology.cmb.plik_lite_floor::early COMPARED(chi2=[2587512744138157/4398046511104, 5176055193941029/8796093022208] (~[588.332283, 588.449347]))  by bounded_gaussian  [assumptions=6430, ontology=0]
