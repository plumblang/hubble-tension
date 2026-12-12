# Plumb Receipt: `analyses/extra_radiation/signed_lensing.plumb`

- Attempt: `attempt-949188ccf81be6b9808739d8c926394184296da7a60260470615666215528170`
- Target: `analyses/extra_radiation/signed_lensing.plumb`
- IR SHA-256: `27e4520dd9efcfc1b7e44560776e02d1cf9cc31d4361b2ba07060897d0e1f49c`
- Inputs SHA-256: `8d2309c7dea004e978755a0a73d0f837d7bd7ff6b697f234741914be8c2e8342`
- Body SHA-256: `eacfac842ee7938aaebba0f1b3f8c3cb63de305cda98d22cfdf81c43cd10249f`

## External backend point

camb 1.6.5, T3 backend_evaluated, theory `signed_lensing`.

- `pp[8…2500]` (`camb.lens_potential_pp`, 2493 multipoles) with declared discrepancy 3/100000000000 and maximum print rounding 1/2000000000000 Dimensionless.

`receipt.json` records each multipole's value and both error allowances.

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.planck_pr4_lensing_cmbmarged` | `RegimeApproximation` | — |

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
| `empirical_floor` | 2 |
| `open_premises` | 1 |
| `tested_domain` | 2503 |

Open premises: `regime.planck_pr4_lensing_cmbmarged`

## Findings

  - baseline.pr4_lensing::lensing    COMPARED(chi2=[79457168895150036529/9223372036854775808, 164283069541579994439/18446744073709551616] (~[8.614764, 8.905803]))  by bounded_gaussian  [assumptions=2506, ontology=0]
