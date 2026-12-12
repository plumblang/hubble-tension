# Plumb Receipt: `analyses/extra_radiation/signed_plik.plumb`

- Attempt: `attempt-0a2067f2340a7bdc8302629e79070c4e3209578852dab26b20c87de7ef75c0ac`
- Target: `analyses/extra_radiation/signed_plik.plumb`
- IR SHA-256: `d6de77fd8c6d550be39bea887caeca85bfacd2affd9dcc06fbe17f30635b415b`
- Inputs SHA-256: `accf20dbe96743ef077c2526756c6e0859aadbc48a511775d128076ece93c52e`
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

  - std.cosmology.cmb.plik_lite_floor::early COMPARED(chi2=[2587512744138157/4398046511104, 5176055193941029/8796093022208] (~[588.332283, 588.449347]))  by bounded_gaussian  [assumptions=6430, ontology=0]
