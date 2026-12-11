# Plumb Receipt: `analyses/extra_radiation/signed_lensing.plumb`

- Attempt: `attempt-714c92d6441a1851b6e080cbdf13bafdf2a780e364d6572cdab1f1eb29173131`
- Target: `analyses/extra_radiation/signed_lensing.plumb`
- IR SHA-256: `a862f00db4ab6a0f5e477ceefee56d6a91d398a7bff7c9534d63255b5bd258ca`
- Inputs SHA-256: `0522a47025f149f035d307f82276d6684dd1a01d099740fb3b8d13b4e0719454`
- Body SHA-256: `f354df7b9222b6c92a58a31a97d4bcc0e0cb84a9c8a53146fef1e0e55422f1e7`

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

  - baseline.pr4_lensing::lensing    COMPARED(chi2=[79457168895150036529/9223372036854775808, 164283069541579994439/18446744073709551616] (~[8.614764, 8.905803]))  [assumptions=2506, ontology=0]
